"""Compose the README banner: KAMI painting a potted plant on a canvas at an easel.

Wide format (1600x560) with a soft background card, so the banner reads on light and dark
README themes. Same builder and 3D look as the illustration series (compose.py), no lettering:
the README heading carries the name.

    uv run python scripts/kami/banner.py [--out PATH]
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from compose import (
    DEPTH_DEFS,
    OL,
    ROOT,
    Arm,
    Placement,
    g,
    ground,
    kami,
    line,
    lit,
    outlined,
    plant_leaf,
    pose,
    sparkle,
)
from features import mini_pot

W, H = 1600, 560
FLOOR = 486  # scene y where everything stands
OUT = ROOT / "exports/banner/kamerplanter-artwork-banner.svg"

WOOD, WOOD_DARK, WOOD_LIGHT = "#a1887f", "#795548", "#bcaaa4"
PAINTS = ["#66bb6a", "#ffa726", "#5c6bc0", "#ef5350", "#ffee58", "#4fc3f7"]

# Canvas on the easel (scene coordinates).
CX0, CY0, CW, CH = 930, 96, 320, 240


# ---------------------------------------------------------------- props


def brush(length: float, tip: str) -> str:
    """Paint brush from the origin along +x: handle, ferrule, bristles dipped in `tip`."""
    return (
        outlined(f"M0 -7 L{length} -5 L{length} 5 L0 7 Q-8 0 0 -7 Z", "#ef5350", 5)
        + line(f"M4 -2 L{length - 6} -1", 3, "#f48fb1")
        + outlined(f"M{length} -8 L{length + 26} -9 L{length + 26} 9 L{length} 8 Z", "#bdbdbd", 5)
        + outlined(f"M{length + 26} -9 Q{length + 50} -10 {length + 66} 0 Q{length + 50} 10 {length + 26} 9 Z", tip, 5)
    )


def palette() -> str:
    """Kidney-shaped wooden palette with paint blobs and a thumb hole at the right (local units)."""
    shape = "M-140 -20 C-150 -100 -20 -120 70 -96 C150 -74 170 -10 140 30 C120 56 80 30 60 60 C34 96 -120 100 -140 -20 Z"
    blobs = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{OL}" stroke-width="5"/>'
        for (x, y, r), c in zip([(-92, -32, 24), (-40, -72, 22), (22, -78, 22), (80, -58, 20), (-96, 30, 20), (-36, 48, 22)], PAINTS)
    )
    return (
        outlined(shape, WOOD_LIGHT, 8)
        + line("M-120 -40 C-118 -86 -20 -100 50 -86", 6, "#d7ccc8")
        + blobs
        + f'<ellipse cx="96" cy="2" rx="22" ry="18" fill="{WOOD_DARK}" stroke="{OL}" stroke-width="6"/>'
    )


def painting() -> str:
    """What KAMI has painted so far: the model plant in front of a sunny sky."""
    x0, y0, w, h = CX0 + 16, CY0 + 16, CW - 32, CH - 32
    hill = f"M{x0} {y0 + h - 60} Q{x0 + w * 0.3} {y0 + h - 100} {x0 + w * 0.6} {y0 + h - 70} T{x0 + w} {y0 + h - 84} L{x0 + w} {y0 + h} L{x0} {y0 + h} Z"
    strokes = "".join(line(f"M{x0 + dx} {y0 + dy} q14 -8 28 0 t28 0", 4, "#e1f5fe") for dx, dy in [(30, 40), (60, 66), (200, 30)])
    return (
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#b3e5fc"/>'
        + strokes
        + f'<circle cx="{x0 + w - 52}" cy="{y0 + 48}" r="28" fill="#ffee58" stroke="#ffb74d" stroke-width="6"/>'
        + f'<path d="{hill}" fill="#aed581"/>'
        + g(x0 + w * 0.42, y0 + h - 14, mini_pot(0, 0, 1.0, "flower"), 0.62)
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{OL}" stroke-width="4"/>'
    )


def easel() -> str:
    """A-frame easel with the canvas resting on its ledge."""
    mx, top = CX0 + CW / 2, CY0 - 40
    legs = "".join(
        line(f"M{mx} {top + 20} L{x} {FLOOR}", 24) + line(f"M{mx} {top + 20} L{x} {FLOOR}", 13, c)
        for x, c in [(mx, WOOD_DARK), (CX0 + 10, WOOD), (CX0 + CW - 10, WOOD)]
    )
    ledge_y = CY0 + CH
    return (
        ground(mx, 210, FLOOR)
        + legs
        + outlined(f"M{CX0 - 26} {ledge_y - 4} L{CX0 + CW + 26} {ledge_y - 4} L{CX0 + CW + 26} {ledge_y + 20} L{CX0 - 26} {ledge_y + 20} Z", WOOD, 6)
        + outlined(f"M{CX0 - 12} {CY0 - 12} L{CX0 + CW + 12} {CY0 - 12} L{CX0 + CW + 12} {CY0 + CH + 6} L{CX0 - 12} {CY0 + CH + 6} Z", "#eeeeee", 7)
        + outlined(f"M{CX0} {CY0} L{CX0 + CW} {CY0} L{CX0 + CW} {CY0 + CH} L{CX0} {CY0 + CH} Z", "#ffffff", 5)
        + painting()
        + outlined(f"M{mx - 34} {top} L{mx + 34} {top} L{mx + 34} {CY0 + 4} L{mx - 34} {CY0 + 4} Z", WOOD, 6)
    )


def stool_with_model(cx: float) -> str:
    """The model: a flowering pot plant on a small wooden stool."""
    top = FLOOR - 120
    legs = "".join(line(f"M{cx + dx} {top + 10} L{cx + dx * 1.3} {FLOOR}", 20) + line(f"M{cx + dx} {top + 10} L{cx + dx * 1.3} {FLOOR}", 10, WOOD)
                   for dx in (-56, 56))
    return (
        ground(cx, 110, FLOOR)
        + legs
        + outlined(f"M{cx - 90} {top - 14} L{cx + 90} {top - 14} L{cx + 90} {top + 12} L{cx - 90} {top + 12} Z", WOOD, 6)
        + mini_pot(cx, top - 14, 0.86, "flower")
    )


def brush_jar(cx: float) -> str:
    """Jar of brushes and two paint tubes on the floor."""
    jar = (
        outlined(f"M{cx - 46} {FLOOR - 120} L{cx + 46} {FLOOR - 120} L{cx + 40} {FLOOR} L{cx - 40} {FLOOR} Z", "#4fc3f7", 6)
        + f'<path d="M{cx + 14} {FLOOR - 112} L{cx + 36} {FLOOR - 112} L{cx + 30} {FLOOR - 8} L{cx + 10} {FLOOR - 8} Z" fill="#81d4fa"/>'
        + outlined(f"M{cx - 54} {FLOOR - 134} L{cx + 54} {FLOOR - 134} L{cx + 54} {FLOOR - 114} L{cx - 54} {FLOOR - 114} Z", "#29b6f6", 6)
    )
    brushes = "".join(g(cx + dx, FLOOR - 40, brush(120, c), rot=r) for dx, c, r in [(-16, "#66bb6a", -112), (4, "#5c6bc0", -90), (20, "#ffa726", -70)])
    tubes = "".join(
        g(x, FLOOR - 14, outlined("M-44 -14 L30 -12 L30 12 L-44 14 Q-52 0 -44 -14 Z", "#eeeeee", 5)
          + f'<rect x="-30" y="-8" width="40" height="16" fill="{c}"/>'
          + outlined("M30 -9 L48 -9 L48 9 L30 9 Z", c, 5), rot=r)
        for x, c, r in [(cx + 120, "#ef5350", -4), (cx + 210, "#66bb6a", 6)]
    )
    return ground(cx + 80, 170, FLOOR) + brushes + jar + tubes


# ---------------------------------------------------------------- scene


def background() -> str:
    """Rounded card with a soft mint gradient, a floor band and pale leaf shapes (not lit)."""
    leaves_ = "".join(
        g(x, y, plant_leaf(ln, c, c), s=1, rot=r).replace(f'stroke="{OL}"', 'stroke="none"').replace('"#2e7d32"', '"#c5e1a5"')
        for x, y, ln, r, c in [(70, 150, 170, 30, "#dcedc8"), (110, 190, 120, -20, "#e6f2d8"), (1540, 110, 150, -35, "#dcedc8"), (1500, 140, 100, 15, "#e6f2d8")]
    )
    return (
        "<defs>"
        '<linearGradient id="g-banner" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#f6fbef"/><stop offset="1" stop-color="#e3f1d4"/>'
        "</linearGradient>"
        '<clipPath id="c-banner"><rect width="1600" height="560" rx="36"/></clipPath>'
        "</defs>"
        '<g clip-path="url(#c-banner)">'
        '<rect width="1600" height="560" fill="url(#g-banner)"/>'
        + leaves_
        + f'<path d="M0 {FLOOR - 6} Q400 {FLOOR - 22} 800 {FLOOR - 8} T1600 {FLOOR - 14} L1600 560 L0 560 Z" fill="#c5e1a5"/>'
        + f'<path d="M0 {FLOOR - 6} Q400 {FLOOR - 22} 800 {FLOOR - 8} T1600 {FLOOR - 14}" fill="none" stroke="#aed581" stroke-width="6"/>'
        + "</g>"
    )


def scene() -> str:
    place = Placement(640, 0.5, baseline=FLOOR)
    left = Arm((270, 760), (200, 740), (180, 700))
    right = Arm((780, 700), (860, 650), (900, 620))
    extra = g(84, 700, palette(), 1.0, -12) + g(900, 620, brush(200, "#66bb6a"), 1.3, -38)
    reach = (200 + 66) * 1.3  # brush length incl. bristles, in local units
    tip = place.to_scene((900 + reach * math.cos(math.radians(38)), 620 - reach * math.sin(math.radians(38))))
    dab = line(f"M{tip[0] - 4:.0f} {tip[1] + 4:.0f} q12 -14 30 -10 t26 -6", 7, "#66bb6a")
    sparks = sparkle(820, 90, 20) + sparkle(1330, 70, 16, "#66bb6a") + sparkle(430, 110, 14, "#5c6bc0")
    return (
        brush_jar(210) + easel() + dab + stool_with_model(1420)
        + kami("happy", left, right, pose("aufrecht"), place, extra=extra)
        + sparks
    )


def render() -> str:
    title = "Kami – Kamerplanter Artwork banner"
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f"<!-- {title}, generated by scripts/kami/banner.py -->\n"
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
        f"<title>{title}</title>\n{DEPTH_DEFS}{background()}{lit(scene())}\n</svg>\n"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(), encoding="utf-8")
    print(args.out.relative_to(ROOT) if args.out.is_relative_to(ROOT) else args.out)


if __name__ == "__main__":
    main()
