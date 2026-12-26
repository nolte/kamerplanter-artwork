"""Compose the README banners of the Kamerplanter repositories, one scene per repository.

kamerplanter-artwork  – KAMI in a sun hat paints the landscape at an easel outdoors
kamerplanter-android  – KAMI holds a USB microscope to a leaf; the phone shows the mite, uploads it
kamerplanter-ha       – KAMI with a moisture sensor in a smart home; a wall tablet shows the cards
kamerplanter-goose    – KAMI in a chef's hat asks, a goose with the recipe book answers, fed by
                        Kamerplanter and the house over two cables
kamerplanter          – from seed to harvest: seed, seedling, plant, flower; KAMI waters, a basket fills
kamerplanter-appliance – KAMI stands on a mini PC with a boot stick; containers come up, a monitor
                        shows the heartbeat, an update ring turns
kamerplanter-infrastructure – KAMI in a hard hat with a wrench builds from a blueprint: the appliance
                        lands on a server rack, in a cloud and on a mini PC

Each repository also gets a square tile (560x560): KAMI and the one prop that stands for it, in the
card colours of its banner. The tiles illustrate the ecosystem table (ecosystem.md), which every
Kamerplanter README embeds.

Wide format (1600x560) on a rounded card, so a banner reads on light and dark README themes. Same
builder and 3D look as the illustration series (compose.py), no lettering: the README heading
carries the name. Gently animated with CSS inside the SVG (works where GitHub shows the README
image). Viewers asking for reduced motion get the still image; renderers without CSS animation
(cairosvg) draw the first frame.

    uv run python scripts/kami/banner.py [--only kamerplanter-ha,kamerplanter-goose] [--social] [--out-dir DIR]
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from compose import (
    BASELINE,
    DEPTH_DEFS,
    OL,
    ROOT,
    Arm,
    Placement,
    REST_L,
    REST_R,
    g,
    ground,
    helmet,
    kami,
    line,
    lit,
    outlined,
    plant_leaf,
    pose,
    question_mark,
    sparkle,
    sun,
    water_drop,
    wrench,
)
from devops import GREEN, INDIGO, ORANGE, container, monitor
from features import CURIOUS, HIP_L, WAVE_UP_R, basket, book, checklist, database, mini_pot, watering_can

W, H = 1600, 560
FLOOR = 486  # scene y where everything stands
OUT_DIR = ROOT / "exports/banner"

# Card colours per repository: gradient top and bottom, floor band, floor edge.
CARDS = {
    "kamerplanter-artwork": ("#81d4fa", "#e1f5fe", "#9ccc65", "#8bc34a"),
    "kamerplanter-android": ("#e0f2f1", "#b2dfdb", "#80cbc4", "#4db6ac"),
    "kamerplanter-ha": ("#e3f2fd", "#bbdefb", "#bcaaa4", "#a1887f"),
    "kamerplanter-goose": ("#fff8e1", "#ffe0b2", "#ffcc80", "#ffb74d"),
    "kamerplanter": ("#f1f8e9", "#dcedc8", "#a5d6a7", "#81c784"),
    "kamerplanter-appliance": ("#ede7f6", "#d1c4e9", "#b39ddb", "#9575cd"),
    "kamerplanter-infrastructure": ("#eceff1", "#cfd8dc", "#b0bec5", "#90a4ae"),
}

WOOD, WOOD_DARK, WOOD_LIGHT = "#a1887f", "#795548", "#bcaaa4"
PAINTS = ["#66bb6a", "#ffa726", "#5c6bc0", "#ef5350", "#ffee58", "#4fc3f7"]

STYLE = """<style>
.rock{animation:rock 4s ease-in-out infinite alternate}
@keyframes rock{from{transform:rotate(-1.4deg)}to{transform:rotate(1.4deg)}}
.blink{transform-box:fill-box;transform-origin:center;animation:blink 5s infinite}
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
.stroke path{stroke-dasharray:1;animation:paint 4s ease-in-out infinite}
@keyframes paint{0%{stroke-dashoffset:1}45%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}
.drift{animation:drift 9s ease-in-out infinite alternate}
@keyframes drift{from{transform:translateX(-40px)}to{transform:translateX(40px)}}
.spin{transform-box:fill-box;transform-origin:center;animation:spin 24s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.flap{transform-box:fill-box;transform-origin:center;animation:flap .35s ease-in-out infinite alternate}
@keyframes flap{to{transform:scaleX(.25)}}
.flutter{animation:flutter 5s ease-in-out infinite alternate}
@keyframes flutter{0%{transform:translate(0,0)}50%{transform:translate(-30px,-24px)}100%{transform:translate(-60px,6px)}}
.glow{animation:glow 1.6s ease-in-out infinite alternate}
@keyframes glow{from{opacity:.35}to{opacity:1}}
.flash{animation:flash 4s infinite}
@keyframes flash{0%,88%,100%{opacity:0}91%{opacity:.85}}
.scan{animation:scan 4s linear infinite}
@keyframes scan{from{transform:translateY(0)}to{transform:translateY(300px)}}
.flow path{stroke-dasharray:2 22;animation:flow 1.2s linear infinite}
@keyframes flow{to{stroke-dashoffset:-24}}
.pulse{animation:pulse 1.8s ease-out infinite}
@keyframes pulse{0%,100%{opacity:.15}40%{opacity:1}}
.crawl{animation:crawl 3s ease-in-out infinite alternate}
@keyframes crawl{from{transform:translate(-14px,6px)}to{transform:translate(14px,-8px)}}
.grow{transform-box:fill-box;transform-origin:0 50%;animation:grow 5s ease-in-out infinite}
@keyframes grow{0%{transform:scaleX(.2)}70%,100%{transform:scaleX(1)}}
.level{transform-box:fill-box;transform-origin:50% 100%;animation:level 6s ease-in-out infinite alternate}
@keyframes level{from{transform:scaleY(.45)}to{transform:scaleY(1)}}
.bob{animation:bob 2.4s ease-in-out infinite alternate}
@keyframes bob{from{transform:rotate(-4deg)}to{transform:rotate(5deg)}}
.ask,.answer{transform-box:fill-box;transform-origin:50% 100%;animation:ask 6s ease-in-out infinite}
.answer{animation-name:answer}
@keyframes ask{0%{opacity:0;transform:scale(.6)}8%,42%{opacity:1;transform:scale(1)}50%,100%{opacity:0;transform:scale(.6)}}
@keyframes answer{0%,46%{opacity:0;transform:scale(.6)}54%,90%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.6)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""


def anim(cls: str, fragment: str, origin: tuple[float, float] | None = None, delay: float = 0) -> str:
    """Wrap a fragment in an animated group; `origin` in scene px, `delay` shifts the cycle."""
    style = []
    if origin:
        style.append(f"transform-origin:{origin[0]:g}px {origin[1]:g}px")
    if delay:
        style.append(f"animation-delay:{-delay:g}s")
    attr = f' style="{";".join(style)}"' if style else ""
    return f'<g class="{cls}"{attr}>{fragment}</g>'


def blinking(kami_svg: str) -> str:
    """Wrap the eyes of the face (everything before the mouth) in the blink group."""
    start = kami_svg.index("<!-- FACE -->") + len("<!-- FACE -->")
    mouth = kami_svg.index("<path", start)
    return kami_svg[:start] + anim("blink", kami_svg[start:mouth]) + kami_svg[mouth:]


# ---------------------------------------------------------------- props


def brush(length: float, tip: str) -> str:
    """Paint brush from the origin along +x: handle, ferrule, bristles dipped in `tip`."""
    return (
        outlined(f"M0 -7 L{length} -5 L{length} 5 L0 7 Q-8 0 0 -7 Z", "#ef5350", 5)
        + line(f"M4 -2 L{length - 6} -1", 3, "#f48fb1")
        + outlined(f"M{length} -8 L{length + 26} -9 L{length + 26} 9 L{length} 8 Z", "#bdbdbd", 5)
        + outlined(f"M{length + 26} -9 Q{length + 50} -10 {length + 66} 0 Q{length + 50} 10 {length + 26} 9 Z", tip, 5)
    )


def brush_tip(place: Placement, hand: tuple[float, float], length: float, s: float, rot: float) -> tuple[float, float]:
    """Scene position of the bristle tip of brush(length) held at `hand` (local), scaled and rotated."""
    reach = (length + 66) * s
    a = math.radians(rot)
    return place.to_scene((hand[0] + reach * math.cos(a), hand[1] + reach * math.sin(a)))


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


def sun_hat() -> str:
    """Straw hat sitting aslant on the left of the rim (local KAMI coordinates, like helmet())."""
    return (
        '<g transform="translate(372 520) rotate(-14)">'
        f'<ellipse cx="0" cy="14" rx="178" ry="36" fill="#ffe082" stroke="{OL}" stroke-width="9"/>'
        + line("M-140 18 Q0 40 140 18", 5, "#ffca28")
        + f'<path d="M-96 16 Q-96 -96 0 -98 Q96 -96 96 16 Z" fill="#ffd54f" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>'
        + f'<path d="M-96 -18 L96 -18 L96 10 L-96 10 Z" fill="#66bb6a" stroke="{OL}" stroke-width="6"/>'
        + line("M-60 -60 Q-40 -84 -6 -88", 8, "#ffecb3")
        + g(86, -8, plant_leaf(56), rot=60)
        + "</g>"
    )


def landscape(x0: float, y0: float, w: float, h: float) -> str:
    """What KAMI has painted so far: the sky, the sun and the hills in front of it."""
    hill = f"M{x0} {y0 + h * 0.72} Q{x0 + w * 0.3} {y0 + h * 0.55} {x0 + w * 0.6} {y0 + h * 0.68} T{x0 + w} {y0 + h * 0.62} L{x0 + w} {y0 + h} L{x0} {y0 + h} Z"
    return (
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#81d4fa"/>'
        + "".join(line(f"M{x0 + w * fx:g} {y0 + h * fy:g} q14 -8 28 0 t28 0", 4, "#e1f5fe") for fx, fy in [(0.1, 0.18), (0.2, 0.3), (0.62, 0.14)])
        + f'<circle cx="{x0 + w * 0.82:g}" cy="{y0 + h * 0.22:g}" r="{min(w, h) * 0.12:g}" fill="#ffee58" stroke="#ffb74d" stroke-width="6"/>'
        + f'<path d="{hill}" fill="#aed581"/>'
        + f'<rect x="{x0:g}" y="{y0:g}" width="{w:g}" height="{h:g}" fill="none" stroke="{OL}" stroke-width="4"/>'
    )


def easel(x0: float, y0: float, w: float, h: float, art: str) -> str:
    """A-frame easel with the canvas (x0, y0, w, h) resting on its ledge, `art` painted on it."""
    mx, top = x0 + w / 2, y0 - 40
    legs = "".join(
        line(f"M{mx} {top + 20} L{x} {FLOOR}", 24) + line(f"M{mx} {top + 20} L{x} {FLOOR}", 13, c)
        for x, c in [(mx, WOOD_DARK), (x0 + 10, WOOD), (x0 + w - 10, WOOD)]
    )
    ly = y0 + h
    return (
        ground(mx, w * 0.62, FLOOR) + legs
        + outlined(f"M{x0 - 26} {ly - 4} L{x0 + w + 26} {ly - 4} L{x0 + w + 26} {ly + 20} L{x0 - 26} {ly + 20} Z", WOOD, 6)
        + outlined(f"M{x0 - 12} {y0 - 12} L{x0 + w + 12} {y0 - 12} L{x0 + w + 12} {y0 + h + 6} L{x0 - 12} {y0 + h + 6} Z", "#eeeeee", 7)
        + outlined(f"M{x0} {y0} L{x0 + w} {y0} L{x0 + w} {y0 + h} L{x0} {y0 + h} Z", "#ffffff", 5)
        + art
        + outlined(f"M{mx - 34} {top} L{mx + 34} {top} L{mx + 34} {y0 + 4} L{mx - 34} {y0 + 4} Z", WOOD, 6)
    )


def cloud(x: float, y: float, s: float = 1.0) -> str:
    puffs = [(-60, 10, 34), (-20, -14, 44), (30, -6, 40), (66, 12, 30), (0, 16, 36)]
    back = "".join(f'<circle cx="{dx}" cy="{dy}" r="{r + 6}" fill="{OL}"/>' for dx, dy, r in puffs)
    front = "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#ffffff"/>' for dx, dy, r in puffs)
    return g(x, y, back + front + line("M-40 -18 Q-24 -40 0 -36", 6, "#e3f2fd"), s)


def butterfly(x: float, y: float) -> str:
    wing = outlined("M0 0 C30 -36 56 -18 40 6 C56 24 26 40 0 8 Z", "#ffa726", 4) + '<circle cx="30" cy="-6" r="6" fill="#fff3e0"/>'
    wings = g(0, 0, wing) + f'<g transform="scale(-1 1)">{wing}</g>'
    return g(x, y, anim("flap", wings) + line("M0 -14 L0 18", 7) + line("M0 -14 Q-6 -30 -12 -34 M0 -14 Q6 -30 12 -34", 3))


def vegetable_bed() -> str:
    leaves_ = [(1170, 70, -30), (1185, 80, 20), (1270, 90, -18), (1290, 100, 26), (1380, 96, -24), (1400, 86, 30), (1480, 70, -20), (1495, 74, 24)]
    return (
        ground(1330, 230, FLOOR)
        + outlined(f"M1110 {FLOOR} Q1330 {FLOOR - 50} 1550 {FLOOR} Z", "#795548", 6)
        + "".join(g(x, FLOOR - 26 + abs(x - 1330) / 12, plant_leaf(ln), rot=r) for x, ln, r in leaves_)
        + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#ef5350" stroke="{OL}" stroke-width="4"/>' for x, y in [(1280, 380), (1395, 374)])
    )


# ---------------------------------------------------------------- scene


def card(top: str, bottom: str, inner: str, floor: str, edge: str, w: int = W, rx: int = 36) -> str:
    """Background card `w` wide with corner radius `rx`: vertical gradient, `inner` (scenery), a floor band (not lit)."""
    d = f"M0 {FLOOR - 6} Q{w / 4:g} {FLOOR - 22} {w / 2:g} {FLOOR - 8} T{w} {FLOOR - 14}"
    return (
        "<defs>"
        f'<linearGradient id="g-card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>'
        f'<clipPath id="c-card"><rect width="{w}" height="{H}" rx="{rx}"/></clipPath>'
        "</defs>"
        f'<g clip-path="url(#c-card)"><rect width="{w}" height="{H}" fill="url(#g-card)"/>{inner}'
        f'<path d="{d} L{w} 560 L0 560 Z" fill="{floor}"/><path d="{d}" fill="none" stroke="{edge}" stroke-width="6"/></g>'
    )


def card_for(name: str, inner: str = "", w: int = W, rx: int = 36) -> str:
    """The card of repository `name` in its colours, `w` wide."""
    top, bottom, floor, edge = CARDS[name]
    return card(top, bottom, inner, floor, edge, w, rx)


def background() -> str:
    """Sky with drifting clouds, two hills with a fence, and the meadow."""
    sky = anim("drift", cloud(300, 90, 0.9)) + anim("drift", cloud(1080, 70, 0.7), delay=4) + anim("drift", cloud(700, 50, 0.5), delay=2)
    hills = (
        '<path d="M0 330 Q300 250 640 300 T1600 270 L1600 560 L0 560 Z" fill="#c5e1a5"/>'
        + '<path d="M0 400 Q420 340 900 390 T1600 360 L1600 560 L0 560 Z" fill="#aed581"/>'
        + "".join(line(f"M{x} {y} L{x} {y + 40}", 6, "#8d6e63") for x, y in [(1060, 296), (1130, 292), (1200, 288), (1270, 284)])
        + line("M1050 306 L1280 294 M1050 322 L1280 310", 4, "#8d6e63")
    )
    return card_for("kamerplanter-artwork", sky + hills)


def scene() -> str:
    place = Placement(440, 0.5, baseline=FLOOR)
    hand_r = (900, 620)
    left = Arm((270, 760), (200, 740), (180, 700))
    right = Arm((780, 700), (860, 650), hand_r)
    extra = g(84, 700, palette(), 1.0, -12) + g(*hand_r, brush(200, "#ffee58"), 1.3, -38) + sun_hat()
    tx, ty = brush_tip(place, hand_r, 200, 1.3, -38)
    dab = line(f"M{tx - 4:.0f} {ty + 4:.0f} q12 -14 30 -10 t26 -6", 7, "#ffee58").replace("<path ", '<path pathLength="1" ')
    k = blinking(kami("happy", left, right, pose("entspannt"), place, extra=extra))
    return (
        anim("spin", sun(1480, 90, 40)) + easel(745, 140, 250, 180, landscape(759, 154, 222, 152)) + anim("stroke", dab)
        + vegetable_bed() + anim("rock", k, (440, FLOOR)) + anim("flutter", butterfly(1420, 250))
    )


# ---------------------------------------------------------------- kamerplanter-android


def microscope() -> str:
    """Pen-type USB microscope along +x from the hand (local units): grip, body, lens with LED ring."""
    return (
        outlined("M-40 -16 L40 -18 L40 18 L-40 16 Q-52 0 -40 -16 Z", "#455a64", 6)
        + outlined("M40 -22 L130 -24 L130 24 L40 22 Z", "#eceff1", 6)
        + line("M50 -10 L122 -12", 5, "#ffffff")
        + outlined("M130 -24 L158 -16 L158 16 L130 24 Z", "#90a4ae", 6)
        + anim("glow", '<circle cx="164" cy="0" r="14" fill="#fff59d"/>')
    )


def mite(x: float, y: float, s: float = 1.0) -> str:
    legs = "".join(line(f"M{dx} {dy} l{lx} {ly}", 5) for dx, dy, lx, ly in
                   [(-14, -8, -20, -14), (-16, 4, -24, 0), (-12, 14, -18, 14), (14, -8, 20, -14), (16, 4, 24, 0), (12, 14, 18, 14)])
    body = (
        f'<ellipse cx="0" cy="4" rx="20" ry="24" fill="#e53935" stroke="{OL}" stroke-width="5"/>'
        + '<circle cx="-7" cy="-2" r="4" fill="#1b5e20"/><circle cx="7" cy="10" r="4" fill="#1b5e20"/>'
        + line("M-8 -8 Q-10 2 -6 12", 4, "#ef9a9a")
    )
    return g(x, y, legs + body, s)


def phone(x0: float, y0: float, w: float, h: float) -> str:
    """Phone on a small stand; the screen shows the magnified leaf with a mite, a scan line and a flash."""
    sx0, sy0, sw, sh = x0 + 16, y0 + 40, w - 32, h - 90
    veins = "".join(line(d, 10, "#9ccc65") for d in [
        f"M{sx0 - 20} {sy0 + sh * 0.8} Q{sx0 + sw * 0.4} {sy0 + sh * 0.5} {sx0 + sw + 20} {sy0 + sh * 0.1}",
        f"M{sx0 + sw * 0.3} {sy0 + sh * 0.62} Q{sx0 + sw * 0.25} {sy0 + sh * 0.3} {sx0 + sw * 0.05} {sy0 + sh * 0.12}",
        f"M{sx0 + sw * 0.62} {sy0 + sh * 0.42} Q{sx0 + sw * 0.8} {sy0 + sh * 0.7} {sx0 + sw * 0.95} {sy0 + sh * 0.9}",
    ])
    cells = "".join(f'<circle cx="{sx0 + sw * fx:g}" cy="{sy0 + sh * fy:g}" r="{r}" fill="#dcedc8"/>' for fx, fy, r in
                    [(0.15, 0.4, 9), (0.8, 0.3, 7), (0.7, 0.62, 10), (0.25, 0.85, 8), (0.55, 0.15, 6)])
    k, cx, cy = 34, sx0 + sw / 2, sy0 + sh * 0.45
    corners = "".join(line(d, 6, "#ffffff") for d in [
        f"M{cx - 70} {cy - 70 + k} L{cx - 70} {cy - 70} L{cx - 70 + k} {cy - 70}", f"M{cx + 70 - k} {cy - 70} L{cx + 70} {cy - 70} L{cx + 70} {cy - 70 + k}",
        f"M{cx - 70} {cy + 70 - k} L{cx - 70} {cy + 70} L{cx - 70 + k} {cy + 70}", f"M{cx + 70 - k} {cy + 70} L{cx + 70} {cy + 70} L{cx + 70} {cy + 70 - k}",
    ])
    screen = (
        f'<defs><clipPath id="c-screen"><rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" rx="10"/></clipPath></defs>'
        f'<g clip-path="url(#c-screen)"><rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" fill="#c5e1a5"/>{veins}{cells}'
        + anim("crawl", mite(cx, cy, 1.4)) + corners
        + anim("scan", f'<rect x="{sx0}" y="{sy0 - 6}" width="{sw}" height="8" fill="#ffffff" opacity=".6"/>')
        + f'<g class="flash" opacity="0"><rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" fill="#ffffff"/></g>'
        + "</g>"
        + f'<rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" rx="10" fill="none" stroke="{OL}" stroke-width="5"/>'
    )
    mx = x0 + w / 2
    return (
        ground(mx, 130, FLOOR)
        + outlined(f"M{mx - 70} {FLOOR} L{mx - 40} {y0 + h - 20} L{mx + 40} {y0 + h - 20} L{mx + 70} {FLOOR} Z", "#78909c", 6)
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="34" fill="#37474f" stroke="{OL}" stroke-width="8"/>'
        + line(f"M{x0 + 22} {y0 + 30} L{x0 + 22} {y0 + h - 60}", 5, "#546e7a")
        + f'<rect x="{mx - 30}" y="{y0 + 14}" width="60" height="10" rx="5" fill="#263238"/>'
        + screen
        + f'<circle cx="{mx}" cy="{y0 + h - 26}" r="15" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
    )


def android_background() -> str:
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#ffffff" opacity=".7"/>' for x in range(60, 1600, 120) for y in (60, 180, 300))
    return card_for("kamerplanter-android", dots)


def android_scene() -> str:
    place = Placement(620, 0.5, baseline=FLOOR)
    hand = (97, 561)
    left = Arm((250, 700), (160, 620), hand)
    k = blinking(kami("curious", left, REST_R, CURIOUS, place, extra=g(*hand, microscope(), 1.0, 200)))
    tail = place.to_scene((hand[0] + 40, hand[1] + 14))
    cable = f"M{tail[0]:.0f} {tail[1]:.0f} C{tail[0] + 40:.0f} {tail[1] + 120:.0f} 520 {FLOOR - 4} 640 {FLOOR - 4} L1000 {FLOOR - 4} Q1030 {FLOOR - 4} 1030 {FLOOR - 30}"
    upload = "M1172 120 Q1270 30 1360 110"
    kp_cloud = (
        cloud(1420, 140, 1.1) + g(1410, 175, plant_leaf(58), rot=24)
        + f'<circle cx="1476" cy="176" r="22" fill="#66bb6a" stroke="{OL}" stroke-width="5"/>'
        + line("M1466 176 L1474 184 L1488 168", 6, "#ffffff")
    )
    return (
        mini_pot(200, FLOOR, 1.25, "bushy")
        + line(cable, 14) + line(cable, 7, "#90a4ae")
        + phone(900, 60, 260, 400)
        + line(upload, 12, "#ffffff") + anim("flow", line(upload, 12, "#26a69a"))
        + kp_cloud + mini_pot(1440, FLOOR, 0.8, "seedling")
        + anim("rock", k, (620, FLOOR))
        + sparkle(330, 120, 14, "#26a69a")
    )


# ---------------------------------------------------------------- kamerplanter-ha


def moisture_sensor() -> str:
    """Soil sensor stuck into KAMI's soil, sending (local KAMI coordinates)."""
    waves = "".join(
        anim("pulse", f'<path d="M{600 - r} {372 - r * 0.2} A{r} {r} 0 0 1 {600 + r} {372 - r * 0.2}" fill="none" stroke="#1e88e5" stroke-width="12" stroke-linecap="round"/>', delay=i * 0.3)
        for i, r in enumerate((36, 62, 88))
    )
    return (
        line("M620 600 L620 430", 18) + line("M620 600 L620 430", 9, "#b0bec5")
        + outlined("M576 380 L664 380 L664 440 L576 440 Z", "#eceff1", 7)
        + anim("glow", '<circle cx="600" cy="410" r="11" fill="#66bb6a"/>')
        + line("M622 400 L648 400 M622 420 L644 420", 5, "#90a4ae")
        + g(-20, 0, waves)
    )


def tablet(x0: float, y0: float, w: float, h: float) -> str:
    """Wall dashboard: a plant card (phase bar), a tank card (level) and a care card (done)."""
    sx0, sy0 = x0 + 16, y0 + 16
    cw, ch, gap = (w - 32 - 4 * 12) / 3, h - 32 - 24, 12
    xs = [sx0 + gap + i * (cw + gap) for i in range(3)]
    cy0 = sy0 + 12
    cards = "".join(f'<rect x="{x:g}" y="{cy0}" width="{cw:g}" height="{ch}" rx="10" fill="#ffffff" stroke="{OL}" stroke-width="4"/>' for x in xs)
    plant = (
        g(xs[0] + cw / 2, cy0 + 120, plant_leaf(80), rot=18)
        + f'<rect x="{xs[0] + 14:g}" y="{cy0 + ch - 34}" width="{cw - 28:g}" height="14" rx="7" fill="#e0e0e0"/>'
        + anim("grow", f'<rect x="{xs[0] + 14:g}" y="{cy0 + ch - 34}" width="{cw - 28:g}" height="14" rx="7" fill="#66bb6a"/>')
    )
    tx, tw, th = xs[1] + cw / 2 - 26, 52, ch - 50
    tank = (
        f'<rect x="{tx:g}" y="{cy0 + 26}" width="{tw}" height="{th}" rx="10" fill="#e3f2fd" stroke="{OL}" stroke-width="5"/>'
        + anim("level", f'<rect x="{tx + 6:g}" y="{cy0 + 40}" width="{tw - 12}" height="{th - 20}" rx="6" fill="#4fc3f7"/>')
        + line(f"M{tx + tw + 8:g} {cy0 + 50} l12 0 M{tx + tw + 8:g} {cy0 + 90} l12 0 M{tx + tw + 8:g} {cy0 + 130} l12 0", 4, "#90a4ae")
    )
    care = (
        water_drop(xs[2] + cw / 2, cy0 + 70, 1.6)
        + f'<circle cx="{xs[2] + cw / 2:g}" cy="{cy0 + ch - 44}" r="24" fill="#66bb6a" stroke="{OL}" stroke-width="5"/>'
        + line(f"M{xs[2] + cw / 2 - 11:g} {cy0 + ch - 44} l8 9 l15 -17", 6, "#ffffff")
    )
    return (
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="22" fill="#37474f" stroke="{OL}" stroke-width="8"/>'
        + f'<rect x="{sx0}" y="{sy0}" width="{w - 32}" height="{h - 32}" rx="10" fill="#eceff1"/>'
        + cards + plant + tank + care
    )


def ha_background() -> str:
    house = (
        '<path d="M560 560 L560 196 L1030 36 L1500 196 L1500 560 Z" fill="#ffffff" opacity=".75"/>'
        + line("M520 210 L1030 36 L1540 210", 18, "#90caf9")
        + '<rect x="640" y="150" width="120" height="150" rx="10" fill="#e3f2fd" stroke="#90caf9" stroke-width="10"/>'
        + line("M700 150 L700 300 M640 225 L760 225", 8, "#90caf9")
    )
    return card_for("kamerplanter-ha", house)


def ha_scene() -> str:
    place = Placement(840, 0.5, baseline=FLOOR)
    right = Arm((780, 700), (860, 620), (900, 560))
    k = blinking(kami("happy", REST_L, right, pose("aufrecht"), place, extra=moisture_sensor()))
    sx, sy = place.to_scene((580, 300))
    flow = f"M{sx:.0f} {sy:.0f} Q{(sx + 1060) / 2:.0f} {sy - 70:.0f} 1060 {sy + 10:.0f}"
    reservoir = (
        ground(1360, 110, FLOOR)
        + outlined(f"M1270 {FLOOR - 120} L1450 {FLOOR - 120} L1450 {FLOOR} L1270 {FLOOR} Z", "#e3f2fd", 7)
        + f'<rect x="1280" y="{FLOOR - 74}" width="160" height="66" fill="#4fc3f7"/>'
        + line(f"M1290 {FLOOR - 110} L1290 {FLOOR - 14}", 6, "#ffffff")
        + outlined(f"M1258 {FLOOR - 136} L1462 {FLOOR - 136} L1462 {FLOOR - 118} L1258 {FLOOR - 118} Z", "#1e88e5", 6)
    )
    return (
        mini_pot(170, FLOOR, 1.0, "flower") + mini_pot(350, FLOOR, 0.8, "seedling")
        + tablet(1060, 130, 380, 210) + reservoir
        + line(flow, 12, "#ffffff") + anim("flow", line(flow, 12, "#1e88e5"))
        + anim("rock", k, (840, FLOOR))
        + sparkle(1500, 100, 16, "#1e88e5")
    )


# ---------------------------------------------------------------- kamerplanter-goose


def chef_hat() -> str:
    """Chef's hat sitting aslant on the left of the rim (local KAMI coordinates, like helmet())."""
    puffs = [(-62, -56, 50), (0, -92, 62), (62, -56, 50)]
    return (
        '<g transform="translate(380 520) rotate(-14)">'
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r + 9}" fill="{OL}"/>' for x, y, r in puffs)
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fafafa"/>' for x, y, r in puffs)
        + line("M-70 -96 Q-50 -130 -10 -136", 10, "#ffffff")
        + outlined("M-96 -30 L96 -30 L92 22 L-92 22 Z", "#fafafa", 9)
        + line("M-40 -24 L-40 16 M0 -24 L0 16 M40 -24 L40 16", 5, "#e0e0e0")
        + "</g>"
    )


