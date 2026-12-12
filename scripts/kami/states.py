"""Compose the state and onboarding illustrations as vectors.

Scenes follow prompts/illustration-kami-empty-state.md, -loading.md, -erfolg-celebration.md,
-dashboard-willkommen.md and -onboarding-willkommen.md. Small motifs (<= 180 px in the app) are
square, the hero motifs 4:3.

    uv run python scripts/kami/states.py [--out-dir DIR] [--only empty,loading]
"""

from __future__ import annotations

import argparse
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
    kami,
    line,
    outlined,
    pose,
    g,
    plant_leaf,
    sparkle,
)
from features import CURIOUS, OPEN_L, OPEN_R, WAVE_UP_L, WAVE_UP_R

OUT_DIR = ROOT / "exports/illustrations"
SQUARE, WIDE = (1024, 1024), (1024, 768)


def box(cx: float, yb: float) -> str:
    """Open, empty cardboard box."""
    w, h = 260, 190
    x0, x1, y0 = cx - w / 2, cx + w / 2, yb - h
    return (
        outlined(f"M{x0} {y0} L{x0 - 40} {y0 - 70} L{x1 - 60} {y0 - 70} L{x1} {y0} Z", "#87726b")  # back opening
        + outlined(f"M{x0} {y0} L{x0 - 70} {y0 - 40} L{x0 - 40} {y0 - 100} L{x0 + 20} {y0 - 50} Z", "#b6a29b")
        + outlined(f"M{x1} {y0} L{x1 + 50} {y0 - 70} L{x1 + 20} {y0 - 120} L{x1 - 40} {y0 - 60} Z", "#a1887f")
        + f'<path d="M{x0 + 8} {y0 + 2} L{x0 - 28} {y0 - 62} L{x1 - 64} {y0 - 62} L{x1 - 8} {y0 + 2} Z" fill="#6d4c41"/>'
        + outlined(f"M{x0} {y0} L{x1} {y0} L{x1} {yb} L{x0} {yb} Z", "#a1887f")
        + f'<path d="M{x1 - 70} {y0 + 4} L{x1 - 4} {y0 + 4} L{x1 - 4} {yb - 4} L{x1 - 70} {yb - 4} Z" fill="#87726b"/>'
        + line(f"M{cx - 30} {y0 + 4} L{cx - 30} {y0 + 70}", 18, "#d7ccc8")
        + line(f"M{x0 + 20} {y0 + 30} L{x0 + 20} {yb - 30}", 7, "#b6a29b")
        + outlined(f"M{x0} {y0} L{x1} {y0} L{x1} {yb} L{x0} {yb} Z", "none")
    )


def seedling_tray(cx: float, yb: float) -> str:
    """Empty seedling tray: six cells of soil, nothing planted."""
    w = 340
    x0 = cx - w / 2
    cells = ""
    for r in range(2):
        for c in range(3):
            x, y = x0 + 34 + c * 96, yb - 150 + r * 46
            cells += outlined(f"M{x} {y} L{x + 80} {y} L{x + 72} {y + 34} L{x + 8} {y + 34} Z", "#9e9e9e", 5)
            cells += f'<ellipse cx="{x + 40}" cy="{y + 9}" rx="34" ry="8" fill="#795548"/>'
            cells += f'<circle cx="{x + 28}" cy="{y + 8}" r="3" fill="#66473c"/><circle cx="{x + 50}" cy="{y + 10}" r="2.5" fill="#a68e85"/>'
    return (
        outlined(f"M{x0} {yb - 170} L{x0 + w} {yb - 170} L{x0 + w - 24} {yb} L{x0 + 24} {yb} Z", "#bdbdbd")
        + f'<path d="M{x0 + w - 70} {yb - 166} L{x0 + w - 4} {yb - 166} L{x0 + w - 27} {yb - 4} L{x0 + w - 86} {yb - 4} Z" fill="#9e9e9e"/>'
        + cells
        + line(f"M{x0 + 20} {yb - 62} L{x0 + w - 20} {yb - 62}", 6, "#cbcbcb")
        + outlined(f"M{x0} {yb - 170} L{x0 + w} {yb - 170} L{x0 + w - 24} {yb} L{x0 + 24} {yb} Z", "none")
        + f'<rect x="{x0 - 10}" y="{yb - 184}" width="{w + 20}" height="24" rx="10" fill="#bdbdbd" stroke="{OL}" stroke-width="7"/>'
    )


