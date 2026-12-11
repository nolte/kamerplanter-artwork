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


SCENES = {
    "states/state-kami-empty": (scene_empty, SQUARE),
    "states/state-kami-loading": (scene_loading, SQUARE),
    "states/state-kami-celebration": (scene_celebration, WIDE),
    "states/state-kami-dashboard-welcome": (scene_dashboard_welcome, WIDE),
    "states/state-kami-dashboard-empty": (scene_dashboard_empty, SQUARE),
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