def goose() -> str:
    """A friendly goose facing right (scene coordinates); neck and head bob."""
    neck = "M742 386 C772 330 760 280 786 232"
    head = (
        line(neck, 52) + line(neck, 38, "#fafafa")
        + f'<circle cx="790" cy="214" r="42" fill="#fafafa" stroke="{OL}" stroke-width="7"/>'
        + outlined("M824 200 L872 216 L826 234 Z", "#ffa726", 6)
        + '<circle cx="804" cy="202" r="8" fill="#000000"/><circle cx="801" cy="199" r="3" fill="#ffffff"/>'
        + '<ellipse cx="796" cy="232" rx="10" ry="6" fill="#f8bbd0"/>'
    )
    legs = "".join(line(f"M{x} 458 L{x + dx} {FLOOR - 4}", 12) + line(f"M{x} 458 L{x + dx} {FLOOR - 4}", 6, "#ffa726")
                   + outlined(f"M{x + dx - 16} {FLOOR} L{x + dx + 22} {FLOOR} L{x + dx} {FLOOR - 12} Z", "#ffa726", 4)
                   for x, dx in [(660, -6), (710, 6)])
    return (
        ground(690, 120, FLOOR) + legs
        + outlined("M612 380 L560 346 L590 418 Z", "#fafafa", 7)
        + f'<ellipse cx="686" cy="408" rx="104" ry="62" fill="#fafafa" stroke="{OL}" stroke-width="7"/>'
        + '<path d="M600 420 Q686 480 780 420 Q760 460 686 466 Q620 462 600 420 Z" fill="#eeeeee"/>'
        + outlined("M620 384 Q690 356 744 398 Q708 436 640 428 Z", "#e0e0e0", 6)
        + book(690, 478, 0.42, "leaf")
        + anim("bob", head, (742, 386))
    )