def padlock(cx: float, yb: float) -> str:
    """Padlock standing on the ground, shackle swung open."""
    w, h = 200, 170
    x0, y0, xr = cx - w / 2, yb - h, cx + w / 2
    shackle = f"M{x0 + 40} {y0} L{x0 + 40} {y0 - 70} C{x0 + 40} {y0 - 150} {xr - 40} {y0 - 150} {xr - 40} {y0 - 70} L{xr - 40} {y0 - 40}"
    return (
        f'<g transform="rotate(-24 {x0 + 40} {y0})">' + line(shackle, 36) + line(shackle, 22, "#bdbdbd") + "</g>"
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="24" fill="#ffb74d" stroke="{OL}" stroke-width="7"/>'
        + f'<path d="M{xr - 54} {y0 + 6} L{xr - 8} {y0 + 6} L{xr - 8} {yb - 8} L{xr - 54} {yb - 8} Z" fill="#d69a41"/>'
        + line(f"M{x0 + 22} {y0 + 28} L{x0 + 22} {yb - 30}", 8, "#ffc774")
        + f'<circle cx="{cx}" cy="{y0 + 70}" r="20" fill="{OL}"/>'
        + f'<path d="M{cx - 8} {y0 + 80} L{cx + 8} {y0 + 80} L{cx + 12} {y0 + 124} L{cx - 12} {y0 + 124} Z" fill="{OL}"/>'
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="24" fill="none" stroke="{OL}" stroke-width="7"/>'
    )


def key(hx: float, hy: float) -> str:
    """Large key held at the bow (hx, hy), blade pointing right."""
    blade = "M30 -11 L150 -11 L150 11 L30 11 Z"
    bits = "M112 11 L112 40 L128 40 L128 11 Z M136 11 L136 30 L150 30 L150 11 Z"
    return g(hx, hy,
             outlined(blade, "#ffb74d") + outlined(bits, "#ffb74d")
             + '<path d="M30 2 L148 2 L148 8 L30 8 Z" fill="#d69a41"/>'
             + f'<circle cx="0" cy="0" r="40" fill="#ffb74d" stroke="{OL}" stroke-width="7"/>'
             + f'<circle cx="0" cy="0" r="15" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             + line("M-24 -18 A30 30 0 0 1 2 -30", 6, "#ffe0b2"), 1.0, -20)


def envelope(cx: float, cy: float) -> str:
    """Open envelope with an invitation card showing a leaf."""
    w, h = 240, 160
    x0, y0, xr, yb = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    card = (
        outlined(f"M{x0 + 26} {y0 - 90} L{xr - 26} {y0 - 90} L{xr - 26} {cy + 20} L{x0 + 26} {cy + 20} Z", "#ffffff", 6)
        + g(cx, y0 - 20, plant_leaf(70), rot=-30)
        + line(f"M{x0 + 56} {y0 + 10} L{xr - 56} {y0 + 10}", 6, "#bdbdbd")
    )
    return (
        outlined(f"M{x0} {y0} L{cx} {y0 - 110} L{xr} {y0} Z", "#9fa6d9")
        + card
        + outlined(f"M{x0} {y0} L{xr} {y0} L{xr} {yb} L{x0} {yb} Z", "#c5cae9")
        + outlined(f"M{x0} {yb} L{cx} {cy + 6} L{xr} {yb} Z", "#9fa6d9", 6)
        + line(f"M{x0} {y0} L{cx} {cy + 6} L{xr} {y0}", 6)
        + f'<circle cx="{cx}" cy="{cy + 26}" r="18" fill="#ef5350" stroke="{OL}" stroke-width="5"/>'
    )


def offline_cloud(cx: float, cy: float) -> str:
    """Grey cloud with a struck-through signal: no connection."""
    cloud = f"M{cx - 120} {cy + 50} C{cx - 170} {cy + 50} {cx - 170} {cy - 20} {cx - 110} {cy - 24} C{cx - 100} {cy - 90} {cx - 10} {cy - 100} {cx + 20} {cy - 50} C{cx + 70} {cy - 90} {cx + 150} {cy - 50} {cx + 130} {cy + 6} C{cx + 180} {cy + 14} {cx + 170} {cy + 50} {cx + 120} {cy + 50} Z"
    arcs = "".join(line(f"M{cx - r} {cy + 30 - r * 0.4} A{r} {r} 0 0 1 {cx + r} {cy + 30 - r * 0.4}", 9, "#9e9e9e") for r in (34, 62))
    return (
        outlined(cloud, "#eeeeee")
        + f'<path d="M{cx + 60} {cy - 40} C{cx + 110} {cy - 50} {cx + 140} {cy - 10} {cx + 120} {cy + 46} L{cx + 70} {cy + 46} Z" fill="#e0e0e0"/>'
        + outlined(cloud, "none")
        + arcs + f'<circle cx="{cx}" cy="{cy + 30}" r="9" fill="#9e9e9e"/>'
        + line(f"M{cx - 60} {cy + 44} L{cx + 60} {cy - 56}", 18) + line(f"M{cx - 60} {cy + 44} L{cx + 60} {cy - 56}", 9, "#ef5350")
    )


def confetti(dots: list[tuple[float, float, str]]) -> str:
    return "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}" stroke="{OL}" stroke-width="5"/>' for x, y, c in dots)


# ---------------------------------------------------------------- scenes

SIDE = Placement(330, scale=0.72, baseline=920)


def scene_empty() -> str:
    right = Arm((770, 720), (860, 690), (910, 660))
    return ground(770, 146, 920) + box(770, 920) + kami("curious", REST_L, right, CURIOUS, SIDE) + sparkle(790, 560, 16, "#bdbdbd")


def scene_loading() -> str:
    place = Placement(430, scale=0.8, baseline=920)
    dots = [(770, 640, "#98ee99", 22), (840, 600, "#7fca83", 26), (916, 560, "#66bb6a", 30)]
    return kami("happy", REST_L, REST_R, pose("entspannt"), place) + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{OL}" stroke-width="7"/>' for x, y, c, r in dots
    )


