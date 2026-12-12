"""Compose the development-process illustrations as vectors.

A series for documentation, READMEs and release notes rather than the app: KAMI walks through
the delivery process (pipeline, tests, review, merge, release, containers, monitoring,
dependency security). Same 3D look and builder as the other series (compose.py), 1024x768.

    uv run python scripts/kami/devops.py [--out-dir DIR] [--only pipeline,release]
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from compose import (
    BASELINE,
    OL,
    REST_L,
    REST_R,
    SAGGING,
    ROOT,
    Arm,
    Placement,
    g,
    ground,
    helmet,
    kami,
    line,
    magnifier,
    outlined,
    plant_leaf,
    pose,
    sparkle,
    warning,
    wrench,
    document,
    write_all,
)
from features import CURIOUS, HIP_L, WAVE_UP_L, WAVE_UP_R, beetle, glasses, shield

OUT_DIR = ROOT / "exports/illustrations/devops"

GREEN, RED, ORANGE, INDIGO, GREY = "#66bb6a", "#ef5350", "#ffa726", "#5c6bc0", "#bdbdbd"


# ---------------------------------------------------------------- small helpers


def check(x: float, y: float, s: float = 1.0, color: str = "#ffffff") -> str:
    d = f"M{x - 18 * s} {y} L{x - 4 * s} {y + 14 * s} L{x + 20 * s} {y - 14 * s}"
    return line(d, 14 * s) + line(d, 7 * s, color)


def cross(x: float, y: float, s: float = 1.0, color: str = "#ffffff") -> str:
    d = f"M{x - 15 * s} {y - 15 * s} L{x + 15 * s} {y + 15 * s} M{x + 15 * s} {y - 15 * s} L{x - 15 * s} {y + 15 * s}"
    return line(d, 14 * s) + line(d, 7 * s, color)


def spinner(x: float, y: float, r: float = 20) -> str:
    """Three arcs, the running state of a stage."""
    out = ""
    for a in (0, 120, 240):
        a0, a1 = math.radians(a), math.radians(a + 80)
        d = f"M{x + r * math.cos(a0):.1f} {y + r * math.sin(a0):.1f} A{r} {r} 0 0 1 {x + r * math.cos(a1):.1f} {y + r * math.sin(a1):.1f}"
        out += line(d, 13) + line(d, 6, "#ffffff")
    return out


def stage(x: float, y: float, state: str) -> str:
    """Pipeline stage: rounded tile with a status mark."""
    fill = {"ok": GREEN, "fail": RED, "run": ORANGE, "wait": GREY}[state]
    tile = (
        f'<rect x="{x - 48 + 8}" y="{y - 48 + 8}" width="96" height="96" rx="22" fill="#6d4c41" opacity="0.35"/>'
        f'<rect x="{x - 48}" y="{y - 48}" width="96" height="96" rx="22" fill="{fill}" stroke="{OL}" stroke-width="7"/>'
        f'<path d="M{x - 34} {y - 36} Q{x - 34} {y - 40} {x - 28} {y - 40} L{x + 10} {y - 40}" fill="none" stroke="#ffffff" stroke-opacity="0.6" stroke-width="6" stroke-linecap="round"/>'
    )
    mark = {"ok": check(x, y), "fail": cross(x, y), "run": spinner(x, y), "wait": f'<circle cx="{x}" cy="{y}" r="9" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'}[state]
    return tile + mark


def pipeline(states: list[str], x0: float = 510, x1: float = 900, y: float = 230) -> str:
    step = (x1 - x0) / (len(states) - 1)
    xs = [x0 + i * step for i in range(len(states))]
    pipe = line(f"M{x0} {y} L{x1} {y}", 30) + line(f"M{x0} {y} L{x1} {y}", 16, "#9e9e9e") + line(f"M{x0} {y - 4} L{x1} {y - 4}", 4, "#cbcbcb")
    return pipe + "".join(stage(x, y, s) for x, s in zip(xs, states))


def code_sheet(x0: float, y0: float, w: float = 250, h: float = 300, highlight: int | None = None) -> str:
    """Page of code: indented coloured bars, optional highlighted line."""
    colors = [INDIGO, GREEN, ORANGE, GREY, "#ab47bc", GREEN, INDIGO, GREY]
    indents = [0, 1, 2, 2, 1, 2, 1, 0]
    widths = [120, 140, 90, 110, 130, 80, 100, 60]
    rows = ""
    for i, (c, ind, wd) in enumerate(zip(colors, indents, widths)):
        yy = y0 + 46 + i * 30
        if highlight == i:
            rows += f'<rect x="{x0 + 10}" y="{yy - 14}" width="{w - 20}" height="28" rx="6" fill="#fff3c4"/>'
        rows += line(f"M{x0 + 34 + ind * 26} {yy} L{x0 + 34 + ind * 26 + wd} {yy}", 10, c)
    return (
        f'<rect x="{x0 + 10}" y="{y0 + 10}" width="{w}" height="{h}" rx="14" fill="#9fa6d9" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="14" fill="#ffffff" stroke="{OL}" stroke-width="7"/>'
        + rows
        + line(f"M{x0 + 18} {y0 + 30} L{x0 + 18} {y0 + h - 24}", 4, "#e0e0e0")
    )


def comment_bubble(x: float, y: float, approved: bool = True) -> str:
    d = f"M{x - 70} {y - 50} L{x + 70} {y - 50} Q{x + 90} {y - 50} {x + 90} {y - 30} L{x + 90} {y + 20} Q{x + 90} {y + 40} {x + 70} {y + 40} L{x - 20} {y + 40} L{x - 50} {y + 70} L{x - 46} {y + 40} L{x - 70} {y + 40} Q{x - 90} {y + 40} {x - 90} {y + 20} L{x - 90} {y - 30} Q{x - 90} {y - 50} {x - 70} {y - 50} Z"
    mark = check(x - 40, y - 5, 1.0, GREEN) if approved else cross(x - 40, y - 5, 1.0, RED)
    return outlined(d, "#ffffff") + mark + line(f"M{x - 6} {y - 14} L{x + 60} {y - 14} M{x - 6} {y + 8} L{x + 40} {y + 8}", 7, GREY)


def commit(x: float, y: float, color: str) -> str:
    return f'<circle cx="{x}" cy="{y}" r="22" fill="{color}" stroke="{OL}" stroke-width="7"/><circle cx="{x - 7}" cy="{y - 7}" r="6" fill="#ffffff" opacity="0.7"/>'


def git_graph(x0: float = 500, x1: float = 880, y: float = 470, up: float = 190) -> str:
    """Main line with a feature branch that grows off and merges back, sprouting a leaf at the tip."""
    xs = [x0 + i * (x1 - x0) / 4 for i in range(5)]
    main = line(f"M{x0} {y} L{x1} {y}", 22) + line(f"M{x0} {y} L{x1} {y}", 10, "#43a047")
    bx = (xs[1], xs[2], xs[3])
    branch = f"M{bx[0]} {y} C{bx[0] + 30} {y - up} {bx[1] - 40} {y - up} {bx[1]} {y - up} C{bx[1] + 40} {y - up} {bx[2] - 30} {y - up} {bx[2]} {y}"
    tip = g(x1, y, plant_leaf(90), rot=50) + g(x1, y, plant_leaf(70), rot=120)
    return (
        line(branch, 22) + line(branch, 10, INDIGO) + main + tip
        + "".join(commit(x, y, GREEN) for x in xs)
        + commit(bx[1] - 50, y - up + 8, INDIGO) + commit(bx[1] + 50, y - up + 8, INDIGO)
    )


def rocket(cx: float, cy: float, rot: float = 30) -> str:
    """Rocket with leaf fins and a round window, flame below."""
    body = "M0 -150 C50 -110 60 -30 50 60 L-50 60 C-60 -30 -50 -110 0 -150 Z"
    flame = outlined("M-34 64 C-30 120 -10 150 0 190 C10 150 30 120 34 64 Z", ORANGE) + outlined("M-16 64 C-14 100 -4 120 0 146 C4 120 14 100 16 64 Z", "#ffe082", 5)
    fins = g(-50, 40, plant_leaf(80), rot=-140) + g(50, 40, plant_leaf(80), rot=140)
    return g(cx, cy,
             flame + fins + outlined(body, "#fafafa")
             + '<path d="M0 -150 C50 -110 60 -30 50 60 L18 60 C30 -20 28 -100 0 -150 Z" fill="#e0e0e0"/>'
             + outlined("M-50 40 L50 40 L50 64 L-50 64 Z", INDIGO, 6)
             + outlined("M0 -150 C24 -132 36 -112 40 -96 L-40 -96 C-36 -112 -24 -132 0 -150 Z", RED, 6)
             + f'<circle cx="0" cy="-30" r="30" fill="#b3e5fc" stroke="{OL}" stroke-width="7"/>'
             + line("M-16 -42 A18 18 0 0 1 2 -50", 6, "#ffffff"), 1.0, rot)


def smoke_puff(x: float, y: float, s: float = 1.0) -> str:
    return g(x, y, outlined("M-50 14 A26 26 0 0 1 -30 -24 A34 34 0 0 1 28 -28 A26 26 0 0 1 50 14 Z", "#eeeeee", 6)
             + line("M-28 -10 A18 18 0 0 1 0 -26", 6, "#ffffff"), s)


def container(x0: float, y0: float, w: float, h: float, color: str, leaf: bool = False) -> str:
    """Shipping container with ribbed doors."""
    dark = {GREEN: "#43a047", INDIGO: "#3f51b5", ORANGE: "#d69a41"}[color]
    ribs = "".join(line(f"M{x0 + dx} {y0 + 16} L{x0 + dx} {y0 + h - 16}", 6, dark) for dx in range(30, int(w) - 20, 26))
    badge = (f'<circle cx="{x0 + w / 2}" cy="{y0 + h / 2}" r="30" fill="#fafafa" stroke="{OL}" stroke-width="5"/>'
             + g(x0 + w / 2 - 2, y0 + h / 2 + 18, plant_leaf(40), rot=20)) if leaf else ""
    return (
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="{color}" stroke="{OL}" stroke-width="7"/>'
        + ribs
        + f'<rect x="{x0 + w - 50}" y="{y0 + 6}" width="44" height="{h - 12}" fill="{dark}" opacity="0.5"/>'
        + badge
        + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="none" stroke="{OL}" stroke-width="7"/>'
    )


def monitor(x0: float = 560, y0: float = 130, w: float = 360, h: float = 250) -> str:
    """Screen on a stand: heartbeat line, three green status lamps."""
    beat = f"M{x0 + 30} {y0 + 130} L{x0 + 110} {y0 + 130} L{x0 + 135} {y0 + 70} L{x0 + 165} {y0 + 190} L{x0 + 190} {y0 + 110} L{x0 + 210} {y0 + 130} L{x0 + w - 30} {y0 + 130}"
    lamps = "".join(f'<circle cx="{x0 + 50 + i * 44}" cy="{y0 + h - 40}" r="13" fill="{GREEN}" stroke="{OL}" stroke-width="5"/>' for i in range(3))
    cx, yb = x0 + w / 2, BASELINE
    return (
        outlined(f"M{cx - 26} {y0 + h + 10} L{cx + 26} {y0 + h + 10} L{cx + 34} {yb - 24} L{cx - 34} {yb - 24} Z", "#9e9e9e")
        + outlined(f"M{cx - 100} {yb - 30} L{cx + 100} {yb - 30} L{cx + 110} {yb} L{cx - 110} {yb} Z", GREY)
        + f'<rect x="{x0 - 16}" y="{y0 - 16}" width="{w + 32}" height="{h + 32}" rx="22" fill="#616161" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="8" fill="#263238"/>'
        + "".join(line(f"M{x0 + 20} {y0 + gy} L{x0 + w - 20} {y0 + gy}", 3, "#37474f") for gy in (60, 130, 200))
        + line(beat, 14, "#1b5e20") + line(beat, 7, "#98ee99")
        + lamps
        + line(f"M{x0 + w - 110} {y0 + h - 40} L{x0 + w - 30} {y0 + h - 40}", 8, "#546e7a")
    )


def package(x: float, yb: float, color: str) -> str:
    """Dependency cube with a green update arrow above."""
    s = 70
    front = f"M{x - s / 2} {yb - s} L{x + s / 2} {yb - s} L{x + s / 2} {yb} L{x - s / 2} {yb} Z"
    top = f"M{x - s / 2} {yb - s} L{x - s / 2 + 22} {yb - s - 18} L{x + s / 2 + 22} {yb - s - 18} L{x + s / 2} {yb - s} Z"
    side = f"M{x + s / 2} {yb - s} L{x + s / 2 + 22} {yb - s - 18} L{x + s / 2 + 22} {yb - 18} L{x + s / 2} {yb} Z"
    arrow = f"M{x + 10} {yb - s - 40} L{x + 10} {yb - s - 100}"
    return (
        outlined(side, "#9e9e9e", 6) + outlined(top, "#e0e0e0", 6) + outlined(front, color, 6)
        + line(f"M{x - s / 2 + 10} {yb - s / 2} L{x + s / 2 - 10} {yb - s / 2}", 6, "#fafafa")
        + line(arrow, 20) + line(arrow, 10, GREEN)
        + outlined(f"M{x - 12} {yb - s - 92} L{x + 10} {yb - s - 124} L{x + 32} {yb - s - 92} Z", GREEN, 6)
    )


def test_board(x0: float = 620, y0: float = 120) -> str:
    """Report card: four green checks and one bug row that is crossed out."""
    rows = ""
    for i, ok in enumerate([True, True, False, True]):
        yy = y0 + 70 + i * 52
        rows += f'<rect x="{x0 + 22}" y="{yy - 18}" width="36" height="36" rx="8" fill="{GREEN if ok else RED}" stroke="{OL}" stroke-width="5"/>'
        rows += check(x0 + 40, yy, 0.6) if ok else cross(x0 + 40, yy, 0.6)
        rows += line(f"M{x0 + 76} {yy} L{x0 + 76 + (150 if ok else 110)} {yy}", 9, GREY)
    return (
        f'<rect x="{x0 + 10}" y="{y0 + 10}" width="270" height="290" rx="16" fill="#9fa6d9" stroke="{OL}" stroke-width="7"/>'
        f'<rect x="{x0}" y="{y0}" width="270" height="290" rx="16" fill="#ffffff" stroke="{OL}" stroke-width="7"/>'
        f'<path d="M{x0 + 16} {y0} L{x0 + 254} {y0} Q{x0 + 270} {y0} {x0 + 270} {y0 + 16} L{x0 + 270} {y0 + 36} L{x0} {y0 + 36} L{x0} {y0 + 16} Q{x0} {y0} {x0 + 16} {y0} Z" fill="{GREEN}" stroke="{OL}" stroke-width="7"/>'
        + rows
    )


# ---------------------------------------------------------------- scenes


def scene_pipeline() -> str:
    place = Placement(270)
    right = Arm((770, 700), (840, 620), (880, 560))
    return pipeline(["ok", "ok", "ok", "run"]) + kami("happy", REST_L, right, CURIOUS, place) + sparkle(560, 380, 16) + sparkle(940, 360, 20)


def scene_pipeline_failed() -> str:
    place = Placement(270)
    right = Arm((760, 740), (820, 720), (860, 700))
    hx, hy = place.to_scene(right.hand)
    return (
        pipeline(["ok", "ok", "fail", "wait"])
        + kami("worried", REST_L, right, SAGGING, place) + wrench(hx + 30, hy - 30, 0.9, 40)
        + warning(796, 420, 0.8, 8)
    )


def scene_test() -> str:
    place = Placement(290)
    right = Arm((760, 760), (826, 744), (862, 700))
    hx, hy = place.to_scene(right.hand)
    return test_board() + beetle(hx + 90, hy + 40, 0.8) + kami("determined", REST_L, right, pose("aufrecht"), place) + magnifier(hx, hy)


def scene_review() -> str:
    place = Placement(290)
    right = Arm((760, 750), (820, 760), (866, 740))
    return code_sheet(600, 220, highlight=3) + comment_bubble(820, 150) + kami("happy", REST_L, right, CURIOUS, place, extra=glasses())


def scene_merge() -> str:
    place = Placement(260)
    return git_graph() + kami("joyful", REST_L, WAVE_UP_R, pose("aufrecht"), place) + sparkle(900, 300, 22) + sparkle(640, 200, 14)


def scene_release() -> str:
    place = Placement(270)
    puffs = smoke_puff(720, BASELINE - 30, 1.2) + smoke_puff(820, BASELINE - 10, 1.0) + smoke_puff(640, BASELINE - 10, 0.8)
    sparks = sparkle(560, 140, 20) + sparkle(940, 520, 18) + sparkle(180, 160, 16)
    return puffs + rocket(800, 330, 24) + kami("energetic", WAVE_UP_L, WAVE_UP_R, pose("aufrecht"), place) + sparks


def scene_container() -> str:
    place = Placement(270)
    right = Arm((760, 740), (820, 760), (866, 760))
    w, h = 190, 110
    stack = (
        container(540, BASELINE - h, w, h, INDIGO) + container(540 + w + 10, BASELINE - h, w, h, ORANGE)
        + container(540 + w / 2, BASELINE - 2 * h - 6, w, h, GREEN, leaf=True)
    )
    return ground(740, 220) + stack + kami("proud", REST_L, right, pose("aufrecht"), place, extra=helmet())


def scene_monitoring() -> str:
    place = Placement(270)
    return ground(740, 120) + monitor() + kami("peaceful", HIP_L, REST_R, pose("entspannt"), place)


def scene_security() -> str:
    place = Placement(300)
    left = Arm((300, 770), (270, 790), (262, 800))
    sx, sy = place.to_scene(left.hand)
    pkgs = package(640, BASELINE, INDIGO) + package(770, BASELINE, ORANGE) + package(900, BASELINE, GREEN)
    return ground(770, 190) + pkgs + kami("determined", left, REST_R, pose("aufrecht"), place) + shield(sx - 10, sy - 10, 0.9)


SCENES = {
    "container": scene_container,
    "merge": scene_merge,
    "monitoring": scene_monitoring,
    "pipeline": scene_pipeline,
    "pipeline-failed": scene_pipeline_failed,
    "release": scene_release,
    "review": scene_review,
    "security": scene_security,
    "test": scene_test,
}


def render(name: str) -> str:
    return document(f"Kami – DevOps {name}", SCENES[name](), "devops.py")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--only", help="comma-separated motif names")
    args = ap.parse_args()
    only = args.only.split(",") if args.only else None
    write_all(SCENES, args.out_dir, "devops-kami-{}.svg", "Kami – DevOps {}", "devops.py", only)


if __name__ == "__main__":
    main()