def bubble(x: float, y: float, content: str, tail: tuple[float, float, float, float]) -> str:
    """Speech bubble centred on (x, y); `tail` = (start x, end x) on the bottom edge and the tip."""
    a, b, tx, ty = tail
    d = (f"M{x - 64} {y - 46} Q{x - 64} {y - 60} {x - 50} {y - 60} L{x + 50} {y - 60} Q{x + 64} {y - 60} {x + 64} {y - 46} "
         f"L{x + 64} {y + 30} Q{x + 64} {y + 44} {x + 50} {y + 44} L{a} {y + 44} L{tx} {ty} L{b} {y + 44} "
         f"L{x - 50} {y + 44} Q{x - 64} {y + 44} {x - 64} {y + 30} Z")
    return outlined(d, "#ffffff", 7) + content


def mini_house(cx: float) -> str:
    """Small house with a sensor signal: the Home Assistant side of the data."""
    waves = "".join(
        anim("pulse", f'<path d="M{cx - r} {FLOOR - 170 - r * 0.2} A{r} {r} 0 0 1 {cx + r} {FLOOR - 170 - r * 0.2}" fill="none" stroke="#1e88e5" stroke-width="8" stroke-linecap="round"/>', delay=i * 0.3)
        for i, r in enumerate((20, 36, 52))
    )
    return (
        ground(cx, 80, FLOOR)
        + outlined(f"M{cx - 60} {FLOOR} L{cx - 60} {FLOOR - 90} L{cx + 60} {FLOOR - 90} L{cx + 60} {FLOOR} Z", "#e3f2fd", 7)
        + outlined(f"M{cx - 80} {FLOOR - 86} L{cx} {FLOOR - 150} L{cx + 80} {FLOOR - 86} Z", "#1e88e5", 7)
        + outlined(f"M{cx - 16} {FLOOR} L{cx - 16} {FLOOR - 50} L{cx + 16} {FLOOR - 50} L{cx + 16} {FLOOR} Z", "#8d6e63", 5)
        + f'<rect x="{cx + 24}" y="{FLOOR - 70}" width="24" height="24" fill="#fff59d" stroke="{OL}" stroke-width="4"/>'
        + waves
    )


