"""Derive KAMI leaf poses (KAMI-CHARACTER-REFERENCE §4.1, channel 1) from the base SVG.

Each pose turns both leaves about their attachment point on the stem, so the stem
stays as drawn; a pose may also stretch the leaf along its own axis (length) or
narrow it across (width). Face, arms and pot are untouched.

    uv run python scripts/kami/leaves.py [--base SVG] [--out-dir DIR]
"""

from __future__ import annotations

import argparse
import math
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "characters/kami/reference/base/kami-base.svg"
OUT_DIR = ROOT / "characters/kami/reference/leaves"

# Left leaf in kami-base.svg: attachment point and tip; the right leaf mirrors it about x=515.
BASE_PT = (468.0, 388.0)
TIP = (192.0, 100.0)
MIRROR_X = 1030
AXIS = math.degrees(math.atan2(TIP[1] - BASE_PT[1], TIP[0] - BASE_PT[0]))

# Stem branches and the left branch highlight as drawn in kami-base.svg.
BRANCHES = ("M517 446 C504 414 488 394 462 374", "M517 446 C532 414 548 394 572 372")
BRANCH_GLINT = '\n      <path d="M508 428 C500 414 490 404 476 392"/>'

LEAF_USES = re.compile(r'  <use href="#leaf"/>\n  <use href="#leaf" transform="[^"]*"/>\n')


@dataclass(frozen=True)
class Pose:
    name: str
    symbol: str
    meaning: str
    left: float  # degrees, positive = towards upright
    right: float
    length: float = 1.0
    width: float = 1.0
    # Left leaf attachment and the stem branch leading to it (from the fork at 517,446);
    # the right side mirrors both. None keeps the base drawing.
    anchor: tuple[float, float] | None = None
    branch: str | None = None


POSES = [
    Pose("aufrecht", "↑↑", "positiv, energisch, stolz", 18, 18),
    Pose("entspannt", "↗↖", "entspannt, zufrieden, praesentierend", 0, 0),
    Pose("gespreizt", "→←", "ueberrascht, feiernd, aufgeregt", -34, -34),
    Pose(
        "haengend", "↘↙", "traurig, muede, besorgt", -117, -117, length=0.7, width=0.9,
        anchor=(398, 436), branch="M517 446 C506 404 450 386 398 436",
    ),
    Pose("asymmetrisch", "↗↙", "nachdenklich, skeptisch, verwirrt", 24, -48),
    Pose("steif", "↑↑", "Schreck, Alarm", 38, 38, length=0.8, width=0.6),
]


def leaf_transform(angle: float, pose: Pose) -> str:
    """Transform for the left leaf: shape along its axis, then turn about the stem."""
    bx, by = BASE_PT
    parts = []
    if pose.anchor:
        ax, ay = pose.anchor
        parts.append(f"translate({ax - bx:g} {ay - by:g})")
    parts.append(f"rotate({angle:g} {bx:g} {by:g})")
    if (pose.length, pose.width) != (1.0, 1.0):
        parts += [
            f"translate({bx:g} {by:g})",
            f"rotate({AXIS:.2f})",
            f"scale({pose.length:g} {pose.width:g})",
            f"rotate({-AXIS:.2f})",
            f"translate({-bx:g} {-by:g})",
        ]
    return " ".join(parts)


def mirror_path(d: str) -> str:
    """Mirror an absolute M/C path of x y pairs about the KAMI axis."""
    nums = re.findall(r"[A-Z]|-?[\d.]+", d)
    out, is_x = [], True
    for tok in nums:
        if tok.isalpha():
            out.append(tok)
            continue
        out.append(f"{MIRROR_X - float(tok):g}" if is_x else tok)
        is_x = not is_x
    return re.sub(r"([A-Z]) ", r"\1", " ".join(out))


def render(base_svg: str, pose: Pose) -> str:
    left = leaf_transform(pose.left, pose)
    right = f"translate({MIRROR_X} 0) scale(-1 1) " + leaf_transform(pose.right, pose)
    uses = (
        f'  <use href="#leaf" transform="{left}"/>\n'
        f'  <use href="#leaf" transform="{right}"/>\n'
    )
    svg, n = LEAF_USES.subn(uses, base_svg)
    if n != 1:
        raise ValueError("base SVG must contain the two leaf <use> lines exactly once")
    if pose.branch:
        if any(svg.count(b) != 2 for b in BRANCHES) or BRANCH_GLINT not in svg:
            raise ValueError("base SVG stem branches differ from BRANCHES")
        svg = svg.replace(BRANCHES[0], pose.branch).replace(BRANCHES[1], mirror_path(pose.branch))
        svg = svg.replace(BRANCH_GLINT, "")
    return svg.replace(
        "<title>Kami – Grundbild (happy)</title>",
        f"<title>Kami – Blattstellung {pose.name} ({pose.symbol} {pose.meaning})</title>",
    )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", type=Path, default=BASE)
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args()
    base_svg = args.base.read_text(encoding="utf-8")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for pose in POSES:
        dst = args.out_dir / f"kami-leaves-{pose.name}.svg"
        dst.write_text(render(base_svg, pose), encoding="utf-8")
        print(dst.relative_to(ROOT) if dst.is_relative_to(ROOT) else dst)


if __name__ == "__main__":
    main()
