"""Wilted leaf colours for KAMI: yellowing, wilting and dried-up leaves.

Each stage recolours only the leaf group of a base SVG (kami-base-3d.svg or a leaf shape from
leaf_shapes.py): every green of the leaf maps to a yellowed or browned tone of the same role,
later stages add brown spots and a dry edge and turn the stem olive or brown. Pot, face and
arms stay as drawn; the leaf poses of leaves.py still apply.

    uv run python scripts/kami/leaf_wilt.py [--out-dir DIR]
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

from compose import BASE_3D
from leaf_shapes import LEAF_GROUP, at

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "characters/kami/reference/leaves/wilted"

# Leaf greens of kami-base-3d.svg and leaf_shapes.py by role.
ROLES = {
    "#4caf50": "base", "#66bb6a": "lit", "#81c784": "lit2", "#98ee99": "highlight",
    "#e8f5e9": "stripe", "#aed581": "tip", "#43a047": "shadow", "#2e7d32": "deep",
    "#256b29": "deeper", "#c8f7c5": "contour", "#a5d6a7": "vein_light", "#388e3c": "twig",
    "#1b5e20": "outline",
}
# Stem greens of kami-base-3d.svg (outline, body, light line, inner line, glint, bud, bud line).
STEM_GREENS = ("#1b5e20", "#43a047", "#7cc47f", "#2e7d32", "#c8f7c5", "#98ee99", "#66bb6a")


@dataclass(frozen=True)
class Stage:
    name: str
    label: str
    colors: dict[str, str]
    spots: tuple[tuple[float, float, float], ...] = ()  # (t, v, radius) in leaf lengths
    spot_color: str = "#8d6e63"
    dry_edge: str | None = None  # colour of the crisp band along the edge
    stem: tuple[str, ...] = ()  # replacements for STEM_GREENS; empty keeps the green stem


STAGES = [
    Stage("vergilbt", "vergilbt (Chlorose)", {
        "base": "#c0ca33", "lit": "#cddc39", "lit2": "#dce775", "highlight": "#f0f4c3",
        "stripe": "#fffde7", "tip": "#d9a441", "shadow": "#afb42b", "deep": "#7c8a1f",
        "deeper": "#6b6416", "contour": "#f9fbe7", "vein_light": "#e6ee9c", "twig": "#9e9d24",
        "outline": "#1b5e20",
    }),
    Stage("welk", "welk (gelbbraun, Flecken)", {
        "base": "#d4a84b", "lit": "#e0bb5e", "lit2": "#e8c97a", "highlight": "#f3e0a8",
        "stripe": "#fff3d6", "tip": "#a1662f", "shadow": "#b98a3a", "deep": "#8d6e2f",
        "deeper": "#6d5426", "contour": "#fbeacc", "vein_light": "#f0d9a0", "twig": "#9c7a35",
        "outline": "#4e5d1e",
    }, spots=((0.42, -0.12, 0.035), (0.6, 0.1, 0.025), (0.74, -0.06, 0.02), (0.3, 0.14, 0.018)),
        spot_color="#8d5a2b", stem=("#33501c", "#8a9a3b", "#b9c46a", "#6b7a2a", "#dfe5b0", "#c9b458", "#a8963f")),
    Stage("vertrocknet", "vertrocknet (braun, trockener Rand)", {
        "base": "#b07a4a", "lit": "#c08a56", "lit2": "#cc9c6a", "highlight": "#e0c09c",
        "stripe": "#f2e1cc", "tip": "#6d4c41", "shadow": "#946038", "deep": "#6d4c41",
        "deeper": "#5d4037", "contour": "#f0dcc4", "vein_light": "#d9b48e", "twig": "#7b5236",
        "outline": "#5d4037",
    }, spots=((0.36, -0.14, 0.04), (0.55, 0.12, 0.03), (0.72, -0.08, 0.028), (0.22, 0.08, 0.02), (0.86, 0.04, 0.02)),
        spot_color="#5d4037", dry_edge="#6d4c41",
        stem=("#4e342e", "#8d6e4f", "#b59575", "#6d4c41", "#d7c0a6", "#a1887f", "#8d6e63")),
]

CLIP_END = '</g>\n      <use href="#leaf-shape" fill="url(#g-leaf)"/>'
_HEX = re.compile(r"#[0-9a-fA-F]{6}\b")


def blemishes(stage: Stage) -> str:
    """Spots and dry edge, drawn last inside the leaf clip."""
    out = []
    if stage.dry_edge:
        out.append(f'<use href="#leaf-shape" fill="none" stroke="{stage.dry_edge}" stroke-width="30" opacity="0.85"/>')
    for t, v, r in stage.spots:
        (x, y), rr = at(t, v), r * 400
        out.append(
            f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rr:.1f}" ry="{rr * 0.8:.1f}" fill="{stage.spot_color}" opacity="0.8"/>'
            f'<ellipse cx="{x - rr * 0.25:.1f}" cy="{y - rr * 0.2:.1f}" rx="{rr * 0.45:.1f}" ry="{rr * 0.35:.1f}" fill="{stage.colors["deeper"]}" opacity="0.6"/>'
        )
    return "".join(out)


def render(base_svg: str, stage: Stage) -> str:
    def recolor(m: re.Match) -> str:
        group = _HEX.sub(lambda c: stage.colors.get(ROLES.get(c[0].lower(), ""), c[0]), m[0])
        if CLIP_END not in group:
            raise ValueError("leaf group lacks the clipped detail block")
        return group.replace(CLIP_END, blemishes(stage) + CLIP_END, 1)

    svg, n = LEAF_GROUP.subn(recolor, base_svg)
    if n != 1:
        raise ValueError("base SVG must define the #leaf group exactly once")
    if stage.stem:
        start, end = svg.index("  <!-- STEM"), svg.index("  <!-- soil heaped")
        swap = dict(zip(STEM_GREENS, stage.stem))
        svg = svg[:start] + _HEX.sub(lambda c: swap.get(c[0].lower(), c[0]), svg[start:end]) + svg[end:]
    return re.sub(r"<title>([^<]*)</title>", lambda m: f"<title>{m[1]} – Blaetter {stage.label}</title>", svg, count=1)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args()
    base_svg = BASE_3D.read_text(encoding="utf-8")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for stage in STAGES:
        dst = args.out_dir / f"kami-leaves-{stage.name}.svg"
        dst.write_text(render(base_svg, stage), encoding="utf-8")
        print(dst.relative_to(ROOT) if dst.is_relative_to(ROOT) else dst)


if __name__ == "__main__":
    main()