def goose_background() -> str:
    tiles = "".join(f'<rect x="{x}" y="{y}" width="56" height="56" rx="6" fill="#ffffff" opacity=".45"/>' for x in range(20, 1600, 80) for y in (40, 120))
    return card_for("kamerplanter-goose", tiles)


def goose_scene() -> str:
    place = Placement(1080, 0.5, baseline=FLOOR)
    hand = (860, 700)
    right = Arm((780, 760), (830, 740), hand)
    hx, hy = place.to_scene(hand)
    k = blinking(kami("curious", REST_L, right, CURIOUS, place, extra=chef_hat()))
    db_wire, house_wire = "M236 330 C360 190 540 250 616 440", "M460 452 C520 462 560 468 612 462"
    wire = lambda d, c: line(d, 14) + line(d, 7, c) + anim("flow", line(d, 7, "#ffffff"))  # noqa: E731
    ask = bubble(1500, 92, question_mark(1500, 92, 0.72, "#5c6bc0"), (1470, 1444, 1410, 168))
    answer = bubble(660, 110, water_drop(640, 118, 1.5) + line("M674 114 l10 11 l20 -22", 12) + line("M674 114 l10 11 l20 -22", 6, "#66bb6a"), (700, 674, 740, 190))
    return (
        g(150, FLOOR, database(0, 0), 0.75) + g(150, 300, plant_leaf(50), rot=20)
        + wire(db_wire, "#66bb6a") + mini_house(400) + wire(house_wire, "#1e88e5") + goose()
        + anim("rock", k, (1080, FLOOR)) + checklist(hx, hy)
        + anim("ask", ask) + anim("answer", answer)
        + sparkle(470, 90, 16, "#ffa726")
    )


