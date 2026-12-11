"""Leaf shape variants of KAMI (round, heart, lanceolate, serrated, lobed, succulent).

Each variant swaps the leaf of kami-base-3d.svg for another outline in the same frame (stem
attachment 468,388 → tip 192,100) and draws its inner detail from that outline: lit and shaded
halves, inner contours, veins, midrib and the yellow-green tip, all in the 3D base's palette.
The leaf poses of leaves.py work unchanged on the result.

    uv run python scripts/kami/leaf_shapes.py [--out-dir DIR]
"""

from __future__ import annotations

import argparse
import math
import re
from dataclasses import dataclass
from pathlib import Path

from compose import BASE_3D, OL

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "characters/kami/reference/leaves/shapes"

BASE_PT, TIP = (468.0, 388.0), (192.0, 100.0)
LEN = math.dist(BASE_PT, TIP)
U = ((TIP[0] - BASE_PT[0]) / LEN, (TIP[1] - BASE_PT[1]) / LEN)  # along the leaf
N = (-U[1], U[0])  # across, towards the lit upper edge

Point = tuple[float, float]  # (t along the leaf 0..1, v across in leaf lengths)


def at(t: float, v: float) -> tuple[float, float]:
    return (BASE_PT[0] + LEN * (t * U[0] + v * N[0]), BASE_PT[1] + LEN * (t * U[1] + v * N[1]))


def _xy(p: tuple[float, float]) -> str:
    return f"{p[0]:.1f} {p[1]:.1f}"


def curve(points: list[Point], sharp: bool = False, start: str = "M") -> str:
    """Path through `points` in leaf coordinates: Catmull-Rom as cubic Béziers, or straight for `sharp`."""
    xy = [at(*p) for p in points]
    out = [f"{start}{_xy(xy[0])}"]
    if sharp:
        return out[0] + "".join(f" L{_xy(p)}" for p in xy[1:])
    ext = [xy[0], *xy, xy[-1]]
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        out.append(f" C{_xy(c1)} {_xy(c2)} {_xy(p2)}")
    return "".join(out)


@dataclass(frozen=True)
class Shape:
    name: str
    label: str
    side: tuple[Point, ...]  # one edge from the attachment (0,0) to the tip (1,0), v > 0
    sharp: bool = False  # straight segments (teeth) instead of a smooth edge

    def half(self, sign: int, scale: float = 1.0) -> list[Point]:
        return [(t, sign * v * scale) for t, v in self.side]

    @property
    def outline(self) -> str:
        return curve(self.half(-1), self.sharp) + curve(self.half(1)[::-1], self.sharp, " L") + " Z"

    def width(self, t: float) -> float:
        """Half-width at t, interpolated over the forward part of the edge."""
        pts = sorted((p for p in self.side if p[0] >= 0), key=lambda p: p[0])
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            if t0 <= t <= t1:
                return v0 + (v1 - v0) * (t - t0) / ((t1 - t0) or 1)
        return 0.0


def serrated(teeth: int = 9, depth: float = 0.045) -> tuple[Point, ...]:
    """Oval edge with forward-pointing teeth."""
    def w(t: float) -> float:
        return 0.33 * math.sin(math.pi * min(max(t, 0), 1)) ** 0.75
    pts: list[Point] = [(0.0, 0.0), (0.06, w(0.06) * 0.8)]
    for k in range(teeth):
        t = 0.12 + k * 0.8 / teeth
        pts += [(t, w(t) - depth), (t + 0.8 / teeth * 0.75, w(t + 0.8 / teeth * 0.75) + 0.01)]
    return (*pts, (1.0, 0.0))


SHAPES = [
    Shape("rund", "rund (Pilea, Peperomia)", ((0, 0), (0.05, 0.14), (0.18, 0.3), (0.42, 0.39), (0.68, 0.36), (0.87, 0.24), (0.97, 0.09), (1, 0))),
    Shape("herz", "herzfoermig (Philodendron, Pothos)", ((0, 0), (-0.05, 0.08), (-0.06, 0.2), (0.03, 0.3), (0.2, 0.35), (0.44, 0.31), (0.7, 0.19), (0.89, 0.07), (1, 0))),
    Shape("lanzett", "lanzettlich (Ficus, Oleander)", ((0, 0), (0.08, 0.07), (0.3, 0.15), (0.58, 0.15), (0.84, 0.08), (1, 0))),
    Shape("gezahnt", "gezahnt (Basilikum, Minze)", serrated(), sharp=True),
    Shape("gelappt", "gelappt (Eiche, Feige)", ((0, 0), (0.06, 0.16), (0.18, 0.31), (0.29, 0.17), (0.43, 0.36), (0.55, 0.19), (0.69, 0.3), (0.8, 0.14), (0.91, 0.13), (1, 0))),
    Shape("sukkulent", "sukkulent (Jadebaum)", ((0, 0), (0.06, 0.13), (0.28, 0.25), (0.6, 0.28), (0.84, 0.21), (0.96, 0.1), (1, 0))),
]