def scene_dashboard_empty() -> str:
    return ground(760, 160, 920) + seedling_tray(760, 920) + kami("happy", REST_L, WAVE_UP_R, pose("aufrecht"), SIDE)


def scene_celebration() -> str:
    place = Placement(512, scale=0.62, baseline=700)
    sparks = sparkle(250, 150, 30) + sparkle(780, 120, 26) + sparkle(850, 360, 20)
    dots = confetti([(190, 330, "#4fc3f7"), (330, 80, "#ab47bc"), (690, 90, "#ffa726"), (860, 230, "#4fc3f7"), (150, 470, "#ab47bc"), (880, 480, "#ffa726")])
    return dots + kami("energetic", WAVE_UP_L, WAVE_UP_R, pose("gespreizt"), place) + sparks


def scene_welcome() -> str:
    place = Placement(300, scale=0.62, baseline=700)
    hx, hy = place.to_scene(WAVE_UP_R.hand)
    waves = line(f"M{hx + 34:g} {hy - 30:g} q16 18 0 40 M{hx + 56:g} {hy - 44:g} q24 30 0 66", 7, "#98ee99")
    return kami("joyful", REST_L, WAVE_UP_R, pose("entspannt"), place) + waves + sparkle(hx + 40, hy - 90, 22) + sparkle(hx + 100, hy - 40, 14)


def scene_dashboard_welcome() -> str:
    place = Placement(512, scale=0.72, baseline=698)
    return kami("joyful", OPEN_L, OPEN_R, pose("gespreizt"), place) + sparkle(160, 200, 20) + sparkle(870, 200, 20)


def scene_login() -> str:
    right = Arm((770, 720), (840, 690), (880, 650))
    hx, hy = SIDE.to_scene(right.hand)
    return ground(790, 110, 920) + padlock(790, 920) + kami("happy", REST_L, right, pose("aufrecht"), SIDE) + key(hx, hy) + sparkle(900, 470, 18)


def scene_invitation() -> str:
    place = Placement(330, scale=0.72, baseline=920)
    right = Arm((770, 700), (840, 650), (880, 600))
    hx, hy = place.to_scene(right.hand)
    dots = confetti([(150, 200, "#4fc3f7"), (900, 560, "#ab47bc"), (120, 520, "#ffa726")])
    return dots + kami("joyful", REST_L, right, pose("aufrecht"), place) + envelope(hx + 110, hy - 20) + sparkle(890, 130, 24) + sparkle(560, 180, 16)


def scene_offline() -> str:
    return offline_cloud(740, 330) + kami("worried", REST_L, REST_R, pose("entspannt"), SIDE)


SCENES = {
    "states/state-kami-empty": (scene_empty, SQUARE),
    "states/state-kami-loading": (scene_loading, SQUARE),
    "states/state-kami-celebration": (scene_celebration, WIDE),
    "states/state-kami-dashboard-welcome": (scene_dashboard_welcome, WIDE),
    "states/state-kami-dashboard-empty": (scene_dashboard_empty, SQUARE),
    "states/state-kami-login": (scene_login, SQUARE),
    "states/state-kami-invitation": (scene_invitation, SQUARE),
    "states/state-kami-offline": (scene_offline, SQUARE),
    "onboarding/illustration-kami-willkommen": (scene_welcome, WIDE),
}


def render(key: str) -> str:
    scene, (w, h) = SCENES[key]
    return document(f"Kami – {key.split('/')[-1]}", scene(), "states.py", w, h)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--only", help="comma-separated names, e.g. empty,loading,willkommen")
    args = ap.parse_args()
    keys = [k for k in SCENES if not args.only or any(k.endswith(n) for n in args.only.split(","))]
    for key in keys:
        dst = args.out_dir / f"{key}.svg"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(render(key), encoding="utf-8")
        print(dst.relative_to(ROOT) if dst.is_relative_to(ROOT) else dst)


if __name__ == "__main__":
    main()