# ---------------------------------------------------------------- shared by the next three


def at_floor(x: float, inner: str, s: float) -> str:
    """Stand a series prop (drawn around x=0 on the series BASELINE) on the banner floor at `x`."""
    return g(x, FLOOR - BASELINE * s, inner, s)


def dotted(d: str, color: str) -> str:
    """Running dots along `d` on a white track."""
    return line(d, 12, "#ffffff") + anim("flow", line(d, 12, color))


def leaf_badge(x: float, y: float, r: float = 26) -> str:
    """Round badge with a leaf: Kamerplanter runs here."""
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="#fafafa" stroke="{OL}" stroke-width="5"/>' + g(x - 2, y + r * 0.62, plant_leaf(r * 1.3), rot=20)


def mini_pc(cx: float, yb: float, s: float = 1.0) -> str:
    """Mini PC (360x110 at s=1) standing on `yb`: leaf badge, vents, two ports, glowing power button."""
    vents = "".join(line(f"M{x} -78 L{x} -32", 7, "#37474f") for x in range(-56, 20, 16))
    ports = "".join(f'<rect x="{x}" y="-62" width="30" height="14" rx="3" fill="#263238"/>' for x in (40, 80))
    body = (
        f'<rect x="-150" y="-10" width="44" height="12" rx="4" fill="#263238"/><rect x="106" y="-10" width="44" height="12" rx="4" fill="#263238"/>'
        f'<rect x="-180" y="-110" width="360" height="104" rx="18" fill="#546e7a" stroke="{OL}" stroke-width="8"/>'
        + line("M-160 -96 L160 -96", 6, "#78909c")
        + leaf_badge(-118, -56, 26) + vents + ports
        + f'<circle cx="140" cy="-56" r="20" fill="#eceff1" stroke="{OL}" stroke-width="5"/>'
        + anim("glow", '<circle cx="140" cy="-56" r="9" fill="#66bb6a"/>')
    )
    return ground(cx, 190 * s, yb) + g(cx, yb, body, s)