def region(a: list[Point], b: list[Point]) -> str:
    """Area between two edges with the same end points (b runs back)."""
    return curve(a) + curve(b[::-1], start=" L") + " Z"


def detail(shape: Shape) -> str:
    """Inner detail of the leaf, clipped to its outline (same layers as kami-base-3d.svg)."""
    s = shape
    fwd = [p for p in s.side if p[0] >= 0.04]
    up = [(t, v) for t, v in fwd]
    lo = [(t, -v) for t, v in fwd]
    mid = [(0.0, 0.0), (0.5, 0.0), (1.0, 0.0)]
    parts = [
        # lit upper half in two steps, shadow crescent and deep shadow at the base
        f'<path d="{region([(0, 0), *[(t, v * 1.2) for t, v in up]], mid)}" fill="#66bb6a"/>',
        f'<path d="{region([(0.06, 0.02), *[(t, v * 0.72) for t, v in up if t < 0.92]], [(0.06, 0.02), (0.5, 0.03), (0.9, 0.02)])}" fill="#81c784"/>',
        f'<path d="{region([(0, 0), *[(t, v * 1.2) for t, v in lo]], [(0, 0), *[(t, v * 0.55) for t, v in lo]])}" fill="#43a047"/>',
        f'<path d="{region([(0, 0), *[(t, v * 1.2) for t, v in lo if t < 0.5]], [(0, 0), *[(t, v * (0.6 + 1.2 * t)) for t, v in lo if t < 0.5]])}" fill="#2e7d32"/>',
        f'<ellipse cx="{at(1.0, 0)[0]:.1f}" cy="{at(1.0, 0)[1]:.1f}" rx="{LEN * 0.07:.1f}" ry="{LEN * 0.07:.1f}" fill="#aed581"/>',
        # highlight stroke and inner contours along both edges
        f'<path d="{curve([(t, s.width(t) * 0.5) for t in (0.22, 0.4, 0.58, 0.74)])}" fill="none" stroke="#e8f5e9" stroke-width="4" stroke-linecap="round"/>',
        f'<path d="{curve([(t, v * 0.86) for t, v in lo if t < 0.95], s.sharp)}" fill="none" stroke="#2e7d32" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<path d="{curve([(t, v * 0.86) for t, v in up if t < 0.95], s.sharp)}" fill="none" stroke="#c8f7c5" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
    ]
    dark, light = [], []
    for t in (0.18, 0.34, 0.5, 0.66, 0.8):
        reach = min(t + 0.13, 0.95)
        for sign in (1, -1):
            w = s.width(reach)
            d = curve([(t, 0), (t + 0.06, sign * w * 0.4), (reach, sign * w * 0.72)])
            dark.append(f'<path d="{d}"/>')
            if sign == 1:
                light.append(f'<path d="{curve([(t + 0.012, 0.012), (t + 0.07, w * 0.4), (reach, w * 0.66)])}"/>')
    parts.append(
        f'<g fill="none" stroke-linecap="round"><g stroke="#2e7d32" stroke-width="4">{"".join(dark)}</g>'
        f'<g stroke="#a5d6a7" stroke-width="2">{"".join(light)}</g></g>'
    )
    return "".join(parts)


def leaf_group(shape: Shape) -> str:
    midrib = curve([(0.015, 0), (0.45, -0.025), (0.86, 0)])
    glint = curve([(0.05, 0.012), (0.45, -0.01), (0.82, 0.008)])
    return (
        '    <g id="leaf">\n'
        '      <use href="#leaf-shape" fill="#4caf50"/>\n'
        f'      <g clip-path="url(#leaf-clip)">{detail(shape)}</g>\n'
        '      <use href="#leaf-shape" fill="url(#g-leaf)"/>\n'
        f'      <path d="{midrib}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>\n'
        f'      <path d="{glint}" fill="none" stroke="#c8f7c5" stroke-width="2.5" stroke-linecap="round"/>\n'
        f'      <use href="#leaf-shape" fill="none" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>\n'
        "    </g>\n"
    )


LEAF_SHAPE = re.compile(r'<path id="leaf-shape" d="[^"]*"/>')
LEAF_GROUP = re.compile(r'    <g id="leaf">\n.*?\n    </g>\n(?=    <!-- 3D)', re.S)


def render(base_svg: str, shape: Shape) -> str:
    svg, n1 = LEAF_SHAPE.subn(f'<path id="leaf-shape" d="{shape.outline}"/>', base_svg)
    svg, n2 = LEAF_GROUP.subn(lambda _: leaf_group(shape), svg)
    if (n1, n2) != (1, 1):
        raise ValueError("base SVG must define #leaf-shape and the #leaf group exactly once")
    return re.sub(r"<title>[^<]*</title>", f"<title>Kami – Blattform {shape.label}</title>", svg, count=1)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args()
    base_svg = BASE_3D.read_text(encoding="utf-8")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for shape in SHAPES:
        dst = args.out_dir / f"kami-leafshape-{shape.name}.svg"
        dst.write_text(render(base_svg, shape), encoding="utf-8")
        print(dst.relative_to(ROOT) if dst.is_relative_to(ROOT) else dst)


if __name__ == "__main__":
    main()
