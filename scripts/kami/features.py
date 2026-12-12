"""Compose the feature illustrations as vectors.

Scenes follow prompts/feature-kami-kernfunktionen.md (12 core features) and
prompts/feature-kami-fachmodule.md (10 modules): KAMI (compose.py) with an emotion, a leaf pose,
two drawn arms and one or two hand-drawn props.

    uv run python scripts/kami/features.py [--out-dir DIR] [--only dashboard,care]
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import leaves
from compose import (
    ground,
    g,
    outlined,
    plant_leaf,
    sparkle,
    sun,
    water_drop,
    BASELINE,
    OL,
    REST_L,
    ROOT,
    Arm,
    Placement,
    document,
    helmet,
    kami,
    line,
    magnifier,
    pose,
    question_mark,
    write_all,
)

OUT_DIR = ROOT / "exports/illustrations/features"

CURIOUS = leaves.Pose("neugierig", "", "", 6, -22)
HIP_L = Arm((288, 744), (284, 806), (332, 816))  # hand resting on the pot side
WAVE_UP_L = Arm((300, 700), (250, 640), (236, 574))
WAVE_UP_R = Arm((730, 700), (780, 640), (794, 574))
FLEX_L = Arm((250, 740), (170, 640), (226, 548))
FLEX_R = Arm((780, 740), (860, 640), (804, 548))
OPEN_L = Arm((290, 720), (240, 690), (210, 650))
OPEN_R = Arm((740, 720), (790, 690), (820, 650))


# ---------------------------------------------------------------- small helpers


def mini_pot(x: float, bottom: float, s: float, plant: str) -> str:
    """Faceless terracotta pot with a plant (not a character)."""
    pot = (
        outlined("M-60 -110 L60 -110 L48 0 L-48 0 Z", "#8d6e63", 6)
        + '<path d="M-56 -76 L56 -76 L53 -52 L-53 -52 Z" fill="#a1887f"/>'
        + '<path d="M30 -106 L56 -106 L46 -4 L20 -4 Z" fill="#6d4c41"/>'
        + outlined("M-60 -110 L60 -110 L48 0 L-48 0 Z", "none", 6)
        + outlined("M-70 -130 L70 -130 L70 -104 L-70 -104 Z", "#8d6e63", 6)
        + '<rect x="-64" y="-126" width="22" height="18" fill="#a68e85"/>'
        + '<ellipse cx="0" cy="-130" rx="62" ry="8" fill="#795548" stroke="#1b5e20" stroke-width="4"/>'
    )
    if plant == "seedling":
        top = line("M0 -130 Q-4 -170 0 -196", 12) + line("M0 -130 Q-4 -170 0 -196", 6, "#43a047")
        top += g(0, -192, plant_leaf(70), rot=-48) + g(0, -192, plant_leaf(70), rot=48)
    elif plant == "bushy":
        top = "".join(g(dx, -128, plant_leaf(ln), rot=r) for dx, ln, r in [(-20, 120, -40), (20, 120, 40), (-8, 140, -12), (10, 135, 14), (0, 110, 70), (0, 110, -70)])
    elif plant == "flower":
        top = line("M0 -130 L0 -230", 12) + line("M0 -130 L0 -230", 6, "#43a047")
        top += g(0, -150, plant_leaf(70), rot=-60) + g(0, -170, plant_leaf(70), rot=55)
        petals = "".join(
            f'<ellipse cx="{22 * math.cos(math.radians(a)):.1f}" cy="{-240 + 22 * math.sin(math.radians(a)):.1f}" rx="16" ry="16" fill="#ab47bc" stroke="{OL}" stroke-width="5"/>'
            for a in range(0, 360, 60)
        )
        top += petals + f'<circle cx="0" cy="-240" r="14" fill="#ffb74d" stroke="{OL}" stroke-width="5"/>'
    else:  # succulent
        top = "".join(g(0, -128, plant_leaf(ln, "#43a047", "#66bb6a"), rot=r) for ln, r in [(80, -70), (80, 70), (96, -35), (96, 35), (104, 0)])
    return g(x, bottom, top + pot, s)


def book(x: float, y: float, s: float = 1.0, sketch: str = "leaf") -> str:
    """Open book lying slightly tilted, blank pages with a drawing."""
    left = "M0 0 C-60 -22 -130 -22 -190 -6 L-190 -150 C-130 -166 -60 -166 0 -144 Z"
    right = "M0 0 C60 -22 130 -22 190 -6 L190 -150 C130 -166 60 -166 0 -144 Z"
    cover = "M-204 8 C-130 -10 -60 -8 0 12 C60 -8 130 -10 204 8 L204 -138 L190 -150 L190 -6 C130 -22 60 -22 0 0 C-60 -22 -130 -22 -190 -6 L-190 -150 L-204 -138 Z"
    lines_ = "".join(line(f"M{x0} {y0} C{x0 + 40} {y0 - 6} {x0 + 80} {y0 - 6} {x0 + 120} {y0 + 2}", 4, "#bdbdbd") for x0, y0 in [(30, -40), (30, -64)])
    if sketch == "leaf":
        drawing = g(-96, -40, plant_leaf(80, "none", "#98ee99"), rot=-30) + g(-96, -40, line("M0 0 L-30 30", 5, "#43a047"))
        drawing += g(110, -96, plant_leaf(46, "#98ee99", "#ffffff"), rot=30)
    elif sketch == "diary":  # entry lines on the left page, photo of the plant on the right
        lines_ = "".join(line(f"M{x0} {y0} C{x0 + 40} {y0 - 6} {x0 + 80} {y0 - 6} {x0 + 120} {y0 + 2}", 4, "#bdbdbd") for x0, y0 in [(-160, -40), (-160, -64), (-160, -88), (-160, -112)])
        drawing = g(96, -70, polaroid(), rot=8)
    else:  # flower study
        drawing = g(-96, -30, plant_leaf(60, "none", "#98ee99"), rot=-20) + "".join(
            f'<circle cx="{-96 + 16 * math.cos(math.radians(a)):.1f}" cy="{-110 + 16 * math.sin(math.radians(a)):.1f}" r="11" fill="none" stroke="#ab47bc" stroke-width="4"/>'
            for a in range(0, 360, 72)
        ) + g(110, -100, plant_leaf(50, "none", "#98ee99"), rot=40)
    return g(x, y,
             outlined(cover, "#5c6bc0", 7)
             + outlined(left, "#ffffff", 6) + outlined(right, "#fafafa", 6)
             + '<path d="M0 -144 L0 0" stroke="#bdbdbd" stroke-width="5"/>'
             + '<path d="M-190 -150 C-130 -166 -60 -166 0 -144 L0 -128 C-60 -150 -130 -150 -190 -134 Z" fill="#eeeeee"/>'
             + lines_ + drawing, s)


def polaroid() -> str:
    """Small instant photo of a potted plant, centred on (0, 0)."""
    return (
        outlined("M-58 -62 L58 -62 L58 70 L-58 70 Z", "#ffffff", 5)
        + '<rect x="-46" y="-50" width="92" height="88" fill="#b3e5fc"/>'
        + '<rect x="-46" y="10" width="92" height="28" fill="#c5e1a5"/>'
        + outlined("M-18 8 L18 8 L14 34 L-14 34 Z", "#8d6e63", 4)
        + g(0, 8, plant_leaf(40), rot=-40) + g(0, 8, plant_leaf(40), rot=40) + g(0, 8, plant_leaf(46), rot=0)
        + f'<rect x="-46" y="-50" width="92" height="88" fill="none" stroke="{OL}" stroke-width="4"/>'
    )


def pencil(hx: float, hy: float) -> str:
    """Pencil held at (hx, hy), tip pointing down-right onto the page."""
    return g(hx, hy,
             outlined("M-60 -10 L60 -10 L60 10 L-60 10 Z", "#ffb74d", 6)
             + '<path d="M-56 2 L56 2 L56 7 L-56 7 Z" fill="#d69a41"/>'
             + outlined("M60 -10 L96 0 L60 10 Z", "#ffe0b2", 6)
             + f'<path d="M86 -3 L96 0 L86 3 Z" fill="{OL}"/>'
             + outlined("M-80 -10 L-60 -10 L-60 10 L-80 10 Q-88 0 -80 -10 Z", "#f48fb1", 6)
             + line("M-60 -10 L-60 10", 6, "#bdbdbd"), 1.0, 38)


def watering_log(x0: float, y0: float) -> str:
    """Log card: one row per watering, a drop and an amount bar each."""
    rows = ""
    for i, amount in enumerate((110, 70, 130)):
        yy = y0 + 66 + i * 56
        rows += water_drop(x0 + 44, yy - 2, 0.55)
        rows += line(f"M{x0 + 78} {yy} L{x0 + 78 + amount} {yy}", 14) + line(f"M{x0 + 78} {yy} L{x0 + 78 + amount} {yy}", 7, "#4fc3f7")
    return (
        f'<rect x="{x0 + 10}" y="{y0 + 10}" width="230" height="230" rx="16" fill="#9fa6d9" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0}" y="{y0}" width="230" height="230" rx="16" fill="#ffffff" stroke="{OL}" stroke-width="7"/>'
        f'<path d="M{x0 + 16} {y0} L{x0 + 214} {y0} Q{x0 + 230} {y0} {x0 + 230} {y0 + 16} L{x0 + 230} {y0 + 30} L{x0} {y0 + 30} L{x0} {y0 + 16} Q{x0} {y0} {x0 + 16} {y0} Z" fill="#4fc3f7" stroke="{OL}" stroke-width="7"/>'
        + rows
    )


def substrate_bag(cx: float, yb: float = BASELINE) -> str:
    """Open substrate sack, soil heaped in the mouth, perlite flecks, a leaf badge instead of a label."""
    w, h = 230, 280
    x0, xr, y0 = cx - w / 2, cx + w / 2, yb - h
    body = f"M{x0 + 10} {y0} L{xr - 10} {y0} L{xr + 6} {yb - 20} Q{xr + 6} {yb} {xr - 14} {yb} L{x0 + 14} {yb} Q{x0 - 6} {yb} {x0 - 6} {yb - 20} Z"
    flecks = "".join(f'<circle cx="{cx + dx}" cy="{y0 - 6 + dy}" r="{r}" fill="#fafafa"/>' for dx, dy, r in [(-60, 2, 5), (-20, -14, 4), (24, -4, 6), (62, 4, 4), (0, 6, 3)])
    return (
        outlined(body, "#66bb6a")
        + f'<path d="M{xr - 60} {y0 + 4} L{xr - 12} {y0 + 4} L{xr + 2} {yb - 22} Q{xr + 2} {yb - 4} {xr - 16} {yb - 4} L{xr - 50} {yb - 4} Z" fill="#43a047"/>'
        + line(f"M{x0 + 24} {y0 + 30} L{x0 + 18} {yb - 40}", 8, "#98ee99")
        + outlined(f"M{x0 + 6} {y0 + 4} C{x0 + 30} {y0 - 50} {xr - 30} {y0 - 50} {xr - 6} {y0 + 4} Z", "#795548", 6)
        + flecks
        + outlined(f"M{x0 - 4} {y0 + 2} L{xr + 4} {y0 + 2} L{xr - 2} {y0 + 34} L{x0 + 2} {y0 + 34} Z", "#2e7d32", 6)
        + f'<circle cx="{cx}" cy="{y0 + 140}" r="54" fill="#fafafa" stroke="{OL}" stroke-width="6"/>'
        + g(cx - 4, y0 + 168, plant_leaf(70), rot=20)
        + line(f"M{x0 + 50} {yb - 50} L{xr - 50} {yb - 50}", 7, "#43a047")
    )


def trowel(hx: float, hy: float) -> str:
    """Hand trowel held at the grip (hx, hy), blade pointing down-right with a bit of soil."""
    return g(hx, hy,
             outlined("M-50 -12 L20 -12 L20 12 L-50 12 Q-62 0 -50 -12 Z", "#8d6e63", 6)
             + line("M-44 -4 L12 -4", 5, "#a1887f")
             + line("M20 0 L44 0", 14) + line("M20 0 L44 0", 6, "#bdbdbd")
             + outlined("M44 -30 C90 -34 128 -14 140 0 C128 14 90 34 44 30 Z", "#bdbdbd", 6)
             + '<path d="M60 8 C90 10 118 6 136 0 C124 16 90 30 56 26 Z" fill="#9e9e9e"/>'
             + outlined("M96 -16 C112 -26 132 -14 130 -2 C116 -6 104 -6 92 -6 Z", "#795548", 5), 1.4, 40)


def bed_plan(x0: float = 570, y0: float = 130, w: float = 340, h: float = 300) -> str:
    """Raised bed seen from above: wooden frame, soil, beds split into cells with different crops."""
    cells = ""
    cw, ch = (w - 40) / 3, (h - 40) / 2
    crops = ["leaf", "dots", "flower", "dots", "leaf", "row"]
    for i, kind in enumerate(crops):
        cx0, cy0 = x0 + 20 + (i % 3) * cw, y0 + 20 + (i // 3) * ch
        mx, my = cx0 + cw / 2, cy0 + ch / 2
        if kind == "leaf":
            cells += "".join(g(mx + dx, my + dy, plant_leaf(34), rot=r) for dx, dy, r in [(-22, -20, -40), (22, -20, 40), (-22, 26, -40), (22, 26, 40)])
        elif kind == "dots":
            cells += "".join(f'<circle cx="{mx + dx}" cy="{my + dy}" r="14" fill="#ffa726" stroke="{OL}" stroke-width="4"/>' for dx, dy in [(-26, -24), (26, -24), (-26, 26), (26, 26), (0, 0)])
        elif kind == "flower":
            cells += "".join(f'<circle cx="{mx + dx}" cy="{my + dy}" r="16" fill="#ab47bc" stroke="{OL}" stroke-width="4"/><circle cx="{mx + dx}" cy="{my + dy}" r="6" fill="#ffb74d"/>' for dx, dy in [(-24, -22), (24, 24), (-24, 26), (24, -22)])
        else:
            cells += "".join(line(f"M{mx - 34} {my + dy} L{mx + 34} {my + dy}", 12, "#43a047") for dy in (-30, 0, 30))
    dividers = "".join(line(f"M{x0 + 20 + c * cw} {y0 + 20} L{x0 + 20 + c * cw} {y0 + h - 20}", 10, "#a1887f") for c in (1, 2))
    dividers += line(f"M{x0 + 20} {y0 + h / 2} L{x0 + w - 20} {y0 + h / 2}", 10, "#a1887f")
    return (
        f'<rect x="{x0 + 12}" y="{y0 + 12}" width="{w}" height="{h}" rx="14" fill="#6d4c41" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="14" fill="#8d6e63" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0 + 20}" y="{y0 + 20}" width="{w - 40}" height="{h - 40}" rx="6" fill="#795548" stroke="{OL}" stroke-width="5"/>'
        + dividers + cells
        + line(f"M{x0 + 14} {y0 + 10} L{x0 + w - 60} {y0 + 10}", 5, "#a1887f")
    )


def data_sheet(hx: float, hy: float) -> str:
    """Sheet with a table and a leaf badge, held at its lower left corner (hx, hy)."""
    x0, y0 = hx - 10, hy - 200
    rows = "".join(
        f'<circle cx="{x0 + 34}" cy="{y0 + 90 + i * 34}" r="9" fill="{c}" stroke="{OL}" stroke-width="3"/>'
        + line(f"M{x0 + 56} {y0 + 90 + i * 34} L{x0 + 140} {y0 + 90 + i * 34}", 7, "#bdbdbd")
        for i, c in enumerate(("#66bb6a", "#ffa726", "#ab47bc"))
    )
    return (
        outlined(f"M{x0} {y0} L{x0 + 128} {y0} L{x0 + 170} {y0 + 42} L{x0 + 170} {y0 + 210} L{x0} {y0 + 210} Z", "#ffffff", 6)
        + outlined(f"M{x0 + 128} {y0} L{x0 + 128} {y0 + 42} L{x0 + 170} {y0 + 42} Z", "#e0e0e0", 5)
        + g(x0 + 50, y0 + 56, plant_leaf(44), rot=50) + rows
    )


def database(cx: float, yb: float = BASELINE) -> str:
    """Stacked data cylinder on the ground, three discs."""
    rx, ry, dh = 120, 34, 70
    out = ""
    for i in range(3):
        top = yb - ry - (i + 1) * dh
        out += (
            f'<path d="M{cx - rx} {top} L{cx - rx} {top + dh} A{rx} {ry} 0 0 0 {cx + rx} {top + dh} L{cx + rx} {top} Z" fill="#5c6bc0" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M{cx + rx - 50} {top + 30} L{cx + rx - 50} {top + dh + 28} A{rx} {ry} 0 0 0 {cx + rx} {top + dh} L{cx + rx} {top} Z" fill="#3f51b5"/>'
            f'<circle cx="{cx - rx + 34}" cy="{top + dh / 2 + 14}" r="7" fill="#98ee99" stroke="{OL}" stroke-width="3"/>'
        )
    top = yb - ry - 3 * dh
    return out + f'<ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}" fill="#9fa6d9" stroke="{OL}" stroke-width="7"/>'


def import_arrow(x0: float, y0: float, x1: float, y1: float) -> str:
    d = f"M{x0} {y0} C{x0 + 90} {y0 - 40} {x1} {y1 - 120} {x1} {y1 - 40}"
    head = f"M{x1 - 30} {y1 - 46} L{x1} {y1} L{x1 + 30} {y1 - 46} Z"
    return line(d, 26) + line(d, 14, "#66bb6a") + outlined(head, "#66bb6a", 6)


def glasses() -> str:
    """Thin round glasses with clear lenses (local KAMI coordinates, §11.2 rule 2)."""
    return "".join(
        f'<circle cx="{x}" cy="742" r="40" fill="none" stroke="#5c6bc0" stroke-width="8"/>'
        f'<path d="M{x - 24} 722 A30 30 0 0 1 {x + 4} 710" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>'
        for x in (447, 588)
    ) + line("M487 738 Q517 724 548 738", 8, "#5c6bc0") + line("M407 738 L370 728", 8, "#5c6bc0") + line("M628 738 L664 728", 8, "#5c6bc0")


def apron() -> str:
    """White apron around the lower pot (local KAMI coordinates, §11.2 rule 5)."""
    d = "M352 812 L679 812 L669 878 Q664 905 637 905 L393 905 Q366 905 361 878 Z"
    return (
        outlined(d, "#fafafa", 7)
        + '<path d="M600 812 L679 812 L669 878 Q664 905 637 905 L590 905 Q618 860 600 812 Z" fill="#e0e0e0"/>'
        + line("M352 812 L679 812", 12, "#5c6bc0")
        + outlined("M430 836 L500 836 L496 880 L434 880 Z", "#ffffff", 5)
        + line("M482 826 L482 850", 8, "#5c6bc0")
    )


def fleece() -> str:
    """Protective fleece wrapped around the pot, tied below the rim."""
    d = "M344 806 C420 824 610 824 686 806 L668 878 Q664 905 637 905 L393 905 Q366 905 361 878 Z"
    folds = "".join(line(f"M{x} {y0} Q{x + 6} {y0 + 30} {x - 4} {y0 + 70}", 5, "#cbcbcb") for x, y0 in [(390, 830), (430, 836), (600, 836), (640, 830)])
    return (
        outlined(d, "#eeeeee", 7)
        + '<path d="M610 822 C640 818 666 812 686 806 L668 878 Q664 905 637 905 L600 905 Q636 860 610 822 Z" fill="#e0e0e0"/>'
        + folds
        + line("M346 812 Q517 840 684 812", 14)
        + line("M346 812 Q517 840 684 812", 7, "#b3e5fc")
        + outlined("M684 812 C724 800 748 826 736 856 C722 840 708 830 690 830 Z", "#b3e5fc", 5)
        + outlined("M686 818 C710 846 712 876 694 896 C688 872 684 852 680 830 Z", "#b3e5fc", 5)
    )


def snowflake(x: float, y: float, r: float = 40) -> str:
    arms = "".join(
        f'<g transform="rotate({a})">'
        + line(f"M0 0 L0 {-r}", 12) + line(f"M-12 {-r * 0.62:g} L0 {-r * 0.44:g} L12 {-r * 0.62:g}", 10)
        + line(f"M0 0 L0 {-r}", 5, "#b3e5fc") + line(f"M-12 {-r * 0.62:g} L0 {-r * 0.44:g} L12 {-r * 0.62:g}", 4, "#b3e5fc")
        + "</g>"
        for a in range(0, 360, 60)
    )
    return g(x, y, arms + f'<circle r="8" fill="#ffffff" stroke="{OL}" stroke-width="4"/>')


# ---------------------------------------------------------------- props


def whiteboard(x0: float = 590, y0: float = 170, w: float = 300, h: float = 230) -> str:
    bars = "".join(
        f'<rect x="{x0 + 40 + i * 60}" y="{y0 + h - 30 - bh}" width="38" height="{bh}" fill="{c}" stroke="{OL}" stroke-width="5"/>'
        f'<rect x="{x0 + 46 + i * 60}" y="{y0 + h - 24 - bh}" width="8" height="{bh - 12}" fill="#ffffff"/>'
        for i, (bh, c) in enumerate([(70, "#66bb6a"), (120, "#5c6bc0"), (95, "#ffa726"), (150, "#66bb6a")])
    )
    trend = line(f"M{x0 + 50} {y0 + 120} L{x0 + 120} {y0 + 90} L{x0 + 180} {y0 + 104} L{x0 + 252} {y0 + 50}", 6, "#d32f2f")
    legs = "".join(line(f"M{x0 + dx} {y0 + h} L{x0 + dx + sx} {BASELINE}", 22) + line(f"M{x0 + dx} {y0 + h} L{x0 + dx + sx} {BASELINE}", 12, "#9e9e9e")
                   for dx, sx in [(50, -30), (w - 50, 30)])
    return (
        legs
        + f'<rect x="{x0 - 12}" y="{y0 - 12}" width="{w + 24}" height="{h + 24}" rx="12" fill="#9e9e9e" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="4" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
        + line(f"M{x0 + 26} {y0 + 20} L{x0 + 26} {y0 + h - 30} L{x0 + w - 20} {y0 + h - 30}", 5, "#bdbdbd")
        + bars + trend
        + f'<circle cx="{x0 + 252}" cy="{y0 + 50}" r="9" fill="#d32f2f" stroke="{OL}" stroke-width="4"/>'
        + line(f"M{x0 + w - 70} {y0 + 24} L{x0 + w - 24} {y0 + 24}", 6, "#eeeeee")
        + f'<rect x="{x0 + 30}" y="{y0 + h + 6}" width="60" height="12" rx="6" fill="#5c6bc0" stroke="{OL}" stroke-width="4"/>'
    )


def watering_can(hx: float, hy: float) -> str:
    """Can held by its top handle at (hx, hy), spout pointing right, water falling."""
    x, y = hx + 20, hy + 70
    body = f"M{x - 60} {y - 40} L{x + 60} {y - 40} L{x + 52} {y + 70} L{x - 52} {y + 70} Z"
    spout = f"M{x + 50} {y + 30} L{x + 150} {y - 60} L{x + 162} {y - 46} L{x + 56} {y + 52} Z"
    rose = f"M{x + 140} {y - 74} L{x + 178} {y - 40} L{x + 186} {y - 56} L{x + 156} {y - 86} Z"
    drops = "".join(water_drop(x + 196 + dx, y - 10 + dy, 0.8) for dx, dy in [(0, 0), (24, 30), (-8, 50), (20, 80), (-14, 100)])
    return (
        outlined(spout, "#9e9e9e") + outlined(rose, "#bdbdbd")
        + line(f"M{x - 40} {y - 40} C{x - 40} {y - 110} {x + 40} {y - 110} {x + 40} {y - 40}", 22)
        + line(f"M{x - 40} {y - 40} C{x - 40} {y - 110} {x + 40} {y - 110} {x + 40} {y - 40}", 12, "#9e9e9e")
        + outlined(body, "#bdbdbd")
        + f'<path d="M{x + 24} {y - 36} L{x + 56} {y - 36} L{x + 49} {y + 66} L{x + 20} {y + 66} Z" fill="#9e9e9e"/>'
        + f'<rect x="{x - 48}" y="{y - 30}" width="10" height="90" fill="#cbcbcb"/>'
        + line(f"M{x - 56} {y + 10} L{x + 56} {y + 10}", 6, "#4fc3f7")
        + outlined(body, "none")
        + drops
    )


def bell(x: float, y: float) -> str:
    d = "M-40 30 C-40 -10 -32 -46 0 -48 C32 -46 40 -10 40 30 L52 42 L-52 42 Z"
    return g(x, y,
             line("M-62 -30 Q-72 0 -62 30", 6, "#ffb74d") + line("M62 -30 Q72 0 62 30", 6, "#ffb74d")
             + f'<circle cx="0" cy="-54" r="10" fill="#ffb74d" stroke="{OL}" stroke-width="5"/>'
             + outlined(d, "#ffb74d") + '<path d="M14 -40 C32 -30 36 0 36 30 L24 30 C24 0 22 -24 14 -40 Z" fill="#d69a41"/>'
             + line("M-22 -24 Q-28 0 -28 20", 6, "#ffc774")
             + f'<circle cx="0" cy="50" r="12" fill="#d69a41" stroke="{OL}" stroke-width="5"/>', 1.0, 14)


def calendar(x0: float = 560, y0: float = 140, w: float = 330, h: float = 330) -> str:
    cells, dots = "", ""
    cw, ch = (w - 40) / 5, (h - 110) / 4
    colors = {(1, 0): "#66bb6a", (3, 1): "#ab47bc", (0, 2): "#ffa726", (2, 2): "#66bb6a", (4, 3): "#ab47bc", (2, 0): "#ffa726"}
    for r in range(4):
        for c in range(5):
            cx, cy = x0 + 20 + c * cw, y0 + 90 + r * ch
            cells += f'<rect x="{cx + 3:g}" y="{cy + 3:g}" width="{cw - 6:g}" height="{ch - 6:g}" rx="6" fill="{"#eeeeee" if (r + c) % 2 else "#fafafa"}"/>'
            if (c, r) in colors:
                dots += f'<circle cx="{cx + cw / 2:g}" cy="{cy + ch / 2:g}" r="13" fill="{colors[(c, r)]}" stroke="{OL}" stroke-width="4"/>'
    rings = "".join(line(f"M{x0 + rx} {y0 - 26} L{x0 + rx} {y0 + 20}", 16) + line(f"M{x0 + rx} {y0 - 26} L{x0 + rx} {y0 + 20}", 7, "#bdbdbd") for rx in (70, w / 2, w - 70))
    return (
        f'<rect x="{x0 + 12}" y="{y0 + 12}" width="{w}" height="{h}" rx="16" fill="#9fa6d9" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="16" fill="#ffffff" stroke="{OL}" stroke-width="7"/>'
        f'<path d="M{x0 + 16} {y0} L{x0 + w - 16} {y0} Q{x0 + w} {y0} {x0 + w} {y0 + 16} L{x0 + w} {y0 + 70} L{x0} {y0 + 70} L{x0} {y0 + 16} Q{x0} {y0} {x0 + 16} {y0} Z" fill="#5c6bc0" stroke="{OL}" stroke-width="7"/>'
        + line(f"M{x0 + 30} {y0 + 44} L{x0 + 150} {y0 + 44}", 10, "#7d89cd")
        + cells + dots + rings
        + line(f"M{x0 + w - 70} {y0 + h - 6} Q{x0 + w - 20} {y0 + h - 30} {x0 + w - 6} {y0 + h - 70}", 6, "#bdbdbd")
    )


def checklist(hx: float, hy: float) -> str:
    x0, y0 = hx + 4, hy - 190
    rows = ""
    for i, done in enumerate([True, True, False]):
        yy = y0 + 70 + i * 62
        rows += f'<rect x="{x0 + 26}" y="{yy}" width="36" height="36" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
        rows += line(f"M{x0 + 80} {yy + 18} L{x0 + 160} {yy + 18}", 8, "#bdbdbd")
        if done:
            rows += line(f"M{x0 + 32} {yy + 18} L{x0 + 44} {yy + 30} L{x0 + 68} {yy - 4}", 12) + line(f"M{x0 + 32} {yy + 18} L{x0 + 44} {yy + 30} L{x0 + 68} {yy - 4}", 6, "#66bb6a")
    return (
        f'<rect x="{x0}" y="{y0}" width="190" height="250" rx="14" fill="#795548" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0 + 14}" y="{y0 + 34}" width="162" height="204" rx="4" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
        f'<rect x="{x0 + 60}" y="{y0 - 10}" width="70" height="34" rx="8" fill="#9e9e9e" stroke="{OL}" stroke-width="6"/>'
        f'<rect x="{x0 + 70}" y="{y0 - 4}" width="30" height="7" rx="3" fill="#cbcbcb"/>'
        + rows
    )


def greenhouse(cx: float = 512, w: float = 620, h: float = 420, roof: float = 150) -> str:
    x0, x1, yb = cx - w / 2, cx + w / 2, BASELINE + 10
    ye, yr = yb - h, yb - h - roof
    frame = f"M{x0} {yb} L{x0} {ye} L{cx} {yr} L{x1} {ye} L{x1} {yb}"
    glints = "".join(line(d, 7, "#4fc3f7") for d in [
        f"M{x0 + 30} {ye + 40} L{x0 + 60} {ye + 10}", f"M{x0 + 30} {ye + 80} L{x0 + 96} {ye + 14}",
        f"M{x1 - 90} {ye + 60} L{x1 - 40} {ye + 10}", f"M{cx + 40} {yr + 60} L{cx + 90} {yr + 30}",
    ])
    mullions = "".join(line(f"M{xx} {yb} L{xx} {ye + (abs(xx - cx) - w / 2) * roof / (w / 2) * -1 + 0}", 12) + line(f"M{xx} {yb} L{xx} {ye - (w / 2 - abs(xx - cx)) * roof / (w / 2)}", 5, "#ffffff")
                       for xx in (x0 + w / 4, x1 - w / 4))
    return (
        glints
        + line(f"M{x0} {ye} L{x1} {ye}", 16) + line(f"M{x0} {ye} L{x1} {ye}", 7, "#ffffff")
        + line(f"M{cx} {yr} L{cx} {ye}", 12) + line(f"M{cx} {yr} L{cx} {ye}", 5, "#ffffff")
        + mullions
        + line(frame, 24) + line(frame, 13, "#ffffff") + line(frame.replace(f"L{x1} {yb}", ""), 4, "#bdbdbd")
        + line(f"M{x0 - 20} {yb} L{x1 + 20} {yb}", 28) + line(f"M{x0 - 20} {yb} L{x1 + 20} {yb}", 16, "#795548")
    )


def test_tube(hx: float, hy: float) -> str:
    x, y = hx + 6, hy - 20
    tube = f"M{x - 22} {y - 150} L{x + 22} {y - 150} L{x + 22} {y - 10} A22 22 0 0 1 {x - 22} {y - 10} Z"
    return g(0, 0,
             outlined(tube, "#ffffff")
             + f'<path d="M{x - 18} {y - 80} L{x + 18} {y - 80} L{x + 18} {y - 10} A18 18 0 0 1 {x - 18} {y - 10} Z" fill="#4dd0e1"/>'
             + f'<path d="M{x + 6} {y - 80} L{x + 18} {y - 80} L{x + 18} {y - 10} A18 18 0 0 1 {x + 4} {y + 8} Z" fill="#41afbd"/>'
             + f'<circle cx="{x - 6}" cy="{y - 40}" r="5" fill="#ffffff"/><circle cx="{x + 4}" cy="{y - 60}" r="3" fill="#ffffff"/>'
             + line(f"M{x - 12} {y - 136} L{x - 12} {y - 96}", 5, "#eeeeee")
             + outlined(f"M{x - 30} {y - 162} L{x + 30} {y - 162} L{x + 30} {y - 148} L{x - 30} {y - 148} Z", "#5c6bc0", 5)
             + outlined(tube, "none")
             + "".join(f'<circle cx="{x + dx}" cy="{y - 190 - dy}" r="{r}" fill="#4dd0e1" stroke="{OL}" stroke-width="4"/>' for dx, dy, r in [(-10, 0, 8), (12, 26, 6), (-2, 50, 5)]))


def fertilizer_bottle(x: float, s: float = 1.0) -> str:
    d = "M-70 0 L-70 -170 Q-70 -200 -40 -210 L-30 -250 L30 -250 L40 -210 Q70 -200 70 -170 L70 0 Z"
    return g(x, BASELINE,
             outlined(d, "#5c6bc0")
             + '<path d="M30 -206 Q60 -196 62 -170 L62 -8 L30 -8 Z" fill="#4d5aa1"/>'
             + f'<rect x="-52" y="-150" width="104" height="96" rx="10" fill="#fafafa" stroke="{OL}" stroke-width="5"/>'
             + g(0, -76, plant_leaf(56), 1.0, 0)
             + outlined("M-38 -250 L38 -250 L38 -286 L-38 -286 Z", "#66bb6a")
             + line("M-26 -276 L-26 -260 M-8 -276 L-8 -260 M10 -276 L10 -260", 4, "#2e7d32")
             + line("M-56 -170 L-56 -30", 8, "#7d89cd"), s)


def shield(x: float, y: float, s: float = 1.0) -> str:
    d = "M0 -100 C40 -80 70 -80 88 -84 C92 0 60 70 0 104 C-60 70 -92 0 -88 -84 C-70 -80 -40 -80 0 -100 Z"
    return g(x, y,
             outlined(d, "#2e7d32", 8)
             + '<path d="M0 -100 C40 -80 70 -80 88 -84 C92 0 60 70 0 104 Z" fill="#256428"/>'
             + outlined("M0 -78 C32 -62 56 -62 68 -64 C70 0 46 54 0 82 C-46 54 -70 0 -68 -64 C-56 -62 -32 -62 0 -78 Z", "#66bb6a", 5)
             + g(0, 50, plant_leaf(100, "#98ee99", "#ffffff"))
             + line("M-60 -54 Q-62 -10 -46 26", 7, "#98ee99"), s)


def beetle(x: float, y: float, s: float = 1.0) -> str:
    legs = "".join(line(f"M{dx} {dy} l{lx} {ly}", 6) for dx, dy, lx, ly in [(-20, -10, -22, -12), (-24, 8, -26, 4), (-18, 24, -20, 18), (20, -10, 22, -12), (24, 8, 26, 4), (18, 24, 20, 18)])
    body = (
        f'<ellipse cx="0" cy="8" rx="34" ry="38" fill="#d32f2f" stroke="{OL}" stroke-width="6"/>'
        + line("M0 -28 L0 44", 5)
        + '<circle cx="0" cy="-34" r="18" fill="#1b5e20"/>'
        + "".join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#1b5e20"/>' for cx, cy in [(-16, 0), (16, 0), (-14, 26), (14, 26)])
        + line("M-20 -14 Q-24 0 -20 14", 5, "#dd5d5d")
        + line("M-8 -48 l-10 -18 M8 -48 l10 -18", 5)
        + '<circle cx="-6" cy="-36" r="5" fill="#ffffff"/><circle cx="8" cy="-36" r="5" fill="#ffffff"/>'
    )
    flee = line("M48 -10 l36 -4 M52 14 l40 0 M48 38 l34 4", 6, "#bdbdbd")
    return g(x, y, legs + body + flee, s, -24)


def basket(cx: float = 760) -> str:
    yb, w = BASELINE, 280
    fruits = "".join(
        f'<circle cx="{fx}" cy="{fy}" r="{r}" fill="{c}" stroke="{OL}" stroke-width="6"/>'
        f'<circle cx="{fx - r * 0.35:g}" cy="{fy - r * 0.35:g}" r="{r * 0.22:g}" fill="#ffffff"/>'
        + (line(f"M{fx} {fy - r} l{4} {-14}", 6, "#43a047") if c == "#d32f2f" else "")
        for fx, fy, r, c in [(cx - 90, yb - 150, 42, "#d32f2f"), (cx + 90, yb - 146, 40, "#ffa726"), (cx - 20, yb - 176, 46, "#ffa726"),
                             (cx + 40, yb - 196, 38, "#d32f2f"), (cx - 60, yb - 210, 32, "#ffb74d"), (cx + 110, yb - 194, 30, "#d32f2f")]
    )
    body = f"M{cx - w / 2} {yb - 140} L{cx + w / 2} {yb - 140} L{cx + w / 2 - 34} {yb} L{cx - w / 2 + 34} {yb} Z"
    rows = "".join(line(f"M{cx - w / 2 + 8 + k * 9} {yy} L{cx + w / 2 - 8 - k * 9} {yy}", 5, "#a5653f") for k, yy in enumerate(range(int(yb - 110), int(yb - 10), 30)))
    staves = "".join(line(f"M{cx + dx} {yb - 136} L{cx + dx * 0.78:g} {yb - 4}", 5, "#a5653f") for dx in (-90, -30, 30, 90))
    return (
        line(f"M{cx - 110} {yb - 140} C{cx - 110} {yb - 330} {cx + 110} {yb - 330} {cx + 110} {yb - 140}", 26)
        + line(f"M{cx - 110} {yb - 140} C{cx - 110} {yb - 330} {cx + 110} {yb - 330} {cx + 110} {yb - 140}", 14, "#c47a4c")
        + fruits
        + outlined(body, "#c47a4c")
        + f'<path d="M{cx + 60} {yb - 140} L{cx + w / 2} {yb - 140} L{cx + w / 2 - 34} {yb} L{cx + 40} {yb} Z" fill="#a5653f"/>'
        + rows + staves
        + outlined(body, "none")
        + f'<rect x="{cx - w / 2 - 10}" y="{yb - 156}" width="{w + 20}" height="30" rx="15" fill="#c47a4c" stroke="{OL}" stroke-width="7"/>'
        + line(f"M{cx - w / 2 + 6} {yb - 146} L{cx - 20} {yb - 146}", 6, "#d99a74")
    )


def water_tank(cx: float = 770, top: float = 150, w: float = 240) -> str:
    x0, x1, yb = cx - w / 2, cx + w / 2, BASELINE - 40
    level = top + 150
    body = f"M{x0} {top + 30} L{x0} {yb} Q{cx} {yb + 30} {x1} {yb} L{x1} {top + 30} Z"
    window = f"M{cx - 30} {top + 60} L{cx + 30} {top + 60} L{cx + 30} {yb - 30} L{cx - 30} {yb - 30} Z"
    legs = "".join(outlined(f"M{lx - 12} {yb + 4} L{lx + 12} {yb + 4} L{lx + 12} {BASELINE} L{lx - 12} {BASELINE} Z", "#9e9e9e", 6) for lx in (x0 + 30, x1 - 30))
    return (
        legs
        + outlined(body, "#bdbdbd")
        + f'<path d="M{x1 - 50} {top + 40} L{x1} {top + 30} L{x1} {yb} Q{x1 - 20} {yb + 10} {x1 - 50} {yb + 14} Z" fill="#9e9e9e"/>'
        + f'<rect x="{x0 + 14}" y="{top + 50}" width="12" height="{yb - top - 70}" fill="#cbcbcb"/>'
        + "".join(line(f"M{x0} {yy} Q{cx} {yy + 16} {x1} {yy}", 6, "#9e9e9e") for yy in (top + 110, yb - 90))
        + outlined(window, "#ffffff", 6)
        + f'<path d="M{cx - 27} {level} Q{cx} {level - 10} {cx + 27} {level} L{cx + 27} {yb - 33} L{cx - 27} {yb - 33} Z" fill="#4fc3f7"/>'
        + line(f"M{cx - 16} {level + 20} L{cx - 16} {yb - 50}", 5, "#8ed8fa")
        + outlined(window, "none", 6)
        + f'<ellipse cx="{cx}" cy="{top + 30}" rx="{w / 2}" ry="30" fill="#cbcbcb" stroke="{OL}" stroke-width="7"/>'
        + f'<ellipse cx="{cx}" cy="{top + 20}" rx="40" ry="14" fill="#9e9e9e" stroke="{OL}" stroke-width="6"/>'
        + outlined(f"M{x0 - 4} {yb - 70} L{x0 - 60} {yb - 70} L{x0 - 60} {yb - 40} L{x0 - 4} {yb - 40} Z", "#9e9e9e", 6)
        + outlined(f"M{x0 - 74} {yb - 90} L{x0 - 46} {yb - 90} L{x0 - 46} {yb - 74} L{x0 - 74} {yb - 74} Z", "#d32f2f", 5)
        + outlined(f"M{x0 - 66} {yb - 42} L{x0 - 54} {yb - 42} L{x0 - 54} {yb - 22} L{x0 - 66} {yb - 22} Z", "#9e9e9e", 5)
        + water_drop(x0 - 60, yb + 6, 0.9) + water_drop(x0 - 60, yb + 50, 0.7)
    )


def fish_tank(x0: float = 590, w: float = 300, h: float = 200) -> str:
    y0 = BASELINE - h
    fish = g(x0 + w / 2 - 20, y0 + h / 2 + 20,
             outlined("M-50 0 C-30 -34 30 -34 44 0 C30 34 -30 34 -50 0 Z", "#4fc3f7", 6)
             + outlined("M40 0 L76 -28 L70 0 L76 28 Z", "#4fc3f7", 6)
             + '<path d="M-10 -24 C10 -26 30 -18 40 -4 L10 -4 Z" fill="#8ed8fa"/>'
             + '<circle cx="-26" cy="-6" r="8" fill="#000000"/><circle cx="-29" cy="-9" r="3" fill="#ffffff"/>'
             + line("M-4 -20 Q6 0 -4 20", 4, "#41a3d0"))
    weed = "".join(line(f"M{x0 + dx} {BASELINE - 12} Q{x0 + dx - 20} {BASELINE - 70} {x0 + dx} {BASELINE - 120}", 12) + line(f"M{x0 + dx} {BASELINE - 12} Q{x0 + dx - 20} {BASELINE - 70} {x0 + dx} {BASELINE - 120}", 6, "#43a047") for dx in (40, 60, w - 40))
    bubbles = "".join(f'<circle cx="{x0 + bx}" cy="{y0 + by}" r="{r}" fill="#ffffff" stroke="{OL}" stroke-width="4"/>' for bx, by, r in [(60, 60, 9), (76, 30, 6), (250, 50, 7)])
    return (
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="14" fill="#e3f6fe" stroke="{OL}" stroke-width="7"/>'
        f'<path d="M{x0 + 7} {y0 + 46} Q{x0 + w / 2} {y0 + 30} {x0 + w - 7} {y0 + 46} L{x0 + w - 7} {BASELINE - 7} L{x0 + 7} {BASELINE - 7} Z" fill="#4fc3f7"/>'
        f'<path d="M{x0 + 7} {BASELINE - 40} Q{x0 + w / 2} {BASELINE - 56} {x0 + w - 7} {BASELINE - 40} L{x0 + w - 7} {BASELINE - 7} L{x0 + 7} {BASELINE - 7} Z" fill="#ffb74d"/>'
        + weed + fish + bubbles
        + line(f"M{x0 + 24} {y0 + 70} L{x0 + 24} {y0 + 150}", 7, "#e3f6fe")
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="14" fill="none" stroke="{OL}" stroke-width="7"/>'
        + f'<rect x="{x0 - 10}" y="{y0 - 18}" width="{w + 20}" height="24" rx="10" fill="#9e9e9e" stroke="{OL}" stroke-width="6"/>'
    )


def pipe(d: str) -> str:
    return line(d, 30) + line(d, 18, "#9e9e9e") + line(d, 5, "#cbcbcb")


def control_panel(x0: float = 600, y0: float = 170, w: float = 290, h: float = 330) -> str:
    gx, gy, gr = x0 + w / 2, y0 + 110, 76
    ticks = "".join(
        line(f"M{gx + (gr - 10) * math.cos(math.radians(a)):.1f} {gy + (gr - 10) * math.sin(math.radians(a)):.1f} "
             f"L{gx + (gr - 24) * math.cos(math.radians(a)):.1f} {gy + (gr - 24) * math.sin(math.radians(a)):.1f}", 5, "#9e9e9e")
        for a in range(150, 391, 30)
    )
    arc = lambda a0, a1, c: line(  # noqa: E731
        f"M{gx + (gr - 6) * math.cos(math.radians(a0)):.1f} {gy + (gr - 6) * math.sin(math.radians(a0)):.1f} "
        f"A{gr - 6} {gr - 6} 0 0 1 {gx + (gr - 6) * math.cos(math.radians(a1)):.1f} {gy + (gr - 6) * math.sin(math.radians(a1)):.1f}", 10, c)
    sliders = ""
    for i, (pos, c) in enumerate([(0.35, "#66bb6a"), (0.7, "#4fc3f7")]):
        sy = y0 + 230 + i * 56
        sliders += line(f"M{x0 + 40} {sy} L{x0 + w - 40} {sy}", 16) + line(f"M{x0 + 40} {sy} L{x0 + w - 40} {sy}", 8, "#e0e0e0")
        sliders += line(f"M{x0 + 40} {sy} L{x0 + 40 + (w - 80) * pos:g} {sy}", 8, c)
        sliders += f'<rect x="{x0 + 40 + (w - 80) * pos - 16:g}" y="{sy - 20}" width="32" height="40" rx="8" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
    return (
        f'<rect x="{x0 + 10}" y="{y0 + 10}" width="{w}" height="{h}" rx="24" fill="#4d5aa1" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="24" fill="#5c6bc0" stroke="{OL}" stroke-width="7"/>'
        + line(f"M{x0 + 22} {y0 + 30} L{x0 + 22} {y0 + h - 30}", 7, "#7d89cd")
        + f'<circle cx="{gx}" cy="{gy}" r="{gr}" fill="#ffffff" stroke="{OL}" stroke-width="7"/>'
        + ticks + arc(150, 260, "#4fc3f7") + arc(260, 340, "#66bb6a") + arc(340, 390, "#ed6c02")
        + line(f"M{gx} {gy} L{gx + 50 * math.cos(math.radians(300)):.1f} {gy + 50 * math.sin(math.radians(300)):.1f}", 8, "#d32f2f")
        + f'<circle cx="{gx}" cy="{gy}" r="11" fill="#1b5e20"/>'
        + sliders
        + "".join(f'<circle cx="{x0 + w - 30}" cy="{y0 + 30 + i * 26}" r="8" fill="{c}" stroke="{OL}" stroke-width="4"/>' for i, c in enumerate(["#66bb6a", "#ffb74d"]))
    )


def speech_bubble(x: float, y: float) -> str:
    d = "M-130 -90 Q-130 -120 -100 -120 L100 -120 Q130 -120 130 -90 L130 40 Q130 70 100 70 L-40 70 L-90 118 L-76 70 L-100 70 Q-130 70 -130 40 Z"
    return g(x, y,
             outlined(d, "#ffffff", 8)
             + line("M-104 -96 L-40 -96", 7, "#eeeeee")
             + g(-10, 44, plant_leaf(130), 1.0, 30)
             + line("M-10 44 L-30 60", 8, "#43a047")
             + sparkle(80, -70, 16, "#ffb74d"))


def spotted_leaf(x: float, y: float, s: float = 1.0) -> str:
    return g(x, y,
             g(0, 0, plant_leaf(170), 1.0, 0)
             + line("M0 0 L0 40", 10) + line("M0 0 L0 40", 5, "#43a047")
             + f'<ellipse cx="22" cy="-92" rx="20" ry="16" fill="#ed6c02" stroke="{OL}" stroke-width="4"/>'
             + f'<circle cx="-18" cy="-130" r="9" fill="#ed6c02" stroke="{OL}" stroke-width="3"/>'
             + '<circle cx="16" cy="-50" r="6" fill="#f1904d"/>', s, 18)


def viewfinder(cx: float, cy: float, w: float = 230, h: float = 190) -> str:
    x0, y0, x1, y1, k = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 44
    corners = "".join(
        line(d, 18) + line(d, 9, "#5c6bc0")
        for d in [f"M{x0} {y0 + k} L{x0} {y0} L{x0 + k} {y0}", f"M{x1 - k} {y0} L{x1} {y0} L{x1} {y0 + k}",
                  f"M{x0} {y1 - k} L{x0} {y1} L{x0 + k} {y1}", f"M{x1 - k} {y1} L{x1} {y1} L{x1} {y1 - k}"]
    )
    return corners + line(f"M{cx - 16} {cy} L{cx + 16} {cy} M{cx} {cy - 16} L{cx} {cy + 16}", 5, "#5c6bc0")


def storage_jar(cx: float = 760, yb: float = BASELINE, s: float = 1.0) -> str:
    body = f"M{cx - 80} {yb - 200} Q{cx - 96} {yb - 180} {cx - 96} {yb - 140} L{cx - 96} {yb - 20} Q{cx - 96} {yb} {cx - 76} {yb} L{cx + 76} {yb} Q{cx + 96} {yb} {cx + 96} {yb - 20} L{cx + 96} {yb - 140} Q{cx + 96} {yb - 180} {cx + 80} {yb - 200} Z"
    buds = "".join(f'<ellipse cx="{cx + bx}" cy="{yb + by}" rx="22" ry="16" fill="{c}" stroke="{OL}" stroke-width="4"/>'
                   for bx, by, c in [(-50, -36, "#ffa726"), (-6, -34, "#d69a41"), (40, -38, "#ffa726"), (-28, -64, "#ffb74d"), (22, -70, "#ffa726"), (60, -66, "#d69a41")])
    jar = (
        outlined(body, "#e3f6fe")
        + buds
        + line(f"M{cx - 70} {yb - 160} L{cx - 70} {yb - 40}", 9, "#ffffff")
        + outlined(body, "none")
        + f'<rect x="{cx - 92}" y="{yb - 236}" width="184" height="42" rx="12" fill="#795548" stroke="{OL}" stroke-width="7"/>'
        + line(f"M{cx - 78} {yb - 224} L{cx + 40} {yb - 224}", 6, "#967a70")
        + f'<rect x="{cx - 54}" y="{yb - 150}" width="108" height="60" rx="8" fill="#fafafa" stroke="{OL}" stroke-width="5"/>'
    )
    return f'<g transform="translate({cx:g} {yb:g}) scale({s:g}) translate({-cx:g} {-yb:g})">{jar}</g>'


def drying_line(x0: float = 600, x1: float = 920, y: float = 150) -> str:
    bundles = "".join(
        g(bx, y + 30,
          line("M0 -30 L0 0", 5)
          + outlined("M-14 0 L14 0 L34 120 Q0 132 -34 120 Z", "#ffa726", 6)
          + '<path d="M8 0 L14 0 L34 120 Q22 126 14 126 Z" fill="#d69a41"/>'
          + line("M-6 30 L-14 110 M4 30 L6 116", 4, "#d69a41")
          + outlined("M-18 -4 L18 -4 L18 12 L-18 12 Z", "#795548", 5), 1.0, rot)
        for bx, rot in [(x0 + 110, -4), (x1 - 100, 5)]
    )
    posts = "".join(line(f"M{px} {y - 20} L{px} {y + 40}", 18) + line(f"M{px} {y - 20} L{px} {y + 40}", 9, "#795548") for px in (x0, x1))
    return posts + line(f"M{x0} {y} Q{(x0 + x1) / 2} {y + 26} {x1} {y}", 6, "#9e9e9e") + bundles


def cutting_glass(cx: float = 770) -> str:
    yb = BASELINE
    glass = f"M{cx - 80} {yb - 250} L{cx + 80} {yb - 250} L{cx + 64} {yb - 10} Q{cx + 62} {yb} {cx + 52} {yb} L{cx - 52} {yb} Q{cx - 62} {yb} {cx - 64} {yb - 10} Z"
    roots = "".join(line(d, 9) + line(d, 4, "#e0e0e0") for d in [
        f"M{cx} {yb - 110} Q{cx - 30} {yb - 70} {cx - 22} {yb - 30}", f"M{cx} {yb - 110} Q{cx + 30} {yb - 80} {cx + 30} {yb - 40}",
        f"M{cx} {yb - 110} Q{cx + 2} {yb - 70} {cx - 4} {yb - 24}", f"M{cx - 12} {yb - 80} Q{cx - 40} {yb - 80} {cx - 46} {yb - 60}"])
    stem = f"M{cx} {yb - 110} Q{cx - 10} {yb - 240} {cx + 6} {yb - 330}"
    return (
        line(stem, 16) + line(stem, 8, "#43a047")
        + g(cx + 4, yb - 300, plant_leaf(110), 1.0, -50) + g(cx + 6, yb - 326, plant_leaf(100), 1.0, 40)
        + g(cx - 4, yb - 230, plant_leaf(70), 1.0, 60)
        + f'<path d="{glass}" fill="#e3f6fe"/>'
        + f'<path d="M{cx - 74} {yb - 180} Q{cx} {yb - 192} {cx + 74} {yb - 180} L{cx + 64} {yb - 10} Q{cx + 62} {yb} {cx + 52} {yb} L{cx - 52} {yb} Q{cx - 62} {yb} {cx - 64} {yb - 10} Z" fill="#8ed8fa"/>'
        + roots
        + line(f"M{cx - 74} {yb - 180} Q{cx} {yb - 192} {cx + 74} {yb - 180}", 5, "#4fc3f7")
        + line(f"M{cx - 50} {yb - 220} L{cx - 40} {yb - 40}", 9, "#ffffff")
        + outlined(glass, "none")
        + line(stem.replace(f"M{cx} {yb - 110} Q{cx - 10} {yb - 240}", f"M{cx - 2} {yb - 186} Q{cx - 8} {yb - 250}"), 8, "#43a047")
    )


def crate(cx: float = 760) -> str:
    yb, w, h = BASELINE, 300, 170
    x0, y0 = cx - w / 2, yb - h
    bottle = g(cx - 70, y0 + 10, outlined("M-30 0 L-30 -110 Q-30 -130 -12 -136 L-12 -170 L12 -170 L12 -136 Q30 -130 30 -110 L30 0 Z", "#4dd0e1")
               + outlined("M-16 -170 L16 -170 L16 -190 L-16 -190 Z", "#5c6bc0", 5) + line("M-18 -110 L-18 -20", 7, "#8ee0ea"))
    sack = g(cx + 60, y0 + 14, outlined("M-62 0 C-70 -60 -52 -120 -24 -140 L24 -140 C52 -120 70 -60 62 0 Z", "#e0c9a6")
             + '<path d="M20 -136 C48 -116 62 -60 56 -4 L26 -4 C30 -60 30 -100 20 -136 Z" fill="#c9b08a"/>'
             + line("M-30 -138 Q0 -126 30 -138", 8) + line("M-30 -138 Q0 -126 30 -138", 4, "#795548")
             + g(0, -30, plant_leaf(60, "#66bb6a", "#98ee99"), 0.9, 0))
    planks = "".join(
        f'<rect x="{x0}" y="{y0 + i * h / 3:g}" width="{w}" height="{h / 3:g}" fill="{c}" stroke="{OL}" stroke-width="5"/>'
        + line(f"M{x0 + 30} {y0 + i * h / 3 + 16:g} q60 -6 120 0", 4, "#66473c")
        for i, c in enumerate(["#a1887f", "#8d6e63", "#a1887f"])
    )
    return (
        bottle + sack + planks
        + "".join(f'<rect x="{px}" y="{y0}" width="28" height="{h}" fill="#6d4c41" stroke="{OL}" stroke-width="5"/>' for px in (x0, x0 + w - 28))
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{OL}" stroke-width="8"/>'
        + line(f"M{x0 + 120} {y0 + 50} L{x0 + 110} {y0 + 88}", 5)
        + outlined(f"M{x0 + 80} {y0 + 88} L{x0 + 140} {y0 + 88} L{x0 + 150} {y0 + 112} L{x0 + 140} {y0 + 136} L{x0 + 80} {y0 + 136} Z", "#fafafa", 5)
        + f'<circle cx="{x0 + 136}" cy="{y0 + 112}" r="6" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
    )


def lightbulb(x: float, y: float, s: float = 1.0) -> str:
    rays = "".join(line(f"M{48 * math.cos(math.radians(a)):.1f} {-14 + 48 * math.sin(math.radians(a)):.1f} L{66 * math.cos(math.radians(a)):.1f} {-14 + 66 * math.sin(math.radians(a)):.1f}", 7, "#ffb74d") for a in range(200, 341, 35))
    return g(x, y,
             rays
             + outlined("M-14 30 C-14 12 -34 4 -34 -18 A34 34 0 0 1 34 -18 C34 4 14 12 14 30 Z", "#ffb74d", 6)
             + line("M-18 -26 A20 20 0 0 1 -2 -40", 6, "#ffc774")
             + outlined("M-16 30 L16 30 L16 48 L-16 48 Z", "#9e9e9e", 5)
             + line("M-16 38 L16 38", 4, OL), s)


# ---------------------------------------------------------------- scenes


def scene_dashboard() -> str:
    place = Placement(290)
    return ground(740, 150) + whiteboard() + kami("proud", HIP_L, Arm((770, 720), (840, 660), (890, 610)), pose("aufrecht"), place)


def scene_care() -> str:
    place = Placement(360)
    right = Arm((760, 720), (820, 690), (860, 640))
    hx, hy = place.to_scene(right.hand)
    bx, by = place.to_scene((250, 470))
    return kami("happy", REST_L, right, pose("entspannt"), place) + watering_can(hx, hy) + bell(bx - 20, by)


def scene_calendar() -> str:
    place = Placement(330, tilt=7)
    right = Arm((760, 720), (820, 680), (880, 640))
    return calendar(600, 150) + kami("curious", REST_L, right, CURIOUS, place)


def scene_plants() -> str:
    place = Placement(512)
    return (
        ground(170, 68) + ground(860, 68) + mini_pot(170, BASELINE, 1.05, "bushy") + mini_pot(860, BASELINE, 1.05, "flower")
        + kami("joyful", OPEN_L, OPEN_R, pose("gespreizt"), place)
    )


def scene_tasks() -> str:
    place = Placement(390)
    right = Arm((760, 730), (830, 720), (870, 690))
    hx, hy = place.to_scene(right.hand)
    return checklist(hx, hy) + kami("determined", HIP_L, right, pose("aufrecht"), place, extra=helmet())


def scene_masterdata() -> str:
    place = Placement(300)
    right = Arm((760, 750), (820, 790), (868, 820))
    return ground(680, 224) + book(680, BASELINE - 10, 1.05, "flower") + kami("proud", REST_L, right, pose("entspannt"), place, extra=glasses())


def scene_locations() -> str:
    place = Placement(470)
    return greenhouse(470) + sun(880, 140) + kami("joyful", OPEN_L, OPEN_R, pose("aufrecht"), place)


def scene_fertilizer() -> str:
    place = Placement(330)
    right = Arm((760, 730), (830, 690), (860, 640))
    hx, hy = place.to_scene(right.hand)
    return ground(800, 84) + fertilizer_bottle(800) + kami("amazed", REST_L, right, pose("gespreizt"), place, extra=apron()) + test_tube(hx, hy)


def scene_ipm() -> str:
    place = Placement(330)
    left = Arm((300, 770), (270, 790), (262, 800))
    right = Arm((760, 760), (826, 744), (862, 700))
    hx, hy = place.to_scene(right.hand)
    sx, sy = place.to_scene(left.hand)
    return (
        kami("determined", left, right, pose("aufrecht"), place)
        + shield(sx - 10, sy - 10, 0.9) + magnifier(hx, hy) + beetle(880, 630, 0.9)
    )


def scene_harvest() -> str:
    place = Placement(330)
    sparks = "".join(sparkle(x, y, r) for x, y, r in [(130, 180, 22), (540, 120, 18), (630, 330, 16), (900, 330, 20), (110, 470, 14)])
    return ground(760, 120) + basket(760) + kami("joyful", WAVE_UP_L, WAVE_UP_R, pose("gespreizt"), place) + sparks


def scene_planting_runs() -> str:
    place = Placement(250)
    return (
        "".join(ground(x, 55) + mini_pot(x, BASELINE, 0.78, "seedling") for x in (560, 720, 880))
        + kami("proud", REST_L, WAVE_UP_R, pose("aufrecht"), place)
    )


def scene_tanks() -> str:
    place = Placement(300, tilt=-4)
    return ground(780, 134) + water_tank(780) + kami("amazed", REST_L, WAVE_UP_R, pose("aufrecht"), place) + sparkle(560, 160, 18, "#4fc3f7")


def scene_aquaponik() -> str:
    place = Placement(300)
    tank = fish_tank(600)
    px, py = place.to_scene((700, 560))
    return (
        pipe(f"M780 {BASELINE - 210} C780 {BASELINE - 330} {px + 120} {py - 160} {px + 10} {py - 40}")
        + ground(750, 160) + tank + kami("energetic", FLEX_L, FLEX_R, pose("steif"), place)
        + water_drop(px - 4, py - 10, 1.0)
    )


def scene_environment() -> str:
    place = Placement(300)
    return control_panel() + kami("focused", REST_L, Arm((770, 740), (830, 690), (880, 640)), leaves.Pose("vorgeneigt", "", "", 12, 26), place)


def scene_ki_assistent() -> str:
    place = Placement(300)
    return kami("happy", REST_L, Arm((760, 730), (820, 700), (850, 640)), pose("aufrecht"), place) + speech_bubble(720, 250)


def scene_ki_diagnose() -> str:
    place = Placement(300)
    right = Arm((760, 760), (826, 744), (862, 700))
    hx, hy = place.to_scene(right.hand)
    return spotted_leaf(hx + 160, BASELINE - 20) + kami("curious", REST_L, right, CURIOUS, place) + magnifier(hx, hy) + question_mark(860, 150, 0.6, "#5c6bc0", 10)


def scene_ki_recognition() -> str:
    place = Placement(280)
    left = Arm((296, 770), (300, 700), (366, 704))
    right = Arm((760, 720), (830, 680), (880, 640))
    return mini_pot(780, BASELINE - 40, 0.9, "succulent") + viewfinder(780, BASELINE - 160, 260, 300) + kami("curious", left, right, CURIOUS, place)


def scene_post_harvest() -> str:
    place = Placement(300)
    right = Arm((760, 720), (830, 640), (880, 600))
    return drying_line() + ground(780, 104) + storage_jar(780) + kami("peaceful", REST_L, right, pose("entspannt"), place)


def scene_propagation() -> str:
    place = Placement(300)
    return ground(780, 76) + cutting_glass(780) + kami("energetic", FLEX_L, FLEX_R, pose("steif"), place)


def scene_ueberwinterung() -> str:
    place = Placement(330)
    right = Arm((730, 760), (750, 800), (724, 832))
    return kami("peaceful", REST_L, right, pose("entspannt"), place, extra=fleece()) + snowflake(720, 220, 46) + snowflake(860, 400, 30) + snowflake(130, 300, 24)


def scene_inventree() -> str:
    place = Placement(290)
    right = Arm((760, 750), (820, 760), (866, 760))
    return ground(770, 164) + crate(770) + kami("happy", REST_L, right, pose("aufrecht"), place)


def scene_glossar() -> str:
    place = Placement(300)
    right = Arm((760, 750), (820, 790), (868, 820))
    lx, ly = place.to_scene((240, 160))
    return ground(690, 224) + book(690, BASELINE - 10, 1.05, "leaf") + kami("happy", REST_L, right, pose("aufrecht"), place) + lightbulb(lx, ly, 1.0)


def scene_substrates() -> str:
    place = Placement(300)
    right = Arm((760, 720), (820, 680), (870, 650))
    hx, hy = place.to_scene(right.hand)
    return ground(780, 132) + substrate_bag(780) + kami("happy", REST_L, right, pose("aufrecht"), place) + trowel(hx, hy)


def scene_garden_planner() -> str:
    place = Placement(290)
    right = Arm((770, 700), (850, 620), (900, 560))
    return bed_plan() + kami("happy", HIP_L, right, CURIOUS, place) + sparkle(940, 470, 16)


def scene_import() -> str:
    place = Placement(270)
    right = Arm((760, 720), (820, 640), (850, 570))
    hx, hy = place.to_scene(right.hand)
    return (
        ground(800, 140) + database(800)
        + import_arrow(hx + 170, hy - 120, 800, BASELINE - 300)
        + kami("energetic", REST_L, right, pose("aufrecht"), place) + data_sheet(hx, hy)
    )


def scene_watering() -> str:
    place = Placement(300)
    right = Arm((760, 700), (830, 620), (860, 540))
    hx, hy = place.to_scene(right.hand)
    return (
        watering_log(660, 90)
        + ground(hx + 236, 56) + mini_pot(hx + 236, BASELINE, 0.8, "bushy")
        + kami("happy", REST_L, right, pose("entspannt"), place) + watering_can(hx, hy)
    )


def scene_diary() -> str:
    place = Placement(280)
    right = Arm((760, 740), (820, 730), (870, 700))
    hx, hy = place.to_scene(right.hand)
    return (
        ground(700, 224) + book(700, BASELINE - 10, 1.05, "diary")
        + kami("peaceful", REST_L, right, pose("entspannt"), place) + pencil(hx, hy)
    )


SCENES = {
    "aquaponik": scene_aquaponik,
    "calendar": scene_calendar,
    "care": scene_care,
    "dashboard": scene_dashboard,
    "diary": scene_diary,
    "environment": scene_environment,
    "fertilizer": scene_fertilizer,
    "garden-planner": scene_garden_planner,
    "glossar": scene_glossar,
    "harvest": scene_harvest,
    "import": scene_import,
    "inventree": scene_inventree,
    "ipm": scene_ipm,
    "ki-assistent": scene_ki_assistent,
    "ki-diagnose": scene_ki_diagnose,
    "ki-recognition": scene_ki_recognition,
    "locations": scene_locations,
    "masterdata": scene_masterdata,
    "planting-runs": scene_planting_runs,
    "plants": scene_plants,
    "post-harvest": scene_post_harvest,
    "propagation": scene_propagation,
    "substrates": scene_substrates,
    "tanks": scene_tanks,
    "tasks": scene_tasks,
    "ueberwinterung": scene_ueberwinterung,
    "watering": scene_watering,
}


def render(name: str) -> str:
    return document(f"Kami – Feature {name}", SCENES[name](), "features.py")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--only", help="comma-separated feature names")
    args = ap.parse_args()
    only = args.only.split(",") if args.only else None
    write_all(SCENES, args.out_dir, "feature-kami-{}.svg", "Kami – Feature {}", "features.py", only)


if __name__ == "__main__":
    main()