# ---------------------------------------------------------------- kamerplanter


def seed_mound(x: float) -> str:
    """A seed that has just broken through its mound of soil."""
    return (
        ground(x, 76, FLOOR)
        + outlined(f"M{x - 70} {FLOOR} Q{x} {FLOOR - 76} {x + 70} {FLOOR} Z", "#795548", 6)
        + line(f"M{x - 34} {FLOOR - 18} Q{x - 10} {FLOOR - 40} {x + 16} {FLOOR - 36}", 5, "#8d6e63")
        + line(f"M{x} {FLOOR - 40} Q{x - 4} {FLOOR - 58} {x + 2} {FLOOR - 70}", 9) + line(f"M{x} {FLOOR - 40} Q{x - 4} {FLOOR - 58} {x + 2} {FLOOR - 70}", 4, "#43a047")
        + g(x + 2, FLOOR - 68, plant_leaf(30), rot=40)
        + f'<ellipse cx="{x - 6}" cy="{FLOOR - 40}" rx="17" ry="11" fill="#d7a86e" stroke="{OL}" stroke-width="5" transform="rotate(-20 {x - 6} {FLOOR - 40})"/>'
    )


def kamerplanter_background() -> str:
    """A greenhouse arch with its glazing bars behind the scene."""
    arch = lambda x: (1 - (x - 120) / 1360) ** 2 * 230 + 2 * ((x - 120) / 1360) * (1 - (x - 120) / 1360) * -60 + ((x - 120) / 1360) ** 2 * 230  # noqa: E731
    bars = "".join(line(f"M{x} {arch(x):.0f} L{x} 560", 8, "#c5e1a5") for x in range(340, 1400, 230))
    house = (
        '<path d="M120 560 L120 230 Q800 -60 1480 230 L1480 560 Z" fill="#ffffff" opacity=".55"/>'
        + bars + line("M120 560 L120 230 Q800 -60 1480 230 L1480 560", 12, "#c5e1a5") + line("M120 300 L1480 300", 8, "#c5e1a5")
    )
    return card_for("kamerplanter", house)


def kamerplanter_scene() -> str:
    place = Placement(880, 0.5, baseline=FLOOR)
    hand = (880, 470)
    right = Arm((760, 680), (840, 580), hand)
    k = blinking(kami("happy", REST_L, right, pose("entspannt"), place, extra=g(*hand, watering_can(0, 0), 1.6)))
    hx, _ = place.to_scene(hand)
    watered = hx + 180
    growth = "M110 410 Q180 290 250 330 Q330 210 410 270 Q500 110 590 160"
    return (
        anim("spin", sun(1490, 86, 38)) + dotted(growth, "#43a047")
        + seed_mound(110)
        + ground(250, 44, FLOOR) + mini_pot(250, FLOOR, 0.7, "seedling")
        + ground(410, 56, FLOOR) + mini_pot(410, FLOOR, 0.9, "bushy")
        + ground(590, 66, FLOOR) + mini_pot(590, FLOOR, 1.05, "flower")
        + ground(watered, 40, FLOOR) + mini_pot(watered, FLOOR, 0.6, "seedling")
        + ground(1440, 100, FLOOR) + at_floor(1440, basket(0), 0.6)
        + anim("rock", k, (880, FLOOR))
        + sparkle(1200, 110, 16) + sparkle(730, 330, 12)
    )


# ---------------------------------------------------------------- kamerplanter-appliance


def boot_stick(x1: float, y: float) -> str:
    """USB stick plugged in at (x1, y) from the left, its LED glowing."""
    return (
        f'<rect x="{x1 - 22}" y="{y - 8}" width="24" height="16" fill="#b0bec5" stroke="{OL}" stroke-width="4"/>'
        + f'<rect x="{x1 - 84}" y="{y - 15}" width="64" height="30" rx="8" fill="#eceff1" stroke="{OL}" stroke-width="6"/>'
        + anim("glow", f'<circle cx="{x1 - 64}" cy="{y}" r="6" fill="#ffa726"/>')
    )


def update_ring(x: float, y: float, r: float, color: str) -> str:
    """Two arrows chasing each other in a circle: the appliance updates itself."""
    out = ""
    for a0 in (20, 200):
        a, b = math.radians(a0), math.radians(a0 + 150)
        (x0, y0), (x1, y1) = (r * math.cos(a), r * math.sin(a)), (r * math.cos(b), r * math.sin(b))
        d = f"M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}"
        tx, ty, nx, ny = -math.sin(b), math.cos(b), math.cos(b), math.sin(b)
        head = f"M{x1 + 17 * nx:.1f} {y1 + 17 * ny:.1f} L{x1 + 26 * tx:.1f} {y1 + 26 * ty:.1f} L{x1 - 17 * nx:.1f} {y1 - 17 * ny:.1f} Z"
        out += line(d, 16) + line(d, 8, color) + outlined(head, color, 5)
    return g(x, y, anim("spin", out))


def appliance_background() -> str:
    shelf = "".join(f'<rect x="{x}" y="{y}" width="150" height="10" rx="5" fill="#ffffff" opacity=".6"/>' for x in range(40, 1600, 210) for y in (70, 190))
    return card_for("kamerplanter-appliance", shelf)


def appliance_scene() -> str:
    top = FLOOR - 110
    place = Placement(800, 0.4, baseline=top)
    k = blinking(kami("happy", HIP_L, WAVE_UP_R, pose("aufrecht"), place))
    up = f"M650 {top - 6} C640 280 520 220 410 280"
    cable = f"M980 {FLOOR - 44} C1050 {FLOOR - 44} 1040 {FLOOR - 4} 1110 {FLOOR - 4} L1240 {FLOOR - 4}"
    stack = (
        ground(305, 230, FLOOR)
        + container(110, FLOOR - 110, 190, 110, GREEN, leaf=True) + container(310, FLOOR - 110, 190, 110, INDIGO)
        + container(210, FLOOR - 220, 190, 110, ORANGE)
    )
    return (
        stack + dotted(up, "#7e57c2")
        + line(cable, 14) + line(cable, 7, "#90a4ae")
        + ground(1300, 90, FLOOR) + at_floor(1300, monitor(-180, 130), 0.62)
        + mini_pc(800, FLOOR) + boot_stick(620, FLOOR - 56)
        + anim("rock", k, (800, top))
        + update_ring(1070, 200, 40, "#66bb6a")
        + sparkle(560, 110, 16, "#7e57c2")
    )


# ---------------------------------------------------------------- kamerplanter-infrastructure


