"""Compose the growth-phase timeline illustrations as vectors (1024x1024).

Scenes follow prompts/timeline-kami-phasen.md, timeline-kami-phasen-erweitert.md and the single
phase docs (flushing, leaf-phase, short-day-induction, post-harvest). In a phase KAMI's own plant
changes: the phase foliage replaces the stem and the two leaves of the base drawing. Face, pot,
soil and arms stay those of the base.

    uv run python scripts/kami/phases.py [--out-dir DIR] [--only germination,flowering]
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from compose import (
    ground,
    OL,
    REST_L,
    REST_R,
    ROOT,
    Arm,
    Placement,
    document,
    g,
    kami,
    lighten,
    line,
    outlined,
    pose,
    shade,
    sparkle,
    sun,
    write_all,
    zz,
)
from features import WAVE_UP_L, WAVE_UP_R, storage_jar

OUT_DIR = ROOT / "exports/illustrations/phases"
SIZE = 1024
SOIL = (515, 562)  # where the plant leaves the soil, local KAMI coordinates
CENTER = Placement(512, scale=0.92, baseline=922)
SIDE = Placement(330, scale=0.72, baseline=920)

FLEX_L = Arm((250, 740), (170, 640), (226, 548))
FLEX_R = Arm((780, 740), (860, 640), (804, 548))
OPEN_L = Arm((290, 720), (230, 690), (196, 640))
OPEN_R = Arm((740, 720), (800, 690), (834, 640))
LOOSE_L = Arm((306, 776), (288, 820), (270, 868))
LOOSE_R = Arm((724, 776), (742, 820), (760, 868))


# ---------------------------------------------------------------- plant parts (local coordinates)


def stem(d: str, color: str = "#43a047", w: float = 15) -> str:
    return line(d, w + 11) + line(d, w, color) + line(d, max(3, w / 4), lighten(color, 0.35))


def leaf(x: float, y: float, length: float, angle: float, base: str, width: float = 0.42, slits: bool = False) -> str:
    """Pointed leaf from (x, y) along -y turned by `angle`: base fill, shaded half, highlight, veins."""
    w, ln = length * width, length
    full = f"M0 0 C{w:g} {-ln * 0.22:g} {w:g} {-ln * 0.75:g} 0 {-ln:g} C{-w:g} {-ln * 0.75:g} {-w:g} {-ln * 0.22:g} 0 0 Z"
    half = f"M0 0 C{w:g} {-ln * 0.22:g} {w:g} {-ln * 0.75:g} 0 {-ln:g} Z"
    veins = "".join(
        line(f"M0 {-ln * t:g} Q{side * w * 0.35:g} {-ln * (t + 0.08):g} {side * w * 0.62:g} {-ln * (t + 0.2):g}", 4, shade(base, 0.7))
        for t in (0.25, 0.45, 0.62) for side in (-1, 1)
    )
    cuts = ""
    if slits:
        cuts = "".join(
            outlined(f"M{side * w * 0.9:g} {-ln * t:g} Q{side * w * 0.6:g} {-ln * (t + 0.01):g} {side * w * 0.45:g} {-ln * (t + 0.03):g} Q{side * w * 0.6:g} {-ln * (t + 0.06):g} {side * w * 0.88:g} {-ln * (t + 0.08):g} Z", "#ffffff", 4)
            for t in (0.3, 0.52) for side in (-1, 1)
        )
    return g(x, y,
             f'<path d="{full}" fill="{base}"/><path d="{half}" fill="{shade(base)}"/>'
             + veins
             + line(f"M{-w * 0.5:g} {-ln * 0.3:g} Q{-w * 0.62:g} {-ln * 0.58:g} {-w * 0.22:g} {-ln * 0.86:g}", 6, lighten(base, 0.45))
             + line(f"M0 {-ln * 0.04:g} L0 {-ln * 0.86:g}", 5, shade(base, 0.6))
             + outlined(full, "none", 8)
             + cuts,
             rot=angle)


def round_leaf(x: float, y: float, r: float, angle: float, base: str) -> str:
    """Cotyledon: round leaf on a short stalk."""
    d = f"M0 0 C{r * 0.9:g} {-r * 0.2:g} {r * 1.1:g} {-r * 1.6:g} 0 {-r * 1.9:g} C{-r * 1.1:g} {-r * 1.6:g} {-r * 0.9:g} {-r * 0.2:g} 0 0 Z"
    return g(x, y,
             f'<path d="{d}" fill="{base}"/>'
             + f'<path d="M0 0 C{r * 0.9:g} {-r * 0.2:g} {r * 1.1:g} {-r * 1.6:g} 0 {-r * 1.9:g} Z" fill="{shade(base)}"/>'
             + line(f"M{-r * 0.5:g} {-r * 0.6:g} Q{-r * 0.62:g} {-r * 1.2:g} {-r * 0.2:g} {-r * 1.6:g}", 6, lighten(base, 0.45))
             + outlined(d, "none", 8),
             rot=angle)


def heart_leaf(x: float, y: float, s: float, angle: float, base: str) -> str:
    d = "M0 0 C-10 -20 -52 -30 -52 -62 C-52 -88 -20 -96 0 -74 C20 -96 52 -88 52 -62 C52 -30 10 -20 0 0 Z"
    return g(x, y,
             f'<path d="{d}" fill="{base}"/><path d="M0 0 C10 -20 52 -30 52 -62 C52 -88 20 -96 0 -74 Z" fill="{shade(base)}"/>'
             + line("M-30 -66 Q-36 -50 -24 -36", 5, lighten(base, 0.4)) + line("M0 -6 L0 -70", 4, shade(base, 0.6))
             + outlined(d, "none", 7), s, angle)


def fruit(x: float, y: float, r: float, color: str, stalk: bool = True) -> str:
    return (
        (line(f"M{x} {y - r} l2 -22", 7) if stalk else "")
        + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{OL}" stroke-width="7"/>'
        + f'<path d="M{x + r * 0.2:g} {y - r * 0.95:g} A{r} {r} 0 0 1 {x + r * 0.95:g} {y + r * 0.2:g} A{r * 1.1:g} {r * 1.1:g} 0 0 0 {x + r * 0.2:g} {y - r * 0.95:g} Z" fill="{shade(color)}"/>'
        + f'<circle cx="{x - r * 0.38:g}" cy="{y - r * 0.38:g}" r="{r * 0.22:g}" fill="#ffffff"/>'
    )


def flower(x: float, y: float, r: float = 30, color: str = "#ab47bc") -> str:
    petals = "".join(
        f'<ellipse cx="{x + r * math.cos(math.radians(a)):.1f}" cy="{y + r * math.sin(math.radians(a)):.1f}" rx="{r * 0.72:g}" ry="{r * 0.56:g}" '
        f'transform="rotate({a} {x + r * math.cos(math.radians(a)):.1f} {y + r * math.sin(math.radians(a)):.1f})" fill="{color if a % 144 else lighten(color, 0.25)}" stroke="{OL}" stroke-width="6"/>'
        for a in range(0, 360, 72)
    )
    return petals + f'<circle cx="{x}" cy="{y}" r="{r * 0.5:g}" fill="#ffb74d" stroke="{OL}" stroke-width="6"/>' + f'<circle cx="{x - r * 0.15:g}" cy="{y - r * 0.15:g}" r="{r * 0.14:g}" fill="#ffc774"/>'


def bud(x: float, y: float, angle: float, color: str = "#ab47bc") -> str:
    return g(x, y, line("M0 0 L0 -30", 10) + line("M0 0 L0 -30", 5, "#43a047")
             + outlined("M0 -24 C18 -34 16 -64 0 -76 C-16 -64 -18 -34 0 -24 Z", color, 6)
             + outlined("M0 -24 C10 -30 12 -40 8 -48 L0 -36 L-8 -48 C-12 -40 -10 -30 0 -24 Z", "#66bb6a", 5), rot=angle)


# ---------------------------------------------------------------- foliage per phase (local coordinates)


def foliage_germination() -> str:
    sx, sy = SOIL
    d = f"M{sx} {sy} C{sx - 4} {sy - 60} {sx + 50} {sy - 110} {sx + 20} {sy - 140}"
    shell = g(sx + 18, sy - 150,
              outlined("M-30 6 C-34 -24 -12 -44 10 -40 C34 -36 40 -6 28 10 Z", "#a1887f", 7)
              + '<path d="M10 -40 C34 -36 40 -6 28 10 L14 6 C22 -8 22 -28 10 -40 Z" fill="#87726b"/>'
              + line("M-18 -18 Q-10 -30 4 -32", 5, "#b6a29b"), 1.0, 20)
    return stem(d, "#a5d6a7", 14) + round_leaf(sx + 16, sy - 132, 22, 70, "#a5d6a7") + shell


def foliage_seedling() -> str:
    sx, sy = SOIL
    top = sy - 230
    return (
        stem(f"M{sx} {sy} C{sx - 6} {sy - 90} {sx + 6} {sy - 160} {sx} {top}")
        + round_leaf(sx, top + 10, 70, -62, "#66bb6a") + round_leaf(sx, top + 10, 70, 62, "#66bb6a")
        + leaf(sx, top + 4, 80, -16, "#43a047") + leaf(sx, top + 4, 70, 20, "#43a047")
    )


def foliage_vegetative() -> str:
    sx, sy = SOIL
    stems = (
        stem(f"M{sx} {sy} C{sx - 4} {sy - 140} {sx} {sy - 260} {sx} {sy - 360}", "#2e7d32", 18)
        + stem(f"M{sx} {sy - 120} C{sx - 60} {sy - 160} {sx - 120} {sy - 180} {sx - 170} {sy - 210}", "#2e7d32", 12)
        + stem(f"M{sx} {sy - 170} C{sx + 60} {sy - 200} {sx + 120} {sy - 230} {sx + 170} {sy - 270}", "#2e7d32", 12)
    )
    ls = [
        (sx - 170, sy - 210, 170, -70), (sx + 170, sy - 270, 170, 68), (sx - 90, sy - 175, 130, -30),
        (sx + 90, sy - 220, 130, 34), (sx, sy - 360, 190, -4), (sx, sy - 300, 150, -46), (sx, sy - 320, 150, 44),
        (sx - 10, sy - 80, 110, -84), (sx + 10, sy - 100, 110, 84),
    ]
    return stems + "".join(leaf(x, y, ln, a, "#2e7d32" if i % 2 else "#388e3c") for i, (x, y, ln, a) in enumerate(ls))


def foliage_flowering() -> str:
    sx, sy = SOIL
    return (
        stem(f"M{sx} {sy} C{sx - 6} {sy - 120} {sx + 4} {sy - 240} {sx} {sy - 330}")
        + stem(f"M{sx} {sy - 150} C{sx - 80} {sy - 170} {sx - 140} {sy - 210} {sx - 180} {sy - 260}", w=11)
        + stem(f"M{sx} {sy - 200} C{sx + 80} {sy - 220} {sx + 140} {sy - 260} {sx + 170} {sy - 310}", w=11)
        + leaf(sx - 10, sy - 60, 140, -70, "#66bb6a") + leaf(sx + 10, sy - 90, 140, 72, "#66bb6a")
        + leaf(sx, sy - 230, 110, -40, "#43a047") + leaf(sx, sy - 260, 110, 44, "#43a047")
        + bud(sx - 70, sy - 180, -40) + bud(sx + 80, sy - 228, 36)
        + flower(sx - 180, sy - 270, 34) + flower(sx + 170, sy - 320, 34) + flower(sx, sy - 350, 40)
    )


def foliage_harvest() -> str:
    sx, sy = SOIL
    return (
        stem(f"M{sx} {sy} C{sx - 6} {sy - 120} {sx + 4} {sy - 240} {sx} {sy - 330}", "#7cb342")
        + stem(f"M{sx} {sy - 170} C{sx - 80} {sy - 190} {sx - 150} {sy - 220} {sx - 190} {sy - 250}", "#7cb342", 11)
        + stem(f"M{sx} {sy - 220} C{sx + 80} {sy - 240} {sx + 150} {sy - 270} {sx + 190} {sy - 300}", "#7cb342", 11)
        + leaf(sx - 10, sy - 80, 130, -72, "#9ccc65") + leaf(sx + 10, sy - 110, 120, 70, "#c0ca33")
        + leaf(sx, sy - 330, 120, -8, "#9ccc65")
        + fruit(sx - 190, sy - 220, 44, "#ffa726") + fruit(sx + 190, sy - 266, 44, "#ffa726")
        + fruit(sx - 80, sy - 170, 38, "#ffa726") + fruit(sx + 76, sy - 204, 36, "#ffb74d")
    )


def foliage_ripening() -> str:
    sx, sy = SOIL
    return (
        stem(f"M{sx} {sy} C{sx - 6} {sy - 120} {sx + 4} {sy - 240} {sx} {sy - 330}")
        + stem(f"M{sx} {sy - 150} C{sx - 80} {sy - 170} {sx - 150} {sy - 200} {sx - 190} {sy - 240}", w=11)
        + stem(f"M{sx} {sy - 200} C{sx + 80} {sy - 220} {sx + 150} {sy - 250} {sx + 190} {sy - 290}", w=11)
        + leaf(sx - 10, sy - 70, 140, -70, "#66bb6a") + leaf(sx + 10, sy - 100, 130, 72, "#66bb6a")
        + leaf(sx, sy - 330, 140, -10, "#43a047") + leaf(sx, sy - 290, 110, 48, "#43a047")
        + fruit(sx - 190, sy - 208, 40, "#e65100") + fruit(sx + 190, sy - 256, 38, "#ffa726")
        + fruit(sx - 84, sy - 140, 34, "#ffb74d") + fruit(sx + 84, sy - 186, 30, "#66bb6a")
    )


def foliage_juvenile() -> str:
    sx, sy = SOIL
    return (
        stem(f"M{sx} {sy} C{sx + 10} {sy - 110} {sx + 50} {sy - 200} {sx + 70} {sy - 270}", "#26a69a")
        + stem(f"M{sx + 30} {sy - 130} C{sx - 20} {sy - 160} {sx - 70} {sy - 170} {sx - 110} {sy - 180}", "#26a69a", 10)
        + leaf(sx + 70, sy - 266, 150, 20, "#26a69a") + leaf(sx - 110, sy - 178, 130, -64, "#26a69a")
        + leaf(sx + 46, sy - 190, 110, 64, "#26a69a") + leaf(sx + 8, sy - 70, 90, -54, "#26a69a")
    )


def foliage_climbing() -> str:
    sx, sy = SOIL
    pole = (
        outlined(f"M{sx - 22} {sy + 6} L{sx - 22} {sy - 470} Q{sx - 22} {sy - 490} {sx} {sy - 490} Q{sx + 22} {sy - 490} {sx + 22} {sy - 470} L{sx + 22} {sy + 6} Z", "#795548", 7)
        + "".join(f'<ellipse cx="{sx + dx}" cy="{sy - yy}" rx="16" ry="10" fill="#689f38" stroke="{OL}" stroke-width="4"/>' for dx, yy in [(-8, 80), (8, 200), (-6, 320), (6, 420)])
        + line(f"M{sx - 10} {sy - 20} L{sx - 10} {sy - 460}", 5, "#967a70")
    )
    vine = f"M{sx} {sy} C{sx + 90} {sy - 60} {sx + 90} {sy - 120} {sx} {sy - 160} C{sx - 90} {sy - 200} {sx - 90} {sy - 260} {sx} {sy - 300} C{sx + 90} {sy - 340} {sx + 90} {sy - 400} {sx + 10} {sy - 450} C{sx - 20} {sy - 470} {sx - 30} {sy - 500} {sx - 10} {sy - 530}"
    tendrils = "".join(line(d, 5, "#00695c") for d in [
        f"M{sx + 70} {sy - 110} q30 -6 34 -30 q2 -18 -16 -16", f"M{sx - 72} {sy - 250} q-30 -8 -32 -32 q0 -16 16 -14",
        f"M{sx + 66} {sy - 380} q28 -10 28 -34 q-2 -14 -16 -10"])
    roots = line(f"M{sx - 66} {sy - 210} q-8 40 4 70", 6, "#a1887f") + line(f"M{sx + 64} {sy - 100} q10 30 0 56", 6, "#a1887f")
    hearts = "".join(heart_leaf(x, y, s, a, "#00796b" if i % 2 else "#004d40") for i, (x, y, s, a) in enumerate([
        (sx + 74, sy - 60, 1.1, 60), (sx - 74, sy - 210, 1.2, -60), (sx + 74, sy - 340, 1.1, 58),
        (sx - 60, sy - 100, 0.9, -110), (sx + 60, sy - 250, 0.9, 110), (sx - 20, sy - 470, 0.9, -40)]))
    return pole + stem(vine, "#00695c", 12) + roots + tendrils + hearts


def foliage_mature() -> str:
    """Nine leaves fanned out on radiating stalks in three sizes; the central one fenestrated."""
    sx, sy = SOIL
    fan = [(-74, 150, 140), (74, 150, 140), (-48, 190, 170), (48, 190, 170), (-22, 230, 190), (22, 230, 190), (-96, 100, 110), (96, 100, 110), (0, 250, 220)]
    parts = ""
    for i, (a, r, ln) in enumerate(fan):
        ex, ey = sx + r * math.sin(math.radians(a)), sy - r * math.cos(math.radians(a))
        parts += stem(f"M{sx} {sy} Q{sx + (ex - sx) * 0.3:.1f} {sy - r * 0.6:.1f} {ex:.1f} {ey:.1f}", "#558b2f", 9)
        parts += leaf(ex, ey, ln, a, "#33691e" if i % 2 else "#3d7a26", 0.5, slits=i == 8)
    return parts


def foliage_dormancy() -> str:
    sx, sy = SOIL
    twig = "#8d8d7a"
    return (
        stem(f"M{sx} {sy} C{sx - 6} {sy - 100} {sx + 6} {sy - 170} {sx - 10} {sy - 250}", twig, 13)
        + stem(f"M{sx} {sy - 110} C{sx + 40} {sy - 140} {sx + 70} {sy - 160} {sx + 90} {sy - 200}", twig, 9)
        + stem(f"M{sx + 40} {sy} C{sx + 50} {sy - 40} {sx + 40} {sy - 80} {sx + 60} {sy - 110}", twig, 8)
        + outlined(f"M{sx - 4} {sy - 30} C{sx - 30} {sy - 36} {sx - 40} {sy - 60} {sx - 30} {sy - 76} C{sx - 14} {sy - 60} {sx - 6} {sy - 48} {sx - 4} {sy - 30} Z", "#66bb6a", 5)
    )


def foliage_senescence() -> str:
    sx, sy = SOIL
    capsule = g(sx + 20, sy - 120, line("M0 0 l14 14", 5) + outlined("M10 10 C34 4 46 26 38 44 C26 52 8 40 10 10 Z", "#c8a96e", 5))
    return (
        stem(f"M{sx} {sy} C{sx - 6} {sy - 120} {sx + 4} {sy - 240} {sx} {sy - 330}", "#9e9d24")
        + leaf(sx, sy - 330, 110, 10, "#a0522d") + leaf(sx, sy - 250, 130, -52, "#bf8040")
        + leaf(sx, sy - 200, 130, 56, "#d4a056") + leaf(sx, sy - 120, 140, -76, "#9ccc65")
        + leaf(sx, sy - 160, 120, 118, "#d4a056")  # loosening, hanging aslant
        + leaf(sx + 240, sy - 330, 100, 150, "#bf8040")  # falling free
        + line(f"M{sx + 210} {sy - 410} q14 -20 0 -40 M{sx + 250} {sy - 420} q14 -20 0 -40", 5, "#bdbdbd")
        + capsule
    )


def foliage_flushing() -> str:
    sx, sy = SOIL
    return (
        stem(f"M{sx} {sy} C{sx - 6} {sy - 120} {sx + 4} {sy - 240} {sx} {sy - 340}")
        + leaf(sx, sy - 70, 140, -76, "#e6ee9c") + leaf(sx, sy - 90, 140, 76, "#e6ee9c")
        + leaf(sx, sy - 180, 140, -52, "#c5e1a5") + leaf(sx, sy - 200, 140, 52, "#c5e1a5")
        + leaf(sx, sy - 290, 130, -26, "#43a047") + leaf(sx, sy - 300, 120, 28, "#43a047")
        + leaf(sx, sy - 340, 120, 0, "#43a047")
    )


def foliage_leaf_phase() -> str:
    sx, sy = SOIL
    bulb = outlined(f"M{sx - 56} {sy + 4} C{sx - 70} {sy - 50} {sx - 30} {sy - 80} {sx} {sy - 96} C{sx + 30} {sy - 80} {sx + 70} {sy - 50} {sx + 56} {sy + 4} Z", "#d7ccc8", 7)
    straps = "".join(leaf(sx + dx, sy - 70, ln, a, "#81c784" if i % 2 else "#66bb6a", 0.2) for i, (dx, ln, a) in enumerate([
        (-30, 300, -36), (30, 300, 36), (-14, 360, -14), (14, 350, 16), (0, 260, -58), (0, 260, 58)]))
    return straps + bulb + line(f"M{sx - 36} {sy - 30} Q{sx - 30} {sy - 60} {sx - 10} {sy - 76}", 6, "#efebe9")


# ---------------------------------------------------------------- side props (scene coordinates)


def moon_and_stars(x: float, y: float) -> str:
    moon = outlined(f"M{x} {y - 50} A50 50 0 1 0 {x + 40} {y + 30} A40 40 0 1 1 {x} {y - 50} Z", "#fff9c4", 7)
    return moon + sparkle(x + 110, y - 30, 18, "#ffe082") + sparkle(x + 80, y + 70, 12, "#ffe082")


def hooded_plant(cx: float, yb: float) -> str:
    pot = outlined(f"M{cx - 70} {yb - 130} L{cx + 70} {yb - 130} L{cx + 56} {yb} L{cx - 56} {yb} Z", "#8d6e63") + f'<path d="M{cx - 64} {yb - 90} L{cx + 64} {yb - 90} L{cx + 61} {yb - 64} L{cx - 61} {yb - 64} Z" fill="#a1887f"/>' + outlined(f"M{cx - 70} {yb - 130} L{cx + 70} {yb - 130} L{cx + 56} {yb} L{cx - 56} {yb} Z", "none")
    peek = g(cx - 70, yb - 150, outlined("M0 0 C30 -10 50 -40 40 -70 C10 -60 -6 -30 0 0 Z", "#66bb6a", 6))
    hood = (
        outlined(f"M{cx - 120} {yb - 130} C{cx - 120} {yb - 330} {cx + 120} {yb - 330} {cx + 120} {yb - 130} Z", "#7e57c2", 8)
        + f'<path d="M{cx + 40} {yb - 290} C{cx + 100} {yb - 260} {cx + 116} {yb - 200} {cx + 116} {yb - 134} L{cx + 70} {yb - 134} C{cx + 70} {yb - 200} {cx + 62} {yb - 250} {cx + 40} {yb - 290} Z" fill="#6a4aa5"/>'
        + line(f"M{cx - 84} {yb - 180} C{cx - 82} {yb - 240} {cx - 50} {yb - 280} {cx - 10} {yb - 290}", 8, "#9779cf")
        + f'<rect x="{cx - 20}" y="{yb - 330}" width="40" height="26" rx="12" fill="#5e3fa0" stroke="{OL}" stroke-width="7"/>'
    )
    return pot + peek + hood


def drying_rack(x0: float, x1: float, y: float, yb: float) -> str:
    legs = "".join(line(f"M{px} {y - 10} L{px + dx} {yb}", 24) + line(f"M{px} {y - 10} L{px + dx} {yb}", 12, "#795548") for px, dx in [(x0, -20), (x1, 20)])
    bundles = "".join(
        g(bx, y + 14,
          line("M0 -14 L0 10", 5)
          + outlined("M-16 10 L16 10 L38 150 Q0 166 -38 150 Z", "#ffa726", 6)
          + '<path d="M8 10 L16 10 L38 150 Q24 158 14 160 Z" fill="#d69a41"/>'
          + line("M-8 40 L-16 140 M4 40 L6 150", 4, "#d69a41")
          + "".join(g(sx, 60 + k * 30, outlined("M0 0 C14 -4 22 -16 20 -28 C8 -22 0 -12 0 0 Z", "#9ccc65", 4), 1, r) for k, (sx, r) in enumerate([(-30, -30), (26, 40), (-34, -40)]))
          + outlined("M-20 4 L20 4 L20 20 L-20 20 Z", "#795548", 5), 1.0, rot)
        for bx, rot in [(x0 + 70, -3), ((x0 + x1) / 2, 2), (x1 - 70, -2)]
    )
    return legs + line(f"M{x0 - 20} {y} L{x1 + 20} {y}", 22) + line(f"M{x0 - 20} {y} L{x1 + 20} {y}", 12, "#6d4c41") + bundles


# ---------------------------------------------------------------- scenes


def centered(
    face: str, foliage: str, left: Arm = REST_L, right: Arm = REST_R, extra: str = "", tilt: float = 0, grow: float = 1.25
) -> str:
    """KAMI in the middle; `grow` scales the phase plant about its soil point so it reads beside the pot."""
    place = Placement(CENTER.x, CENTER.scale, tilt, CENTER.baseline)
    sx, sy = SOIL
    plant = f'<g transform="translate({sx} {sy}) scale({grow:g}) translate({-sx} {-sy})">{foliage}</g>'
    return kami(face, left, right, pose("entspannt"), place, extra=extra, foliage=plant)


def scene_germination() -> str:
    return centered("curious", foliage_germination(), Arm((322, 770), (318, 800), (330, 830)), Arm((708, 770), (712, 800), (700, 830)), grow=1.8)


def scene_seedling() -> str:
    return centered("proud", foliage_seedling(), REST_L, WAVE_UP_R, grow=1.5)


def scene_vegetative() -> str:
    return centered("energetic", foliage_vegetative(), FLEX_L, FLEX_R, grow=1.05)


def scene_flowering() -> str:
    return centered("peaceful", foliage_flowering(), Arm((270, 700), (210, 520), (310, 300)), REST_R)


def scene_harvest() -> str:
    held = fruit(794, 560, 30, "#ffa726", stalk=False)
    sparks = sparkle(150, 300, 22) + sparkle(880, 260, 18) + sparkle(860, 520, 14)
    return centered("joyful", foliage_harvest(), WAVE_UP_L, Arm((730, 700), (780, 640), (794, 590)), extra=held) + sparks


def scene_ripening() -> str:
    return centered("focused", foliage_ripening(), Arm((280, 720), (240, 620), (270, 520)), REST_R)


def scene_juvenile() -> str:
    return centered("amazed", foliage_juvenile(), REST_L, Arm((740, 700), (780, 600), (760, 480)), tilt=6)


def scene_climbing() -> str:
    return centered("determined", foliage_climbing(), WAVE_UP_L, WAVE_UP_R, grow=1.0)


def scene_mature() -> str:
    return centered("peaceful", foliage_mature(), OPEN_L, OPEN_R)


def nightcap() -> str:
    """Sleeping cap aslant on the left of the rim (local coordinates, §11.2 rule 4)."""
    return (
        '<g transform="translate(380 528) rotate(-18)">'
        + outlined("M-120 10 C-110 -80 -40 -150 70 -170 C40 -120 30 -60 120 10 Z", "#78909c", 9)
        + '<path d="M70 -170 C40 -120 30 -60 120 10 L70 10 C30 -50 40 -120 70 -170 Z" fill="#607883"/>'
        + line("M-80 -30 C-60 -90 -10 -130 40 -150", 8, "#93a6af")
        + f'<rect x="-136" y="-6" width="272" height="36" rx="18" fill="#eceff1" stroke="{OL}" stroke-width="9"/>'
        + f'<circle cx="74" cy="-172" r="30" fill="#ffffff" stroke="{OL}" stroke-width="8"/>'
        + "</g>"
    )


def scene_dormancy() -> str:
    return centered("sleeping", foliage_dormancy(), LOOSE_L, LOOSE_R, extra=nightcap()) + zz(700, 300, 1.0) + zz(760, 230, 1.3) + zz(830, 150, 1.6)


def scene_senescence() -> str:
    return centered("peaceful", foliage_senescence(), LOOSE_L, LOOSE_R)


def scene_flushing() -> str:
    place = Placement(CENTER.x, CENTER.scale, 0, CENTER.baseline)
    dx, dy = place.to_scene((600, 905))
    drip = (
        f'<g transform="translate({dx:g} {dy + 4:g})">'
        + outlined("M0 -24 C12 -8 20 4 20 14 A20 20 0 0 1 -20 14 C-20 4 -12 -8 0 -24 Z", "#039be5", 6)
        + line("M-8 8 Q-10 18 -2 24", 5, "#ffffff") + "</g>"
    )
    return centered("focused", foliage_flushing()) + drip


def scene_leaf_phase() -> str:
    return centered("peaceful", foliage_leaf_phase(), REST_L, Arm((740, 700), (800, 600), (770, 500)), grow=1.0) + sun(860, 170, 52)


def scene_short_day_induction() -> str:
    left = Arm((290, 760), (270, 790), (320, 812))
    right = Arm((760, 700), (840, 600), (900, 540))
    return (
        moon_and_stars(780, 160)
        + kami("skeptical", left, right, pose("asymmetrisch"), SIDE)
        + ground(800, 72, 920) + hooded_plant(800, 920)
    )


def scene_drying() -> str:
    right = Arm((760, 700), (850, 600), (900, 520))
    return ground(764, 206, 920) + drying_rack(600, 930, 330, 920) + kami("peaceful", REST_L, right, pose("entspannt"), SIDE)


def scene_curing() -> str:
    right = Arm((780, 700), (900, 540), (950, 440))
    return ground(780, 156, 920) + storage_jar(780, 920, 1.6) + kami("peaceful", REST_L, right, pose("entspannt"), SIDE)


SCENES = {
    "climbing": scene_climbing,
    "curing": scene_curing,
    "dormancy": scene_dormancy,
    "drying": scene_drying,
    "flowering": scene_flowering,
    "flushing": scene_flushing,
    "germination": scene_germination,
    "harvest": scene_harvest,
    "juvenile": scene_juvenile,
    "leaf-phase": scene_leaf_phase,
    "mature": scene_mature,
    "ripening": scene_ripening,
    "seedling": scene_seedling,
    "senescence": scene_senescence,
    "short-day-induction": scene_short_day_induction,
    "vegetative": scene_vegetative,
}


def render(name: str) -> str:
    return document(f"Kami – Phase {name}", SCENES[name](), "phases.py", SIZE, SIZE)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--only", help="comma-separated phase names")
    args = ap.parse_args()
    only = args.only.split(",") if args.only else None
    write_all(SCENES, args.out_dir, "timeline-kami-phase-{}.svg", "Kami – Phase {}", "phases.py", only, SIZE, SIZE)


if __name__ == "__main__":
    main()
