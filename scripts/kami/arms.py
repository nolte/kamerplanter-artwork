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
ROOT_OUT = 0.012        # root sits on the outer edge of the pot outline, not inside it


class ComposeError(Exception):
    pass


def _is_pot(px: tuple[int, int, int]) -> bool:
    r, g, b = px
    return r > 110 and r > g + 30 and r > b + 40  # terracotta, not leaf/outline/eye


def find_pot(img: Image.Image) -> tuple[int, int, int, int]:
    """Bounding box (x0, y0, x1, y1) of the terracotta pot, scanned on a coarse grid."""
    w, h = img.size
    px = img.load()
    xs, ys = [], []
    for y in range(0, h, 4):
        for x in range(0, w, 4):
            if _is_pot(px[x, y]):
                xs.append(x)
                ys.append(y)
    if len(xs) < 50:
        raise ComposeError("no terracotta pot found in the base image")
    return min(xs), min(ys), max(xs), max(ys)


def pot_side(img: Image.Image, y: int, x0: int, x1: int) -> tuple[int, int]:
    """Leftmost and rightmost pot pixel on row ``y``."""
    px = img.load()
    row = [x for x in range(x0, x1 + 1) if _is_pot(px[x, y])]
    if not row:
        raise ComposeError(f"pot not found on eye row {y}")
    return row[0], row[-1]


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


def compose(base: Path, spec: dict, out: Path) -> None:
    img = Image.open(base).convert("RGB")
    x0, y0, x1, y1 = find_pot(img)
    unit = y1 - y0
    eye_y = round(y0 + EYE_ROW * unit)
    left_x, right_x = pot_side(img, eye_y, x0, x1)
    stroke = max(2, round(STROKE * unit))

    s = SUPERSAMPLE
    layer = Image.new("RGBA", (img.width * s, img.height * s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    out_px = ROOT_OUT * unit
    roots = {"left": ((left_x - out_px) * s, eye_y * s), "right": ((right_x + out_px) * s, eye_y * s)}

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