def blueprint(x0: float, y0: float, w: float, h: float) -> str:
    """The plan on the easel: a machine, a cloud and the lines between them, white on blue."""
    grid = "".join(line(f"M{x0 + dx} {y0} L{x0 + dx} {y0 + h}", 2, "#5c6bc0") for dx in range(24, int(w), 24)) + "".join(
        line(f"M{x0} {y0 + dy} L{x0 + w} {y0 + dy}", 2, "#5c6bc0") for dy in range(24, int(h), 24))
    bx, by = x0 + 28, y0 + h - 62
    cx, cy = x0 + w - 62, y0 + 44
    plan = (
        f'<rect x="{bx}" y="{by}" width="74" height="40" rx="5" fill="none" stroke="#ffffff" stroke-width="5"/>'
        + line(f"M{bx + 12} {by + 14} l30 0 M{bx + 12} {by + 27} l20 0", 4, "#ffffff")
        + line(f"M{cx - 30} {cy + 14} a16 16 0 0 1 8 -30 a22 22 0 0 1 40 -2 a16 16 0 0 1 10 32 Z", 5, "#ffffff")
        + line(f"M{bx + 74} {by + 20} L{cx} {by + 20} L{cx} {cy + 22}", 4, "#c5cae9")
        + line(f"M{x0 + 20} {y0 + 30} l60 0 M{x0 + 20} {y0 + 46} l40 0", 4, "#c5cae9")
    )
    return (
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#3f51b5"/>' + grid + plan
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{OL}" stroke-width="4"/>'
    )


def server_rack(cx: float, w: float = 170, h: float = 320) -> str:
    """Server cabinet with four units, each with a glowing status lamp."""
    x0, y0 = cx - w / 2, FLOOR - h
    units = ""
    for i in range(4):
        uy = y0 + 22 + i * 72
        units += (
            f'<rect x="{x0 + 14}" y="{uy}" width="{w - 28}" height="56" rx="6" fill="#78909c" stroke="{OL}" stroke-width="5"/>'
            + anim("glow", f'<circle cx="{x0 + 34}" cy="{uy + 28}" r="8" fill="#66bb6a"/>', delay=i * 0.4)
            + f'<circle cx="{x0 + 56}" cy="{uy + 28}" r="6" fill="#ffa726"/>'
            + line(f"M{x0 + 76} {uy + 20} L{x0 + w - 30} {uy + 20} M{x0 + 76} {uy + 36} L{x0 + w - 30} {uy + 36}", 5, "#546e7a")
        )
    return (
        ground(cx, w * 0.62, FLOOR)
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="12" fill="#455a64" stroke="{OL}" stroke-width="8"/>'
        + line(f"M{x0 + 8} {y0 + 16} L{x0 + 8} {FLOOR - 16}", 5, "#607d8b")
        + units
    )


def infrastructure_background() -> str:
    grid = "".join(line(f"M{x} 0 L{x} 560", 3, "#ffffff") for x in range(80, 1600, 80)) + "".join(line(f"M0 {y} L1600 {y}", 3, "#ffffff") for y in range(80, 480, 80))
    return card_for("kamerplanter-infrastructure", f'<g opacity=".5">{grid}</g>')


def infrastructure_scene() -> str:
    place = Placement(640, 0.5, baseline=FLOOR)
    right = Arm((780, 700), (860, 620), (900, 560))
    k = blinking(kami("happy", HIP_L, right, pose("aufrecht"), place, extra=helmet() + wrench(906, 500, 1.5, 18)))
    to_rack, to_cloud, to_pc = "M412 200 C640 70 900 60 1034 146", "M412 160 C700 -20 1100 -10 1296 104", f"M1380 214 L1380 {FLOOR - 70}"
    hosted = (
        cloud(1380, 140, 1.15)
        + f'<rect x="1326" y="122" width="84" height="34" rx="6" fill="#78909c" stroke="{OL}" stroke-width="5"/>'
        + anim("glow", '<circle cx="1342" cy="139" r="6" fill="#66bb6a"/>') + line("M1358 139 l38 0", 5, "#546e7a")
        + leaf_badge(1450, 176, 22)
    )
    return (
        dotted(to_rack, "#5c6bc0") + dotted(to_cloud, "#5c6bc0")
        + easel(150, 150, 250, 180, blueprint(164, 164, 222, 152))
        + server_rack(1040) + leaf_badge(1108, FLOOR - 320, 24)
        + hosted + dotted(to_pc, "#5c6bc0") + mini_pc(1380, FLOOR, 0.5)
        + anim("rock", k, (640, FLOOR))
        + sparkle(880, 300, 14, "#5c6bc0")
    )


# ---------------------------------------------------------------- tiles
#
# One square tile (560x560) per repository for the ecosystem table in the READMEs: the card colours
# of the banner, KAMI and the one prop that stands for the repository. Shown at about 100 px, so a
# tile carries no scenery and no detail a banner would.

TILE = H


def scaled(inner: str, s: float, dx: float = 0) -> str:
    """Shrink a prop drawn in scene coordinates about the floor line and shift it by `dx`."""
    return g(dx, FLOOR * (1 - s), inner, s)


def artwork_tile() -> str:
    place = Placement(272, 0.46, baseline=FLOOR)
    hand_r = (880, 640)
    left = Arm((270, 760), (200, 740), (180, 700))
    right = Arm((780, 700), (850, 660), hand_r)
    extra = g(84, 700, palette(), 1.0, -12) + g(*hand_r, brush(110, "#ffee58"), 1.3, -38) + sun_hat()
    k = blinking(kami("happy", left, right, pose("entspannt"), place, extra=extra))
    return anim("spin", sun(476, 84, 30)) + anim("rock", k, (272, FLOOR))


def android_tile() -> str:
    place = Placement(180, 0.42, baseline=FLOOR)
    hand = (933, 561)
    right = Arm((780, 700), (870, 620), hand)
    k = blinking(kami("curious", REST_L, right, CURIOUS, place, extra=g(*hand, microscope(), 1.0, -20)))
    return scaled(phone(0, 60, 260, 400), 0.62, 380) + anim("rock", k, (180, FLOOR))


def ha_tile() -> str:
    place = Placement(210, 0.48, baseline=FLOOR)
    k = blinking(kami("happy", REST_L, REST_R, pose("aufrecht"), place, extra=moisture_sensor()))
    return mini_house(462) + anim("rock", k, (210, FLOOR))


def goose_tile() -> str:
    place = Placement(160, 0.4, baseline=FLOOR)
    k = blinking(kami("curious", REST_L, REST_R, CURIOUS, place, extra=chef_hat()))
    return anim("rock", k, (160, FLOOR)) + scaled(goose(), 0.8, -150)


def kamerplanter_tile() -> str:
    place = Placement(180, 0.46, baseline=FLOOR)
    hand = (880, 470)
    right = Arm((760, 680), (840, 580), hand)
    k = blinking(kami("happy", REST_L, right, pose("entspannt"), place, extra=g(*hand, watering_can(0, 0), 1.6)))
    watered = place.to_scene(hand)[0] + 110
    return (
        anim("spin", sun(482, 80, 28))
        + ground(watered, 40, FLOOR) + mini_pot(watered, FLOOR, 0.6, "seedling")
        + anim("rock", k, (180, FLOOR))
    )


def appliance_tile() -> str:
    top = FLOOR - 110
    place = Placement(280, 0.36, baseline=top)
    k = blinking(kami("happy", HIP_L, WAVE_UP_R, pose("aufrecht"), place))
    return mini_pc(280, FLOOR) + anim("rock", k, (280, top)) + update_ring(488, 96, 34, "#66bb6a")


def infrastructure_tile() -> str:
    place = Placement(190, 0.45, baseline=FLOOR)
    right = Arm((780, 700), (860, 620), (900, 560))
    k = blinking(kami("happy", HIP_L, right, pose("aufrecht"), place, extra=helmet() + wrench(906, 500, 1.5, 18)))
    return server_rack(470, 130, 300) + leaf_badge(520, FLOOR - 300, 22) + anim("rock", k, (190, FLOOR))


