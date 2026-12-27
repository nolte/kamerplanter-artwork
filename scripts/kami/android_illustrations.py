#!/usr/bin/env python3
"""Export the Kami illustrations the Android app uses as WebP per density.

    uv run python scripts/kami/android_illustrations.py [--out exports/illustrations/android]

Renders each SVG in ``MOTIFS`` and writes an Android ``res`` tree:
``drawable-<density>/<name>.webp`` in the five densities, transparent.

WebP rather than vector drawable: the gradients of the motifs use bounding-box
units and are elliptical on non-square shapes, which a vector drawable cannot
express without loss.

Every motif is 240 dp wide and keeps the aspect ratio of its source: square
sources become 240×240 dp, 4:3 sources 240×180 dp.
"""
from __future__ import annotations

import argparse
import io
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SOURCES = ROOT / "exports" / "illustrations"

# Relative to SOURCES, without the .svg suffix.
MOTIFS = (
    "states/state-kami-empty",
    "states/state-kami-loading",
    "states/state-kami-offline",
    "states/state-kami-login",
    "states/state-kami-invitation",
    "errors/error-401",
    "errors/error-403",
    "errors/error-503",
    "features/feature-kami-care",
    "features/feature-kami-tasks",
    "features/feature-kami-plants",
    "features/feature-kami-diary",
    "features/feature-kami-ipm",
    "features/feature-kami-ki-recognition",
)

WIDTH_DP = 240
DENSITIES = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
WEBP = {"quality": 90, "alpha_quality": 100, "method": 5}


def source_path(motif: str) -> Path:
    return SOURCES / f"{motif}.svg"


def resource_name(motif: str) -> str:
    """Android resource name: the file stem with underscores for hyphens."""
    return Path(motif).name.replace("-", "_")


def render(source: Path, width: int) -> Image.Image:
    """`source` as RGBA at `width` px, height from its aspect ratio."""
    png = cairosvg.svg2png(url=str(source), output_width=width)
    return Image.open(io.BytesIO(png)).convert("RGBA")


def build(out: Path) -> list[Path]:
    missing = [str(source_path(m)) for m in MOTIFS if not source_path(m).is_file()]
    if missing:
        raise FileNotFoundError(f"missing illustration sources: {', '.join(missing)}")
    written: list[Path] = []
    # Encoding takes nearly all of the time and Pillow releases the GIL for it.
    with ThreadPoolExecutor() as pool:
        jobs = []
        for density, factor in DENSITIES.items():
            folder = out / f"drawable-{density}"
            folder.mkdir(parents=True, exist_ok=True)
            for motif in MOTIFS:
                path = folder / f"{resource_name(motif)}.webp"
                image = render(source_path(motif), round(WIDTH_DP * factor))
                jobs.append(pool.submit(image.save, path, "WEBP", **WEBP))
                written.append(path)
        for job in jobs:
            job.result()  # re-raises a failed write
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=SOURCES / "android")
    args = parser.parse_args()
    for path in build(args.out):
        print(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)


if __name__ == "__main__":
    main()
