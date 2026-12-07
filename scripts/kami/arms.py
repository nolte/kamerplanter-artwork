"""Draw KAMI's arms onto an armless KAMI image (KAMI-CHARACTER-REFERENCE.md §2.2, §11.3).

Text-to-image models give KAMI a different arm style in every image (thick tubes,
mittens, human hands) and duplicate the arms of any armed reference image. The
arms are, by §2.2, a thick dark-green stroke ending in a round ball hand, so they
are drawn here instead: one identical style everywhere, exactly two arms.

A compose spec (manifest ``compose:``)::

    base: characters/kami/reference/base/ref-base-armless.png
    arms:                      # control points after the root, per side
      left:  [[0.12, -0.15], [0.14, -0.35]]
      right: [[0.25, 0.05], [0.32, 0.35], [0.28, 0.6]]
    prop: crate                # optional: a held prop drawn under the arms
    rotate: 15                 # optional: degrees counter-clockwise (tilted poses)

Coordinates are in units of the pot height, relative to the arm's root (the pot
side at eye level): ``x`` points outward (away from the pot, mirrored per side),
``y`` points up. The root plus the control points form one Bezier curve.

Instead of control points a side may say ``reach``: the base image then shows a
prop floating beside the pot on that side (usecases, §11.3), and the arm is drawn
to it so that the ball hand lands on the prop's edge nearest the pot — the prop is
held without any model-drawn hand.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

ARM_COLOR = (0x1B, 0x5E, 0x20)  # §3.2 outline dark green
CRATE_FILL = (0xA1, 0x88, 0x7F)  # light wood, distinct from the pot terracotta
CRATE_PLANK = (0x79, 0x55, 0x48)  # §3.3 brown (warm), wooden parts
CRATE_INSET, CRATE_TOP, CRATE_BOTTOM = 0.04, 0.16, 0.56
SUPERSAMPLE = 4

# Proportions measured on the approved armless base reference (§2.1: the face sits
# on the upper pot front; arms start at the pot side level with the eyes).
EYE_ROW = 0.57          # eye row, as a fraction of the pot height from the rim top
STROKE = 0.05           # arm stroke width, as a fraction of the pot height (thick, style A)
HAND = 0.06             # radius of the round ball hand at the arm end, same fraction


class ComposeError(Exception):
    pass


def _is_pot(px: tuple[int, int, int]) -> bool:
    r, g, b = px
    return r > 110 and r > g + 30 and r > b + 40  # terracotta, not leaf/outline/eye


GRID = 4  # coarse scan step in pixels


def _components(cells: set[tuple[int, int]]) -> list[list[tuple[int, int]]]:
    """8-connected components of a set of grid cells."""
    seen: set[tuple[int, int]] = set()
    out = []
    for start in cells:
        if start in seen:
            continue
        seen.add(start)
        comp, stack = [], [start]
        while stack:
            cx, cy = stack.pop()
            comp.append((cx, cy))
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    n = (cx + dx, cy + dy)
                    if n in cells and n not in seen:
                        seen.add(n)
                        stack.append(n)
        out.append(comp)
    return out


def _cells(img: Image.Image, test) -> set[tuple[int, int]]:
    px = img.load()
    return {(x // GRID, y // GRID) for y in range(0, img.height, GRID)
            for x in range(0, img.width, GRID) if test(px[x, y])}


def find_pot(img: Image.Image) -> tuple[int, int, int, int]:
    """Bounding box (x0, y0, x1, y1) of the terracotta pot, scanned on a coarse grid.

    Orange or brown props (fruit, basket, hat) are terracotta-coloured too, so the
    pot is the largest terracotta region plus every region centred within its
    width (stripe bands and the stem split the pot into several regions); props
    float beside the pot, so their centres lie outside it."""
    comps = _components(_cells(img, _is_pot))
    if not comps or len(max(comps, key=len)) < 50:
        raise ComposeError("no terracotta pot found in the base image")
    main = max(comps, key=len)
    lo, hi = min(c[0] for c in main), max(c[0] for c in main)
    pot = [c for comp in comps if lo <= sum(x for x, _ in comp) / len(comp) <= hi for c in comp]
    xs, ys = [c[0] * GRID for c in pot], [c[1] * GRID for c in pot]
    return min(xs), min(ys), max(xs), max(ys)


def _is_background(px: tuple[int, int, int]) -> bool:
    """Plain white/light-grey background, including a faint cast shadow."""
    return min(px) > 200 and max(px) - min(px) < 20


def _is_green(px: tuple[int, int, int]) -> bool:
    r, g, b = px
    return g > r + 15 and g >= b  # leaves, stem and their dark-green outline


class Figure:
    """KAMI as one connected shape (pot, outfit, leaves) and the separate objects
    around it. Stripes, aprons and scarves hide the terracotta, so the pot's
    sides and bottom are taken from the figure's outline, not from its colour."""

    def __init__(self, img: Image.Image) -> None:
        x0, y0, x1, y1 = find_pot(img)
        cells = _cells(img, lambda px: not _is_background(px))
        comps = _components(cells)
        seed = ((x0 + x1) // 2 // GRID, (y0 + (y1 - y0) // 3) // GRID)
        body = next((c for c in comps if seed in set(c)), None)
        if body is None:
            raise ComposeError("pot centre lies on background")
        self.body = set(body)
        px = img.load()
        self.green = {(x, y): _is_green(px[x * GRID, y * GRID]) for x, y in body}
        self.others = [c for c in comps if c is not body]
        self.x0, self.x1, self.y0 = x0, x1, y0
        # Bottom: lowest figure cell under the pot's middle half (leaves are above).
        mid_lo, mid_hi = (3 * x0 + x1) // 4 // GRID, (x0 + 3 * x1) // 4 // GRID
        self.y1 = max(y for x, y in body if mid_lo <= x <= mid_hi) * GRID
        self.unit = self.y1 - y0

    def sides(self, y: int) -> tuple[int, int]:
        """Outer left/right edge of the figure on row ``y`` (outline included)."""
        row = [x for x, cy in self.body if cy == y // GRID]
        if not row:
            raise ComposeError(f"pot not found on eye row {y}")
        return min(row) * GRID, max(row) * GRID + GRID - 1

    def prop(self, side: str) -> list[tuple[float, float]]:
        """Largest separate object on ``side`` below the leaf tops (a corner sun or
        sparkles above the figure are not held)."""
        cx = (self.x0 + self.x1) / 2
        top = self.y0 - 0.6 * self.unit
        best = None
        for comp in self.others:
            mx = sum(x for x, _ in comp) / len(comp) * GRID
            my = sum(y for _, y in comp) / len(comp) * GRID
            if my < top or (mx >= cx if side == "left" else mx <= cx):
                continue
            if best is None or len(comp) > len(best):
                best = comp
        # A prop touching a leaf is part of the figure; a water drop or sparkle
        # nearby is then the largest separate object: take whichever is larger.
        try:
            touching = self._touching_prop(side)
        except ComposeError:
            touching = []
        if best is None or len(touching) > len(best):
            best = touching
        if len(best) < 20:
            raise ComposeError(f"no prop found {side} of the pot to reach for")
        return [(x * GRID, y * GRID) for x, y in best]

    def _touching_prop(self, side: str) -> list[tuple[int, int]]:
        """A prop that touches a leaf or the pot merges into the figure: take the
        largest non-green part of the figure beside the pot instead (KAMI's own
        parts beside the pot are only leaves)."""
        gap = 0.04 * self.unit
        top = self.y0 - 0.6 * self.unit
        cells = {(x, y) for x, y in self.body
                 if y * GRID >= top and not self.green[(x, y)]
                 and (x * GRID < self.x0 - gap if side == "left" else x * GRID > self.x1 + gap)}
        comps = _components(cells)
        best = max(comps, key=len) if comps else []
        if len(best) < 20:
            raise ComposeError(f"no prop found {side} of the pot to reach for")
        return best


def bezier(points: list[tuple[float, float]], steps: int = 64) -> list[tuple[float, float]]:
    out = []
    for i in range(steps + 1):
        t = i / steps
        pts = list(points)
        while len(pts) > 1:
            pts = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(pts, pts[1:])]
        out.append(pts[0])
    return out


def arm_polyline(
    root: tuple[float, float], ctrl: list[list[float]], outward: int, unit: float
) -> list[tuple[float, float]]:
    pts = [root] + [(root[0] + outward * cx * unit, root[1] - cy * unit) for cx, cy in ctrl]
    return bezier(pts)


def _stroke(draw: ImageDraw.ImageDraw, line: list[tuple[float, float]], width: int, color) -> None:
    """Stamp round dabs densely along the curve: a segment-wise wide polyline leaves
    visible seams at every joint on curved arms."""
    r = width / 2
    step = max(1.0, r / 4)
    for (ax, ay), (bx, by) in zip(line, line[1:]):
        n = max(1, int(((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5 / step))
        for i in range(n + 1):
            x, y = ax + (bx - ax) * i / n, ay + (by - ay) * i / n
            draw.ellipse((x - r, y - r, x + r, y + r), fill=color)


def reach_polyline(
    root: tuple[float, float], prop: list[tuple[float, float]], unit: float, s: int
) -> list[tuple[float, float]]:
    """Arm from ``root`` to the prop: the hand lands on the prop point nearest the
    root, pulled half a hand into the prop so the ball hand overlaps (grips) it."""
    rx, ry = root[0] / s, root[1] / s
    tx, ty = min(prop, key=lambda p: (p[0] - rx) ** 2 + (p[1] - ry) ** 2)
    cx = sum(p[0] for p in prop) / len(prop)
    cy = sum(p[1] for p in prop) / len(prop)
    d = max(1.0, ((cx - tx) ** 2 + (cy - ty) ** 2) ** 0.5)
    pull = min(d, 0.5 * HAND * unit)
    tx, ty = tx + (cx - tx) / d * pull, ty + (cy - ty) / d * pull
    # One gentle bend: the control point sits halfway, lifted a little.
    ctrl = ((rx + tx) / 2, min(ry, ty) - 0.06 * unit)
    return bezier([root, (ctrl[0] * s, ctrl[1] * s), (tx * s, ty * s)])


def compose(base: Path, spec: dict, out: Path) -> None:
    img = Image.open(base).convert("RGB")
    fig = Figure(img)
    y0, unit = fig.y0, fig.unit
    eye_y = round(y0 + EYE_ROW * unit)
    left_x, right_x = fig.sides(eye_y)
    stroke = max(2, round(STROKE * unit))

    s = SUPERSAMPLE
    layer = Image.new("RGBA", (img.width * s, img.height * s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    roots = {"left": (left_x * s, eye_y * s), "right": (right_x * s, eye_y * s)}

    if spec.get("prop") == "crate":
        # A plain crate held in front of the lower pot, below the face (§11.2).
        # Arm ends of a carry pose should meet its top corners: CRATE_INSET inward,
        # CRATE_TOP down from the root.
        cx0, cx1 = (left_x + CRATE_INSET * unit) * s, (right_x - CRATE_INSET * unit) * s
        cy0, cy1 = (eye_y + CRATE_TOP * unit) * s, (eye_y + CRATE_BOTTOM * unit) * s
        draw.rectangle((cx0, cy0, cx1, cy1), fill=CRATE_FILL, outline=ARM_COLOR, width=stroke * s)
        for f in (1 / 3, 2 / 3):
            yy = cy0 + (cy1 - cy0) * f
            draw.line((cx0 + stroke * s, yy, cx1 - stroke * s, yy), fill=CRATE_PLANK, width=stroke * s)
    elif spec.get("prop"):
        raise ComposeError(f"unknown prop {spec['prop']!r}")

    arms = spec.get("arms") or {}
    if set(arms) != {"left", "right"}:
        raise ComposeError("compose.arms needs exactly 'left' and 'right' (KAMI has two arms)")
    hand = HAND * unit * s
    for side, outward in (("left", -1), ("right", 1)):
        if arms[side] == "reach":
            line = reach_polyline(roots[side], fig.prop(side), unit, s)
        else:
            line = arm_polyline(roots[side], arms[side], outward, unit * s)
        _stroke(draw, line, stroke * s, ARM_COLOR)
        hx, hy = line[-1]
        draw.ellipse((hx - hand, hy - hand, hx + hand, hy + hand), fill=ARM_COLOR)

    layer = layer.resize(img.size, Image.LANCZOS)
    img.paste(layer, (0, 0), layer)
    if spec.get("rotate"):
        # Fill the uncovered corners with the image's own background tone.
        img = img.rotate(float(spec["rotate"]), resample=Image.BICUBIC, fillcolor=img.getpixel((2, 2)))
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, format="PNG")