TILE_SCENES = {
    "kamerplanter-artwork": artwork_tile,
    "kamerplanter-android": android_tile,
    "kamerplanter-ha": ha_tile,
    "kamerplanter-goose": goose_tile,
    "kamerplanter": kamerplanter_tile,
    "kamerplanter-appliance": appliance_tile,
    "kamerplanter-infrastructure": infrastructure_tile,
}


RAW = "https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner"
ECOSYSTEM_START, ECOSYSTEM_END = "<!-- kamerplanter-ecosystem:start -->", "<!-- kamerplanter-ecosystem:end -->"

# Table order and the one-line description of each repository.
ECOSYSTEM = {
    "kamerplanter": "The plant lifecycle management system itself: plan, grow, care for and harvest plants, from seed to harvest.",
    "kamerplanter-ha": "Custom integration that brings plants, tanks and care tasks from Kamerplanter into Home Assistant.",
    "kamerplanter-android": "Native Android companion app: capture pest photos with a USB/UVC microscope and upload them to Kamerplanter.",
    "kamerplanter-goose": "Shareable Goose recipes that wire the Kamerplanter and Home Assistant MCP servers into repeatable plant-care runs.",
    "kamerplanter-appliance": "Bootable, self-updating appliance that runs Kamerplanter on Proxmox VE, hosted servers and mini PCs.",
    "kamerplanter-infrastructure": "Terraform modules and scripts that deploy the Kamerplanter appliance on Proxmox VE and hosting providers.",
    "kamerplanter-artwork": "Kami, the mascot: character reference, illustrations, icons and the banners of all Kamerplanter repositories.",
}


def ecosystem_table(base: str = RAW) -> str:
    """The Markdown block every Kamerplanter README embeds: one row per repository, tile and description.

    `base` is where the tiles are loaded from; this repository's own README uses the relative path.
    """
    rows = "".join(
        f'| <a href="https://github.com/nolte/{name}"><img src="{base}/{name}-tile.svg" width="96" height="96" alt="{BANNERS[name][0]}"></a> '
        f"| **[{name}](https://github.com/nolte/{name})**<br>{text} |\n"
        for name, text in ECOSYSTEM.items()
    )
    return f"{ECOSYSTEM_START}\n| | Project |\n|---|---|\n{rows}{ECOSYSTEM_END}\n"


def document(title: str, background_svg: str, scene_svg: str, source: str = "banner.py", w: int = W) -> str:
    """The banner SVG: animation style, prop light, unlit background card, lit scene."""
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f"<!-- {title}, generated by scripts/kami/{source} -->\n"
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {H}" width="{w}" height="{H}">\n'
        f"<title>{title}</title>\n{STYLE}{DEPTH_DEFS}{background_svg}{lit(scene_svg)}\n</svg>\n"
    )


BANNERS = {
    "kamerplanter-artwork": ("Kamerplanter Artwork", background, scene),
    "kamerplanter-android": ("Kamerplanter Android", android_background, android_scene),
    "kamerplanter-ha": ("Kamerplanter Home Assistant", ha_background, ha_scene),
    "kamerplanter-goose": ("Kamerplanter Goose", goose_background, goose_scene),
    "kamerplanter": ("Kamerplanter", kamerplanter_background, kamerplanter_scene),
    "kamerplanter-appliance": ("Kamerplanter Appliance", appliance_background, appliance_scene),
    "kamerplanter-infrastructure": ("Kamerplanter Infrastructure", infrastructure_background, infrastructure_scene),
}


def render(name: str) -> str:
    title, back, front = BANNERS[name]
    return document(f"Kami – {title} banner", back(), front())


def render_tile(name: str) -> str:
    return document(f"Kami – {BANNERS[name][0]} tile", card_for(name, w=TILE), TILE_SCENES[name](), w=TILE)


# ---------------------------------------------------------------- social preview
#
# The card a platform shows for a shared repository link (GitHub "social preview", Open Graph):
# 1280x640 PNG, full bleed because platforms crop and round the corners themselves. Unlike banner
# and tile it carries the name, since no README heading stands next to it. Lettering is set with
# Pillow in the brand typeface, so the result does not depend on the fonts installed.

SOCIAL_DIR = ROOT / "exports/social"
SOCIAL_W, SOCIAL_H = 1280, 640
SOCIAL_VIEW = SOCIAL_W * H // SOCIAL_H  # scene units across, at the height of a banner
FONT = ROOT / "brand/fonts/Quicksand.ttf"
TEXT_X, TEXT_W = 716, 508  # px: left edge and width of the lettering column


def _font(size: int, weight: int):
    from PIL import ImageFont

    font = ImageFont.truetype(str(FONT), size)
    font.set_variation_by_axes([weight])
    return font


def _wrap(text: str, font, width: int) -> list[str]:
    lines: list[str] = []
    for word in text.split():
        if lines and font.getlength(f"{lines[-1]} {word}") <= width:
            lines[-1] += f" {word}"
        else:
            lines.append(word)
    return lines


def render_social(name: str):
    """The social preview of repository `name` as a Pillow image: tile scene left, lettering right."""
    import io

    import cairosvg
    from PIL import Image, ImageDraw

    svg = document(f"Kami – {BANNERS[name][0]} social preview", card_for(name, w=SOCIAL_VIEW, rx=0), g(36, 0, TILE_SCENES[name]()), w=SOCIAL_VIEW)
    img = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=SOCIAL_W, output_height=SOCIAL_H))).convert("RGB")
    draw = ImageDraw.Draw(img)

    family, _, product = BANNERS[name][0].partition(" ")
    headline = product or family
    size = 92
    while _font(size, 700).getlength(headline) > TEXT_W:
        size -= 2
    body = _font(30, 500)
    lines = _wrap(ECOSYSTEM[name], body, TEXT_W)
    block = (56 if product else 0) + size * 1.25 + 24 + len(lines) * 42
    y = (FLOOR * SOCIAL_H / H - block) / 2 + 10
    if product:
        draw.text((TEXT_X, y), family, font=_font(40, 600), fill="#2e7d32")
        y += 56
    draw.text((TEXT_X, y), headline, font=_font(size, 700), fill=OL)
    y += size * 1.25 + 24
    for text in lines:
        draw.text((TEXT_X, y), text, font=body, fill="#37474f")
        y += 42
    return img


def _shown(path: Path) -> Path:
    return path.relative_to(ROOT) if path.is_relative_to(ROOT) else path


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument(
        "--out-dir",
        type=Path,
        help=f"write everything here instead of {OUT_DIR.relative_to(ROOT)} and {SOCIAL_DIR.relative_to(ROOT)}",
    )
    ap.add_argument("--only", help="comma-separated repository names")
    ap.add_argument("--social", action="store_true", help="also write the social previews (PNG)")
    args = ap.parse_args()
    out_dir, social_dir = args.out_dir or OUT_DIR, args.out_dir or SOCIAL_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in args.only.split(",") if args.only else BANNERS:
        for kind, svg in (("banner", render(name)), ("tile", render_tile(name))):
            dst = out_dir / f"{name}-{kind}.svg"
            dst.write_text(svg, encoding="utf-8")
            print(_shown(dst))
        if args.social:
            social_dir.mkdir(parents=True, exist_ok=True)
            dst = social_dir / f"{name}-social.png"
            render_social(name).save(dst, optimize=True)
            print(_shown(dst))
    if not args.only:
        (out_dir / "ecosystem.md").write_text(ecosystem_table(), encoding="utf-8")


if __name__ == "__main__":
    main()
