"""Shared KAMI building blocks for the composed vector illustrations (errors, features, phases, states).

KAMI is built from the 3D base SVG (characters/kami/reference/base/kami-base-3d.svg: more
contours, translucent light/shade gradients, contact shadow) with a leaf pose (leaves.py), an
emotion face and two drawn arms, then placed in a 1024x768 scene. Palette fills, outline
#1b5e20, transparent background, no lettering.

`document()` gives every prop the same light: `with_depth()` lays a translucent light/shade
overlay over each filled shape outside KAMI, and `ground()` adds a contact shadow under a
standing prop. The gradients are a deliberate exception to reference §8 for all composed series.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from pathlib import Path

import leaves

ROOT = Path(__file__).resolve().parents[2]
W, H = 1024, 768
OL = "#1b5e20"  # outline
BASELINE = 700  # scene y of the pot bottom

# Positions in kami-base.svg (local coordinates).
EYE_L, EYE_R, MOUTH = (447, 742), (588, 742), (517, 775)
SHOULDER_L, SHOULDER_R = (340, 736), (690, 736)
POT_BOTTOM = (515, 905)
BASE_3D = ROOT / "characters/kami/reference/base/kami-base-3d.svg"


# ---------------------------------------------------------------- shapes


def drop(x: float, y: float, s: float = 1.0, rot: float = 0) -> str:
    """Water drop (sweat or tear), tip up."""
    return (
        f'<g transform="translate({x:g} {y:g}) rotate({rot:g}) scale({s:g})">'
        f'<path d="M0 -24 C10 -10 16 0 16 8 A16 16 0 0 1 -16 8 C-16 0 -10 -10 0 -24 Z" '
        f'fill="#4fc3f7" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M-7 4 Q-8 12 -2 16" fill="none" stroke="#ffffff" stroke-width="4" '
        f'stroke-linecap="round"/></g>'
    )


def eye(cx: float, cy: float, r: float = 27, glint_dy: float = 0) -> str:
    return (
        f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="#000000"/>'
        f'<circle cx="{cx - r / 3:g}" cy="{cy - r / 2.7 + glint_dy:g}" r="{r / 3:g}" fill="#ffffff"/>'
        f'<circle cx="{cx + r / 3:g}" cy="{cy + r / 2.7 + glint_dy / 2:g}" r="{r / 6.5:g}" fill="#ffffff"/>'
    )


def line(d: str, w: float = 7, color: str = OL) -> str:
    return (
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w:g}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def question_mark(x: float, y: float, s: float, color: str, rot: float = 0) -> str:
    """Question-mark symbol as a stroked hook plus dot, with an outline underneath."""
    hook = "M-30 -42 C-30 -78 30 -78 30 -42 C30 -16 0 -12 0 14"
    return (
        f'<g transform="translate({x:g} {y:g}) rotate({rot:g}) scale({s:g})">'
        f'{line(hook, 26)}<circle cx="0" cy="44" r="14" fill="{OL}"/>'
        f'{line(hook, 14, color)}<circle cx="0" cy="44" r="8" fill="{color}"/></g>'
    )


def bolt(x: float, y: float, s: float = 1.0, rot: float = 0) -> str:
    return (
        f'<g transform="translate({x:g} {y:g}) rotate({rot:g}) scale({s:g})">'
        f'<path d="M8 -50 L-22 6 L0 6 L-10 50 L24 -10 L2 -10 Z" fill="#ffb74d" '
        f'stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M2 -34 L-12 0" fill="none" stroke="#ffc774" stroke-width="4" '
        f'stroke-linecap="round"/></g>'
    )


def warning(x: float, y: float, s: float = 1.0, rot: float = 0) -> str:
    return (
        f'<g transform="translate({x:g} {y:g}) rotate({rot:g}) scale({s:g})">'
        f'<path d="M0 -34 L32 24 L-32 24 Z" fill="#ed6c02" stroke="{OL}" stroke-width="6" '
        f'stroke-linejoin="round"/>'
        f'<path d="M-4 -18 L-22 16" fill="none" stroke="#f1904d" stroke-width="4" stroke-linecap="round"/>'
        f'{line("M0 -14 L0 4", 7, "#ffffff")}<circle cx="0" cy="14" r="4" fill="#ffffff"/></g>'
    )


def zz(x: float, y: float, s: float) -> str:
    """Abstract sleep zigzag."""
    d = "M-14 -14 L14 -14 L-14 14 L14 14"
    return f'<g transform="translate({x:g} {y:g}) scale({s:g})">{line(d, 12)}{line(d, 6, "#5c6bc0")}</g>'


# ---------------------------------------------------------------- faces (local coordinates)

FACES = {
    "skeptical": eye(*EYE_L, 27) + eye(EYE_R[0], 746, 19)
    + line("M413 702 Q447 682 481 696", 6) + line("M562 720 L614 712", 6)
    + line("M496 786 L540 772"),
    "worried": eye(*EYE_L, 25) + eye(*EYE_R, 25)
    + line("M418 712 Q446 708 472 696", 6) + line("M563 696 Q589 708 617 712", 6)
    + line("M488 784 q9.5 -9 19 0 t19 0 t19 0")
    + drop(668, 668, 0.9),
    "sad": eye(*EYE_L, 25, 8) + eye(*EYE_R, 25, 8)
    + line("M418 712 Q446 708 472 696", 6) + line("M563 696 Q589 708 617 712", 6)
    + line("M495 790 Q517 770 539 790")
    + drop(424, 790, 0.8),
    "curious": eye(EYE_L[0], 740, 31) + eye(EYE_R[0], 744, 24)
    + line("M411 694 Q447 676 483 692", 6)
    + f'<ellipse cx="{MOUTH[0]}" cy="782" rx="10" ry="12" fill="{OL}"/>',
    "sleeping": line("M421 744 Q447 764 473 744") + line("M562 744 Q588 764 614 744")
    + f'<ellipse cx="{MOUTH[0]}" cy="784" rx="8" ry="6" fill="{OL}"/>',
    "panicked": eye(EYE_L[0], 738, 35) + eye(EYE_R[0], 738, 35)
    + line("M410 688 Q444 670 476 684", 6) + line("M558 684 Q590 670 624 688", 6)
    + f'<ellipse cx="{MOUTH[0]}" cy="796" rx="20" ry="24" fill="{OL}"/>'
    + f'<ellipse cx="{MOUTH[0]}" cy="808" rx="11" ry="7" fill="#d32f2f"/>'
    + drop(670, 670, 0.9) + drop(366, 676, 0.75, -15),
    "focused": "".join(
        f'<path d="M{x - 25} {742 - 6} L{x + 25} {742 - 6} A25 25 0 0 1 {x - 25} {742 - 6} Z" fill="#000000"/>'
        f'<circle cx="{x - 8}" cy="{742 + 4}" r="6" fill="#ffffff"/>'
        for x in (EYE_L[0], EYE_R[0])
    )
    + line("M418 708 L474 718", 6) + line("M561 718 L617 708", 6)
    + line("M499 780 L535 780"),
}


def star_glint(cx: float, cy: float, r: float) -> str:
    """Four-point sparkle used as eye highlight (energetic) or as a celebration spark."""
    k = r * 0.28
    return (
        f'<path d="M{cx:g} {cy - r:g} Q{cx + k:g} {cy - k:g} {cx + r:g} {cy:g} Q{cx + k:g} {cy + k:g} {cx:g} {cy + r:g} '
        f'Q{cx - k:g} {cy + k:g} {cx - r:g} {cy:g} Q{cx - k:g} {cy - k:g} {cx:g} {cy - r:g} Z" fill="#ffffff"/>'
    )


def _flat_eye(x: float, r: float = 26, cut: float = 8) -> str:
    """Eye with a flat upper lid (confident, focused)."""
    y = 742
    return (
        f'<path d="M{x - r * 0.95:g} {y - cut:g} L{x + r * 0.95:g} {y - cut:g} A{r} {r} 0 0 1 {x - r * 0.95:g} {y - cut:g} Z" fill="#000000"/>'
        f'<circle cx="{x - 8}" cy="{y + 3}" r="6" fill="#ffffff"/>'
    )


SMILE = "M492 770 Q517 796 543 770"
BROAD = "M480 766 Q517 808 554 766"
OPEN_SMILE = (
    f'<path d="M482 768 Q517 772 552 768 Q548 812 517 812 Q486 812 482 768 Z" fill="{OL}"/>'
    '<path d="M500 800 Q517 790 534 800 Q528 808 517 808 Q506 808 500 800 Z" fill="#d32f2f"/>'
)

FACES.update({
    "happy": eye(*EYE_L) + eye(*EYE_R) + line(SMILE),
    "proud": _flat_eye(EYE_L[0], 27, 6) + _flat_eye(EYE_R[0], 27, 6) + line(BROAD),
    "joyful": line("M421 752 Q447 722 473 752", 8) + line("M562 752 Q588 722 614 752", 8) + OPEN_SMILE,
    "peaceful": line("M421 744 Q447 762 473 744") + line("M562 744 Q588 762 614 744") + line(SMILE, 6),
    "energetic": "".join(
        f'<circle cx="{x}" cy="740" r="30" fill="#000000"/>' + star_glint(x - 9, 730, 12)
        + f'<circle cx="{x + 11}" cy="752" r="4" fill="#ffffff"/>'
        for x in (EYE_L[0], EYE_R[0])
    ) + line("M412 694 L478 688", 6) + line("M557 688 L623 694", 6) + OPEN_SMILE,
    "amazed": eye(EYE_L[0], 740, 32) + eye(EYE_R[0], 740, 32)
    + line("M410 688 Q446 672 482 688", 6) + line("M553 688 Q589 672 625 688", 6) + OPEN_SMILE,
    "determined": _flat_eye(EYE_L[0], 25, 7) + _flat_eye(EYE_R[0], 25, 7)
    + line("M418 706 L474 716", 6) + line("M561 716 L617 706", 6) + line("M496 776 Q517 790 538 776"),
})


# ---------------------------------------------------------------- arms (local coordinates)


@dataclass(frozen=True)
class Arm:
    """Arm stroke from a shoulder through two control points to a ball hand."""

    c1: tuple[float, float]
    c2: tuple[float, float]
    hand: tuple[float, float]


REST_L = Arm((314, 768), (300, 806), (294, 858))
REST_R = Arm((716, 768), (730, 806), (736, 858))


def arm_svg(shoulder: tuple[float, float], arm: Arm) -> str:
    """Arm and ball hand as in kami-base-3d.svg (inner line, shaded sphere)."""
    (sx, sy), (ax, ay), (bx, by), (hx, hy) = shoulder, arm.c1, arm.c2, arm.hand
    d = f"M{sx} {sy} C{ax} {ay} {bx} {by} {hx} {hy}"
    return (
        line(d, 12) + line(d, 4, "#2e7d32")
        + f'<circle cx="{hx}" cy="{hy}" r="22" fill="{OL}"/>'
        + f'<circle cx="{hx - 4}" cy="{hy - 5}" r="14" fill="#2e7d32"/>'
        + f'<circle cx="{hx - 8}" cy="{hy - 9}" r="7" fill="#43a047"/>'
        + f'<circle cx="{hx - 10}" cy="{hy - 11}" r="2.5" fill="#c8f7c5"/>'
        + f'<circle cx="{hx}" cy="{hy}" r="22" fill="url(#g-ball)"/>'
    )


# ---------------------------------------------------------------- KAMI


@dataclass(frozen=True)
class Placement:
    x: float  # scene x of the pot's centre line
    scale: float = 0.58
    tilt: float = 0  # degrees about the pot bottom
    baseline: float = BASELINE  # scene y of the pot bottom

    def to_scene(self, p: tuple[float, float]) -> tuple[float, float]:
        a = math.radians(self.tilt)
        dx, dy = p[0] - POT_BOTTOM[0], p[1] - POT_BOTTOM[1]
        rx, ry = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
        return self.x + rx * self.scale, self.baseline + ry * self.scale

    @property
    def transform(self) -> str:
        tx = self.x - POT_BOTTOM[0] * self.scale
        ty = self.baseline - POT_BOTTOM[1] * self.scale
        rot = f" rotate({self.tilt:g} {POT_BOTTOM[0]} {POT_BOTTOM[1]})" if self.tilt else ""
        return f"translate({tx:g} {ty:g}) scale({self.scale:g}){rot}"


def _between(svg: str, start: str, end: str, new: str) -> str:
    i, j = svg.index(start), svg.index(end)
    return svg[:i] + new + svg[j:]


def kami(
    face: str,
    left: Arm,
    right: Arm,
    pose: leaves.Pose,
    place: Placement,
    extra: str = "",
    foliage: str | None = None,
) -> str:
    """KAMI in the scene. `foliage` (local coordinates) replaces stem and leaves, e.g. for growth phases.

    `extra` and `foliage` get the prop light; the result is fenced by KAMI_START/KAMI_END so that
    `document()` does not light KAMI a second time.
    """
    svg = leaves.render(BASE_3D.read_text(encoding="utf-8"), pose)
    svg = _between(svg, "  <!-- ARMS", "  <!-- POT BODY", "")
    # glossy depth over the black eyes, as in the 3D base
    face_svg = re.sub(r'(<circle [^>]*fill="#000000"/>)', lambda m: m[1] + m[1].replace('fill="#000000"', 'fill="url(#g-eye)"'), FACES[face])
    svg = _between(svg, "  <!-- FACE", "  <!-- RIM", f"  <!-- FACE -->\n  {face_svg}\n")
    if foliage is not None:
        svg = _between(svg, "  <!-- STEM", "  <!-- soil heaped", f"  <!-- FOLIAGE -->\n  {with_depth(foliage)}\n")
        svg = svg[: svg.index("  <!-- LEAVES")] + "</svg>\n"
    body = svg[svg.index(">", svg.index("<svg")) + 1 : svg.rindex("</svg>")]
    body = re.sub(r"\s*<title>.*?</title>", "", body)
    arms = arm_svg(SHOULDER_L, left) + arm_svg(SHOULDER_R, right)
    return f'{KAMI_START}<g transform="{place.transform}">{body}  {with_depth(extra)}{arms}\n</g>{KAMI_END}'


def pose(name: str) -> leaves.Pose:
    return next(p for p in leaves.POSES if p.name == name)


# Milder droop than "haengend" for worried and drowsy KAMI: leaves sag beside the stem.
SAGGING = leaves.Pose(
    "besorgt", "↘↙", "besorgt, schlaefrig", -92, -92, length=0.78, width=0.92,
    anchor=(412, 422), branch="M517 446 C508 406 462 390 412 422",
)


# ---------------------------------------------------------------- shared props


def shade(hex_color: str, f: float = 0.84) -> str:
    """Darker step of a palette colour (same rule as vectorize.py)."""
    r, g_, b = (int(hex_color[i : i + 2], 16) for i in (1, 3, 5))
    return f"#{round(r * f):02x}{round(g_ * f):02x}{round(b * f):02x}"


def lighten(hex_color: str, f: float = 0.22) -> str:
    """Lighter step of a palette colour, mixed towards white."""
    r, g_, b = (int(hex_color[i : i + 2], 16) for i in (1, 3, 5))
    return f"#{round(r + (255 - r) * f):02x}{round(g_ + (255 - g_) * f):02x}{round(b + (255 - b) * f):02x}"


def outlined(d: str, fill: str, w: float = 7) -> str:
    return f'<path d="{d}" fill="{fill}" stroke="{OL}" stroke-width="{w:g}" stroke-linejoin="round"/>'


def g(x: float, y: float, inner: str, s: float = 1.0, rot: float = 0) -> str:
    return f'<g transform="translate({x:g} {y:g}) rotate({rot:g}) scale({s:g})">{inner}</g>'


def plant_leaf(length: float = 60, fill: str = "#66bb6a", light: str = "#98ee99") -> str:
    """Pointed leaf from the origin along -y, with midrib and highlight."""
    w = length * 0.42
    d = f"M0 0 C{w:g} {-length * 0.25:g} {w:g} {-length * 0.75:g} 0 {-length:g} C{-w:g} {-length * 0.75:g} {-w:g} {-length * 0.25:g} 0 0 Z"
    return (
        outlined(d, fill, 5)
        + line(f"M{-w * 0.45:g} {-length * 0.3:g} Q{-w * 0.6:g} {-length * 0.6:g} {-w * 0.2:g} {-length * 0.85:g}", 4, light)
        + line(f"M0 {-length * 0.08:g} L0 {-length * 0.8:g}", 3, "#2e7d32")
    )


def sparkle(x: float, y: float, r: float, color: str = "#ffa726") -> str:
    k = r * 0.3
    d = f"M{x:g} {y - r:g} Q{x + k:g} {y - k:g} {x + r:g} {y:g} Q{x + k:g} {y + k:g} {x:g} {y + r:g} Q{x - k:g} {y + k:g} {x - r:g} {y:g} Q{x - k:g} {y - k:g} {x:g} {y - r:g} Z"
    return outlined(d, color, 5)


def water_drop(x: float, y: float, s: float = 1.0) -> str:
    return g(x, y, outlined("M0 -18 C8 -6 12 2 12 8 A12 12 0 0 1 -12 8 C-12 2 -8 -6 0 -18 Z", "#4fc3f7", 5)
             + line("M-5 4 Q-6 10 -1 13", 3, "#ffffff"), s)


def sun(x: float, y: float, r: float = 44) -> str:
    rays = "".join(
        line(f"M{x + (r + 14) * math.cos(math.radians(a)):.1f} {y + (r + 14) * math.sin(math.radians(a)):.1f} "
             f"L{x + (r + 34) * math.cos(math.radians(a)):.1f} {y + (r + 34) * math.sin(math.radians(a)):.1f}", 9, "#ffb74d")
        for a in range(0, 360, 45)
    )
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffb74d" stroke="{OL}" stroke-width="7"/>' + line(
        f"M{x - r * 0.6:g} {y - r * 0.1:g} A{r * 0.62:g} {r * 0.62:g} 0 0 1 {x - r * 0.1:g} {y - r * 0.6:g}", 7, "#ffc774")


def magnifier(hx: float, hy: float) -> str:
    cx, cy, r = hx + 150, hy - 160, 92
    ang = math.atan2(cy - hy, cx - hx)
    ex, ey = cx - (r + 10) * math.cos(ang), cy - (r + 10) * math.sin(ang)
    return (
        line(f"M{hx:g} {hy:g} L{ex:g} {ey:g}", 40)
        + line(f"M{hx:g} {hy:g} L{ex:g} {ey:g}", 28, "#795548")
        + line(f"M{hx + 4:g} {hy - 10:g} L{(hx + ex) / 2:g} {(hy + ey) / 2 - 10:g}", 6, "#967a70")
        + f'<circle cx="{cx}" cy="{cy}" r="{r + 16}" fill="#9e9e9e" stroke="{OL}" stroke-width="8"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
        + line(f"M{cx - r - 8} {cy} A{r + 8} {r + 8} 0 0 1 {cx} {cy - r - 8}", 6, "#bdbdbd")
        + line(f"M{cx - 56} {cy - 22} A60 60 0 0 1 {cx - 20} {cy - 58}", 9, "#4fc3f7")
        + line(f"M{cx - 60} {cy + 6} L{cx - 60} {cy + 10}", 9, "#4fc3f7")
    )


def helmet() -> str:
    """Hard hat sitting aslant on the left of the rim (local coordinates, §11.2 rule 4)."""
    return (
        '<g transform="translate(372 520) rotate(-16)">'
        f'<path d="M-120 18 Q-118 -100 0 -104 Q118 -100 120 18 Z" fill="#ffb74d" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>'
        '<path d="M40 -98 Q112 -80 118 14 L76 14 Q74 -50 40 -98 Z" fill="#d69a41"/>'
        '<path d="M-24 -104 L-20 14 L22 14 L24 -104 Z" fill="#ffc774"/>'
        f'<path d="M-24 -104 L-20 14 M24 -104 L22 14" stroke="{OL}" stroke-width="5" fill="none"/>'
        + line("M-92 -30 Q-80 -74 -44 -92", 8, "#ffc774")
        + f'<rect x="-150" y="10" width="300" height="30" rx="15" fill="#ffb74d" stroke="{OL}" stroke-width="9"/>'
        '<rect x="-136" y="16" width="120" height="7" rx="3" fill="#ffc774"/>'
        "</g>"
    )


def wrench(x: float, y: float, s: float = 1.0, rot: float = 0, fill: str = "#9e9e9e") -> str:
    d = ("M-12 70 L-12 -30 A34 34 0 1 1 12 -30 L12 70 A12 12 0 0 1 -12 70 Z")
    return (
        f'<g transform="translate({x:g} {y:g}) rotate({rot:g}) scale({s:g})">'
        f'<path d="{d}" fill="{fill}" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M-14 -88 L-14 -60 L14 -60 L14 -88 Z" fill="#ffffff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
        f'<rect x="-14" y="-92" width="28" height="14" fill="#ffffff"/>'
        + line("M-4 -18 L-4 60", 5, "#cbcbcb")
        + "</g>"
    )


# ---------------------------------------------------------------- 3D look for props

DEPTH_DEFS = (
    "<defs>"
    '<linearGradient id="g-prop" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#ffffff" stop-opacity="0.34"/>'
    '<stop offset="0.42" stop-color="#ffffff" stop-opacity="0"/>'
    '<stop offset="0.62" stop-color="#000000" stop-opacity="0"/>'
    '<stop offset="1" stop-color="#000000" stop-opacity="0.3"/>'
    "</linearGradient>"
    '<radialGradient id="g-ground">'
    f'<stop offset="0" stop-color="{OL}" stop-opacity="0.3"/>'
    f'<stop offset="0.6" stop-color="{OL}" stop-opacity="0.12"/>'
    f'<stop offset="1" stop-color="{OL}" stop-opacity="0"/>'
    "</radialGradient>"
    "</defs>"
)
_FILLED = re.compile(r'<(path|circle|ellipse|rect|polygon)\b([^>]*?)\bfill="#[0-9a-fA-F]{3,6}"([^>]*?)/>')
_STROKE_ATTRS = re.compile(r'\s+stroke(-[a-z]+)?="[^"]*"')


def with_depth(fragment: str) -> str:
    """Lay the g-prop light/shade over every filled shape, right after it (needs DEPTH_DEFS)."""
    def overlay(m: re.Match) -> str:
        attrs = _STROKE_ATTRS.sub("", m[2] + m[3])
        return f'{m[0]}<{m[1]}{attrs} fill="url(#g-prop)"/>'
    return _FILLED.sub(overlay, fragment)


def ground(cx: float, rx: float, y: float = BASELINE) -> str:
    """Soft contact shadow under a standing prop (needs DEPTH_DEFS)."""
    return f'<ellipse cx="{cx:g}" cy="{y + 2:g}" rx="{rx:g}" ry="{rx * 0.08 + 6:g}" fill="url(#g-ground)"/>'


# ---------------------------------------------------------------- document


KAMI_START, KAMI_END = "<!-- KAMI -->", "<!-- /KAMI -->"
_KAMI_BLOCK = re.compile(f"({re.escape(KAMI_START)}.*?{re.escape(KAMI_END)})", re.S)


def lit(body: str) -> str:
    """The prop light over every filled shape outside the KAMI blocks (which carry their own)."""
    return "".join(part if part.startswith(KAMI_START) else with_depth(part) for part in _KAMI_BLOCK.split(body))


def document(title: str, body: str, source: str, w: int = W, h: int = H) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f"<!-- {title}, generated by scripts/kami/{source} -->\n"
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
        f"<title>{title}</title>\n{DEPTH_DEFS}{lit(body)}\n</svg>\n"
    )


def write_all(
    scenes: dict, out_dir: Path, name: str, title: str, source: str, only: list[str] | None,
    w: int = W, h: int = H,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for key in only or list(scenes):
        dst = out_dir / name.format(key)
        dst.write_text(document(title.format(key), scenes[key](), source, w, h), encoding="utf-8")
        print(dst.relative_to(ROOT) if dst.is_relative_to(ROOT) else dst)
