"""Compose the HTTP error illustrations (prompts/illustration-kami-http-errors.md) as vectors.

Each scene puts KAMI (compose.py, 3D look) next to a hand-drawn prop.

    uv run python scripts/kami/errors.py [--out-dir DIR] [--only 404,500]
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import leaves
from compose import (
    Arm,
    BASELINE,
    OL,
    Placement,
    REST_L,
    REST_R,
    ROOT,
    SAGGING,
    bolt,
    document,
    ground,
    helmet,
    kami,
    line,
    magnifier,
    pose,
    question_mark,
    warning,
    wrench,
    write_all,
    zz,
)

OUT_DIR = ROOT / "exports/illustrations/errors"


# ---------------------------------------------------------------- props (scene coordinates)


def paper(x: float, y: float, s: float = 1.0) -> str:
    """Crumpled sheet with a question mark."""
    outer = "M-96 -118 L-30 -104 L8 -126 L70 -112 L104 -86 L92 -30 L110 22 L96 96 L40 118 L-20 104 L-78 122 L-108 70 L-94 10 L-112 -48 Z"
    return (
        f'<g transform="translate({x:g} {y:g}) rotate(8) scale({s:g})">'
        f'<path d="{outer}" fill="#ffffff"/>'
        '<path d="M-30 -104 L-12 -20 L-94 10 L-108 70 L-78 122 L-20 104 L-12 -20 Z" fill="#eeeeee"/>'
        '<path d="M8 -126 L70 -112 L104 -86 L52 -60 Z" fill="#eeeeee"/>'
        '<path d="M92 -30 L110 22 L96 96 L60 40 Z" fill="#e0e0e0"/>'
        + line("M-30 -104 L-12 -20 L52 -60 L104 -86", 4, "#bdbdbd")
        + line("M-12 -20 L-20 104 M-12 -20 L60 40 L96 96 M60 40 L92 -30", 4, "#bdbdbd")
        + f'<path d="{outer}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
        + question_mark(4, 6, 0.95, "#5c6bc0", -6)
        + "</g>"
    )


def door(x0: float = 610, x1: float = 900, y0: float = 120) -> str:
    y1, w = BASELINE, x1 - x0
    planks = "".join(
        f'<rect x="{x0 + 26 + i * (w - 52) / 4:g}" y="{y0 + 26}" width="{(w - 52) / 4:g}" '
        f'height="{y1 - y0 - 26}" fill="{c}"/>'
        for i, c in enumerate(["#795548", "#866457", "#795548", "#866457"])
    )
    seams = "".join(
        line(f"M{x0 + 26 + i * (w - 52) / 4:g} {y0 + 30} L{x0 + 26 + i * (w - 52) / 4:g} {y1 - 4}", 4, "#66473c")
        for i in (1, 2, 3)
    )
    grain = "".join(
        line(f"M{gx} {gy} q6 40 0 80", 3, "#66473c") for gx, gy in [(672, 210), (742, 470), (812, 260), (850, 520), (700, 560)]
    )
    braces = "".join(
        f'<rect x="{x0 + 26}" y="{by}" width="{w - 52}" height="34" fill="#6d4c41"/>'
        f'<rect x="{x0 + 26}" y="{by}" width="{w - 52}" height="8" fill="#795548"/>'
        + "".join(f'<circle cx="{nx}" cy="{by + 19}" r="5" fill="#9e9e9e"/>' for nx in (x0 + 46, x1 - 46))
        for by in (y0 + 110, y1 - 150)
    )
    cy = (y0 + y1) / 2 - 20
    cx = (x0 + x1) / 2
    lock = (
        line(f"M{cx - 34} {cy} L{cx - 34} {cy - 40} A34 34 0 0 1 {cx + 34} {cy - 40} L{cx + 34} {cy}", 28)
        + line(f"M{cx - 34} {cy} L{cx - 34} {cy - 40} A34 34 0 0 1 {cx + 34} {cy - 40} L{cx + 34} {cy}", 16, "#9e9e9e")
        + line(f"M{cx - 34} {cy - 44} A34 34 0 0 1 {cx - 10} {cy - 72}", 5, "#bdbdbd")
        + f'<rect x="{cx - 64}" y="{cy - 8}" width="128" height="104" rx="18" fill="#bdbdbd"/>'
        f'<rect x="{cx + 26}" y="{cy - 8}" width="38" height="104" rx="18" fill="#9e9e9e"/>'
        f'<rect x="{cx - 52}" y="{cy + 2}" width="12" height="80" rx="6" fill="#cbcbcb"/>'
        f'<rect x="{cx - 64}" y="{cy - 8}" width="128" height="104" rx="18" fill="none" stroke="{OL}" stroke-width="7"/>'
        f'<circle cx="{cx}" cy="{cy + 34}" r="13" fill="{OL}"/>'
        f'<path d="M{cx - 6} {cy + 40} L{cx - 9} {cy + 70} L{cx + 9} {cy + 70} L{cx + 6} {cy + 40} Z" fill="{OL}"/>'
    )
    return (
        f'<path d="M{x0} {y1} L{x0} {y0} L{x1} {y0} L{x1} {y1} Z" fill="#6d4c41"/>'
        f'<rect x="{x0}" y="{y0}" width="14" height="{y1 - y0}" fill="#866457"/>'
        + planks + grain + seams + braces
        + f'<rect x="{x0 + 26}" y="{y0 + 26}" width="{w - 52}" height="{y1 - y0 - 26}" fill="none" stroke="{OL}" stroke-width="5"/>'
        f'<path d="M{x0} {y1} L{x0} {y0} L{x1} {y0} L{x1} {y1} Z" fill="none" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
        f'<circle cx="{x0 + 56}" cy="{cy + 60}" r="16" fill="#9e9e9e" stroke="{OL}" stroke-width="6"/>'
        f'<circle cx="{x0 + 51}" cy="{cy + 55}" r="5" fill="#cbcbcb"/>'
        + lock
    )


def forbidden_sign(cx: float = 790, cy: float = 290, r: float = 118) -> str:
    post = (
        f'<rect x="{cx - 14}" y="{cy}" width="28" height="{BASELINE - cy}" fill="#9e9e9e" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{cx - 7}" y="{cy + r + 6}" width="7" height="{BASELINE - cy - r - 14}" fill="#bdbdbd"/>'
        f'<rect x="{cx - 54}" y="{BASELINE - 26}" width="108" height="26" rx="8" fill="#9e9e9e" stroke="{OL}" stroke-width="7"/>'
    )
    a = math.radians(45)
    bx, by = (r - 26) * math.cos(a), (r - 26) * math.sin(a)
    return (
        post
        + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#d32f2f" stroke="{OL}" stroke-width="8"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r - 30}" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
        + line(f"M{cx - bx:g} {cy - by:g} L{cx + bx:g} {cy + by:g}", 40)
        + line(f"M{cx - bx:g} {cy - by:g} L{cx + bx:g} {cy + by:g}", 30, "#d32f2f")
        + line(f"M{cx - r + 12} {cy - 20} A{r - 12} {r - 12} 0 0 1 {cx - 30} {cy - r + 12}", 7, "#dd5d5d")
        + line(f"M{cx - 50} {cy + 46} A{r - 30} {r - 30} 0 0 0 {cx + 30} {cy + r - 34}", 5, "#eeeeee")
    )


def hourglass(cx: float = 790, top: float = 240) -> str:
    bot, hw = BASELINE, 112
    glass = (
        f"M{cx - 84} {top + 34} C{cx - 84} {top + 150} {cx - 14} {top + 180} {cx - 12} {(top + bot) / 2} "
        f"C{cx - 14} {(top + bot) / 2 + 52} {cx - 84} {bot - 150} {cx - 84} {bot - 34} "
        f"L{cx + 84} {bot - 34} C{cx + 84} {bot - 150} {cx + 14} {(top + bot) / 2 + 52} {cx + 12} {(top + bot) / 2} "
        f"C{cx + 14} {top + 180} {cx + 84} {top + 150} {cx + 84} {top + 34} Z"
    )
    mid = (top + bot) / 2
    sand_bottom = f"M{cx - 80} {bot - 34} C{cx - 70} {bot - 110} {cx - 20} {bot - 130} {cx} {bot - 132} C{cx + 20} {bot - 130} {cx + 70} {bot - 110} {cx + 80} {bot - 34} Z"
    sand_top = f"M{cx - 26} {mid - 46} L{cx + 26} {mid - 46} C{cx + 14} {mid - 20} {cx + 6} {mid - 10} {cx} {mid} C{cx - 6} {mid - 10} {cx - 14} {mid - 20} {cx - 26} {mid - 46} Z"
    caps = "".join(
        f'<rect x="{cx - hw}" y="{cy}" width="{2 * hw}" height="36" rx="12" fill="#795548" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{cx - hw + 12}" y="{cy + 6}" width="{2 * hw - 24}" height="7" rx="3" fill="#967a70"/>'
        for cy in (top, bot - 36)
    )
    posts = "".join(
        f'<rect x="{px - 9}" y="{top + 30}" width="18" height="{bot - top - 60}" fill="#6d4c41" stroke="{OL}" stroke-width="6"/>'
        for px in (cx - hw + 16, cx + hw - 16)
    )
    return (
        posts
        + f'<path d="{glass}" fill="#ffffff"/>'
        + f'<path d="{sand_bottom}" fill="#ffb74d"/>'
        + f'<path d="M{cx + 10} {bot - 128} C{cx + 50} {bot - 110} {cx + 72} {bot - 80} {cx + 78} {bot - 34} L{cx + 40} {bot - 34} Z" fill="#d69a41"/>'
        + f'<path d="{sand_top}" fill="#ffb74d"/>'
        + line(f"M{cx} {mid} L{cx} {bot - 134}", 4, "#ffb74d")
        + line(f"M{cx - 62} {top + 70} C{cx - 60} {top + 110} {cx - 46} {top + 136} {cx - 30} {top + 150}", 7, "#4fc3f7")
        + line(f"M{cx + 60} {bot - 160} C{cx + 50} {bot - 180} {cx + 40} {bot - 192} {cx + 30} {bot - 200}", 5, "#4fc3f7")
        + f'<path d="{glass}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
        + caps
    )


def envelope(x: float, y: float, w: float, rot: float, streaks: bool = True) -> str:
    h = w * 0.66
    hw, hh = w / 2, h / 2
    sl = "".join(
        line(f"M{hw + 18} {dy:g} L{hw + 18 + ln} {dy:g}", 7, "#bdbdbd")
        for dy, ln in [(-hh * 0.5, w * 0.5), (0, w * 0.8), (hh * 0.5, w * 0.4)]
    ) if streaks else ""
    return (
        f'<g transform="translate({x:g} {y:g}) rotate({rot:g})">{sl}'
        f'<rect x="{-hw:g}" y="{-hh:g}" width="{w:g}" height="{h:g}" rx="6" fill="#ffffff"/>'
        f'<path d="M{-hw:g} {hh:g} L-4 2 L4 2 L{hw:g} {hh:g} Z" fill="#eeeeee"/>'
        f'<path d="M{-hw:g} {-hh:g} L0 {hh * 0.25:g} L{hw:g} {-hh:g} Z" fill="#e0e0e0"/>'
        + line(f"M{-hw + 4:g} {-hh + 4:g} L0 {hh * 0.25:g} L{hw - 4:g} {-hh + 4:g}", 5)
        + f'<rect x="{-hw:g}" y="{-hh:g}" width="{w:g}" height="{h:g}" rx="6" fill="none" stroke="{OL}" stroke-width="6"/>'
        "</g>"
    )


def impact(x: float, y: float, s: float = 1.0) -> str:
    pts = " ".join(
        f"{(28 if i % 2 == 0 else 12) * math.cos(math.radians(i * 30)):.1f},{(28 if i % 2 == 0 else 12) * math.sin(math.radians(i * 30)):.1f}"
        for i in range(12)
    )
    return (
        f'<g transform="translate({x:g} {y:g}) scale({s:g})">'
        f'<polygon points="{pts}" fill="#ffa726" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>'
    )


def server(x0: float = 640, y0: float = 290) -> str:
    x1, y1, d = x0 + 200, BASELINE, 46
    front = f"M{x0} {y0} L{x1 - 40} {y0} L{x1 - 18} {y0 + 30} L{x1 - 34} {y0 + 56} L{x1} {y0 + 70} L{x1} {y1} L{x0} {y1} Z"
    side = f"M{x1} {y0 + 70} L{x1 + d} {y0 + 50} L{x1 + d} {y1 - 24} L{x1} {y1} Z"
    top = f"M{x0} {y0} L{x0 + d} {y0 - 22} L{x1 - 22} {y0 - 22} L{x1 - 40} {y0} Z"
    bays = "".join(
        f'<rect x="{x0 + 24}" y="{by}" width="152" height="40" rx="6" fill="#9e9e9e" stroke="{OL}" stroke-width="5"/>'
        + line(f"M{x0 + 40} {by + 20} L{x0 + 120} {by + 20}", 6, "#858585")
        + f'<circle cx="{x0 + 150}" cy="{by + 20}" r="7" fill="{c}"/>'
        for by, c in [(y0 + 90, "#d32f2f"), (y0 + 146, "#ffb74d")]
    )
    vents = "".join(line(f"M{x0 + 34} {vy} L{x0 + 166} {vy}", 6, "#9e9e9e") for vy in range(y1 - 120, y1 - 30, 22))
    smoke = "".join(
        f'<g transform="translate({sx} {sy}) scale({ss})">'
        '<path d="M-40 10 A22 22 0 0 1 -26 -22 A28 28 0 0 1 22 -24 A22 22 0 0 1 40 10 Z" fill="#bdbdbd" '
        f'stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
        '<path d="M-24 -10 A16 16 0 0 1 0 -24" fill="none" stroke="#cbcbcb" stroke-width="6" stroke-linecap="round"/></g>'
        for sx, sy, ss in [(x1 - 26, y0 - 40, 0.8), (x1 + 6, y0 - 104, 1.0), (x1 - 34, y0 - 170, 1.2)]
    )
    return (
        smoke
        + f'<path d="{side}" fill="#9e9e9e" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
        f'<path d="{top}" fill="#cbcbcb" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
        f'<path d="{front}" fill="#bdbdbd"/>'
        f'<rect x="{x0 + 8}" y="{y0 + 70}" width="10" height="{y1 - y0 - 90}" fill="#cbcbcb"/>'
        + bays + vents
        + line(f"M{x1 - 40} {y0} L{x1 - 18} {y0 + 30} L{x1 - 34} {y0 + 56}", 5, "#858585")
        + line(f"M{x1 - 28} {y0 + 44} L{x1 - 52} {y0 + 70} L{x1 - 44} {y0 + 92}", 4, OL)
        + f'<path d="{front}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
        + bolt(x0 + 100, y0 + 250, 0.9, 8)
    )


def plug(x: float, y: float, facing: int) -> str:
    """Two-prong plug, `facing` +1 = pins to the right."""
    f = facing
    return (
        f'<g transform="translate({x:g} {y:g}) scale({f} 1)">'
        + "".join(
            f'<rect x="34" y="{py}" width="46" height="14" rx="4" fill="#bdbdbd" stroke="{OL}" stroke-width="5"/>'
            for py in (-30, 16)
        )
        + f'<path d="M-50 -46 L22 -46 Q40 -46 40 -28 L40 28 Q40 46 22 46 L-50 46 Z" fill="#9e9e9e" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
        f'<rect x="-40" y="-36" width="60" height="10" rx="5" fill="#cbcbcb"/>'
        + line("M-26 -10 L-26 10 M-8 -10 L-8 10", 5, "#858585")
        + "</g>"
    )


def socket_connector(x: float, y: float, facing: int) -> str:
    """Round three-pin connector that does not fit the plug."""
    f = facing
    return (
        f'<g transform="translate({x:g} {y:g}) scale({f} 1)">'
        f'<rect x="-60" y="-34" width="60" height="68" rx="10" fill="#5c6bc0" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="-52" y="-26" width="40" height="9" rx="4" fill="#7d89cd"/>'
        f'<circle cx="26" cy="0" r="50" fill="#5c6bc0" stroke="{OL}" stroke-width="7"/>'
        f'<circle cx="26" cy="0" r="34" fill="#4d5aa1" stroke="{OL}" stroke-width="5"/>'
        + "".join(f'<circle cx="{26 + 16 * math.cos(math.radians(a)):.1f}" cy="{16 * math.sin(math.radians(a)):.1f}" r="7" fill="#1b5e20"/>' for a in (-90, 30, 150))
        + line("M-6 -36 A50 50 0 0 1 22 -48", 6, "#7d89cd")
        + "</g>"
    )


def cable(d: str) -> str:
    return line(d, 24) + line(d, 13, "#858585") + line(d, 4, "#9e9e9e")


def maintenance_sign(cx: float = 790, top: float = 230) -> str:
    x0, x1, y1 = cx - 130, cx + 130, top + 240
    legs = (
        line(f"M{x0 + 40} {top + 40} L{x0 + 4} {BASELINE}", 30) + line(f"M{x0 + 40} {top + 40} L{x0 + 4} {BASELINE}", 18, "#795548")
        + line(f"M{x1 - 40} {top + 40} L{x1 - 4} {BASELINE}", 30) + line(f"M{x1 - 40} {top + 40} L{x1 - 4} {BASELINE}", 18, "#795548")
        + line(f"M{x0 + 22} {y1 + 120} L{x1 - 22} {y1 + 120}", 22) + line(f"M{x0 + 22} {y1 + 120} L{x1 - 22} {y1 + 120}", 12, "#6d4c41")
    )
    stripes = "".join(
        f'<path d="M{sx} {y1 - 50} L{sx + 34} {y1 - 50} L{sx + 4} {y1} L{sx - 30} {y1} Z" fill="#ffffff"/>'
        for sx in range(int(x0) + 10, int(x1) + 30, 68)
    )
    return (
        legs
        + '<clipPath id="board"><rect x="{0}" y="{1}" width="{2}" height="{3}" rx="18"/></clipPath>'.format(x0, top, x1 - x0, y1 - top)
        + f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{y1 - top}" rx="18" fill="#ed6c02"/>'
        f'<g clip-path="url(#board)"><rect x="{x0}" y="{y1 - 50}" width="{x1 - x0}" height="50" fill="#ed6c02"/>{stripes}'
        f'<rect x="{x1 - 40}" y="{top}" width="40" height="{y1 - top - 50}" fill="#c75b02"/></g>'
        + line(f"M{x0} {y1 - 50} L{x1} {y1 - 50}", 6)
        + f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{y1 - top}" rx="18" fill="none" stroke="{OL}" stroke-width="8"/>'
        + line(f"M{x0 + 22} {top + 26} L{x1 - 60} {top + 26}", 7, "#f1904d")
        + wrench(cx - 10, top + 96, 0.75, 45, "#ffffff")
        + wrench(cx - 10, top + 96, 0.75, -45, "#ffffff")
    )


# ---------------------------------------------------------------- scenes


def scene_400() -> str:
    place = Placement(340, tilt=-5)
    right = Arm((760, 736), (826, 690), (850, 612))
    hx, hy = place.to_scene(right.hand)
    return (paper(hx + 150, hy - 50, 1.3)) + kami(
        "skeptical", Arm((296, 770), (300, 700), (366, 704)), right, pose("asymmetrisch"), place
    ) + question_mark(150, 150, 0.6, "#5c6bc0", -14)


def scene_401() -> str:
    place = Placement(300)
    return ground(755, 170) + door() + kami(
        "worried", Arm((270, 720), (258, 620), (300, 580)), REST_R, SAGGING, place
    )


def scene_403() -> str:
    place = Placement(290)
    return ground(790, 84) + forbidden_sign() + kami(
        "sad", REST_L, Arm((760, 732), (830, 700), (884, 692)), pose("haengend"), place
    )


def scene_404() -> str:
    place = Placement(290, tilt=5)
    right = Arm((760, 760), (826, 744), (862, 700))
    hx, hy = place.to_scene(right.hand)
    marks = question_mark(110, 640, 0.55, "#bdbdbd", -18) + question_mark(560, 664, 0.45, "#bdbdbd", 14) + question_mark(880, 640, 0.6, "#bdbdbd", 10)
    return marks + kami(
        "curious", Arm((300, 770), (290, 720), (330, 690)), right, leaves.Pose("neugierig", "", "", 6, -22), place
    ) + magnifier(hx, hy)


def scene_408() -> str:
    place = Placement(300, tilt=-8, baseline=BASELINE - 8)
    top_x, top_y = place.to_scene((560, 120))
    return ground(790, 140) + hourglass() + kami("sleeping", REST_L, REST_R, SAGGING, place) + zz(
        top_x + 60, top_y + 20, 0.9
    ) + zz(top_x + 110, top_y - 40, 1.2) + zz(top_x + 175, top_y - 110, 1.55)


def scene_429() -> str:
    place = Placement(290, tilt=-4)
    left = Arm((312, 770), (326, 812), (378, 804))
    right = Arm((718, 770), (704, 812), (654, 804))
    back = "".join(
        envelope(x, y, w, r)
        for x, y, w, r in [(610, 170, 110, -12), (760, 280, 130, 8), (640, 430, 120, -6), (790, 540, 100, 14), (580, 610, 90, -18), (820, 120, 90, 10)]
    )
    lx, ly = place.to_scene((300, 140))
    rx, ry = place.to_scene((700, 560))
    front = envelope(lx + 20, ly + 50, 90, -26, False) + impact(lx - 18, ly + 20, 0.9) + envelope(rx + 36, ry, 86, 18, False) + impact(rx + 2, ry - 34, 0.8)
    return back + kami("panicked", left, right, pose("steif"), place) + front


def scene_500() -> str:
    place = Placement(290)
    return ground(762, 140) + server() + kami(
        "sad", REST_L, Arm((760, 744), (820, 720), (860, 712)), pose("haengend"), place
    ) + (warning(600, 220, 0.9, -12) + warning(930, 380, 0.8, 10) + warning(560, 470, 0.7, 6))


def scene_502() -> str:
    place = Placement(250)
    right = Arm((760, 740), (840, 700), (880, 660))
    hx, hy = place.to_scene(right.hand)
    pa = (hx + 70, hy - 30)
    pb = (pa[0] + 290, pa[1] - 10)
    return (
        cable(f"M{pa[0] - 50:g} {pa[1]:g} C{pa[0] - 120:g} {pa[1] + 40:g} {pa[0] - 40:g} {BASELINE - 20:g} {pa[0] + 60:g} {BASELINE - 12:g}")
        + plug(*pa, 1)
        + cable(f"M{pb[0] + 60:g} {pb[1]:g} C{pb[0] + 120:g} {pb[1] + 20:g} {pb[0] + 60:g} {BASELINE - 40:g} {pb[0] - 30:g} {BASELINE - 12:g}")
        + socket_connector(pb[0] - 4, pb[1], -1)
        + bolt((pa[0] + pb[0]) / 2 - 8, pa[1] - 6, 0.85, 10)
    ) + (
        line(f"M{pa[0] + 96:g} {pa[1] - 60:g} l14 -16 M{pb[0] - 96:g} {pb[1] - 56:g} l-14 -16 M{(pa[0] + pb[0]) / 2 - 10:g} {pa[1] + 64:g} l0 22", 6, "#ffb74d")
        + kami("worried", REST_L, right, pose("asymmetrisch"), place)
    )


def scene_503() -> str:
    place = Placement(300)
    right = Arm((760, 728), (832, 690), (856, 640))
    hx, hy = place.to_scene(right.hand)
    return ground(790, 140) + maintenance_sign() + kami(
        "focused", REST_L, right, pose("aufrecht"), place, extra=helmet()
    ) + (wrench(hx + 6, hy - 52, 0.8, 24))


SCENES = {
    "400": scene_400,
    "401": scene_401,
    "403": scene_403,
    "404": scene_404,
    "408": scene_408,
    "429": scene_429,
    "500": scene_500,
    "502": scene_502,
    "503": scene_503,
}


def render(code: str) -> str:
    return document(f"Kami – HTTP {code}", SCENES[code](), "errors.py")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--only", help="comma-separated status codes")
    args = ap.parse_args()
    only = args.only.split(",") if args.only else None
    write_all(SCENES, args.out_dir, "error-{}.svg", "Kami – HTTP {}", "errors.py", only)


if __name__ == "__main__":
    main()
