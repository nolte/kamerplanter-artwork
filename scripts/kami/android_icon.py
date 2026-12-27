#!/usr/bin/env python3
"""Derive the Android adaptive launcher icon from the brand mark.

    uv run python scripts/kami/android_icon.py [--out exports/icons/android]

Reads ``brand/icon@2x.png`` (Kami, transparent) and writes an Android ``res``
tree: the foreground and the monochrome layer in the five densities, the
background colour and the two ``adaptive-icon`` resources.

An adaptive icon is a 108 dp canvas of which a launcher shows a masked part;
only a circle of 66 dp is guaranteed to stay visible. Kami is scaled so that
the smallest circle around the figure fits that safe zone, and is centred on
that circle rather than on the bounding box.

The monochrome layer (themed icons, Android 13+) is the figure as a stencil:
every colour fill is solid, the dark outline is cut out. The outline between
leaves, pot and face stays visible as a gap; the arms, drawn as outline only,
drop out, as the app-icon prompts ask for small sizes.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "brand" / "icon@2x.png"

CANVAS_DP = 108
SAFE_DP = 66          # diameter every launcher mask keeps visible
FIT_DP = 62           # diameter the figure is fitted to; 2 dp cover pixel rounding at mdpi
BACKGROUND = "#f5f5f5"  # brand background of the PWA icons
DENSITIES = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}

# Luminance below OUTLINE[0] is outline (#1b5e20 and the eyes), above
# OUTLINE[1] is fill; the darkest fill, the stem, sits near 75.
OUTLINE = (52.0, 68.0)
GAP_GROW = 3  # px at source size: widens the cut-out lines so they survive 48 dp

ADAPTIVE_XML = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background" />
    <foreground android:drawable="@mipmap/ic_launcher_foreground" />
    <monochrome android:drawable="@mipmap/ic_launcher_monochrome" />
</adaptive-icon>
"""

COLOR_XML = f"""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">{BACKGROUND}</color>
</resources>
"""


def enclosing_circle(points: np.ndarray, rounds: int = 2000) -> tuple[np.ndarray, float]:
    """Smallest circle around `points` (N×2), by Bădoiu–Clarkson iteration."""
    centre = points.mean(axis=0)
    for i in range(1, rounds + 1):
        far = points[np.argmax(((points - centre) ** 2).sum(axis=1))]
        centre = centre + (far - centre) / (i + 1)
    return centre, float(np.sqrt(((points - centre) ** 2).sum(axis=1).max()))


def figure_circle(image: Image.Image) -> tuple[np.ndarray, float]:
    """Centre (x, y) and radius of the smallest circle around the opaque figure."""
    alpha = np.asarray(image.getchannel("A"))
    ys, xs = np.nonzero(alpha > 32)
    return enclosing_circle(np.column_stack([xs, ys]).astype(float))


def stencil(image: Image.Image) -> Image.Image:
    """The figure as white with alpha: fills solid, outline cut out."""
    rgba = np.asarray(image).astype(float)
    luminance = rgba[..., :3] @ np.array([0.299, 0.587, 0.114])
    fill = np.clip((luminance - OUTLINE[0]) / (OUTLINE[1] - OUTLINE[0]), 0, 1)
    fill_image = Image.fromarray((fill * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(GAP_GROW))
    alpha = np.asarray(fill_image).astype(float) / 255 * rgba[..., 3]
    out = np.full(rgba.shape, 255, dtype=np.uint8)
    out[..., 3] = alpha.round().astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def layer(image: Image.Image, centre: np.ndarray, radius: float, size: int) -> Image.Image:
    """`image` on a transparent size×size canvas, its circle fitted to the safe zone."""
    scale = (FIT_DP / CANVAS_DP * size / 2) / radius
    width, height = (max(1, round(d * scale)) for d in image.size)
    # Resize premultiplied, otherwise the colour of transparent pixels bleeds in.
    scaled = image.convert("RGBa").resize((width, height), Image.LANCZOS).convert("RGBA")
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    left = round(size / 2 - centre[0] * width / image.width)
    top = round(size / 2 - centre[1] * height / image.height)
    canvas.alpha_composite(scaled, (left, top))
    return canvas


def build(out: Path) -> list[Path]:
    source = Image.open(SOURCE).convert("RGBA")
    centre, radius = figure_circle(source)
    layers = {"ic_launcher_foreground": source, "ic_launcher_monochrome": stencil(source)}
    written: list[Path] = []

    def write(path: Path, text: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        written.append(path)

    for density, factor in DENSITIES.items():
        size = round(CANVAS_DP * factor)
        for name, image in layers.items():
            path = out / f"mipmap-{density}" / f"{name}.png"
            path.parent.mkdir(parents=True, exist_ok=True)
            layer(image, centre, radius, size).save(path, optimize=True)
            written.append(path)
    for name in ("ic_launcher", "ic_launcher_round"):
        write(out / "mipmap-anydpi-v26" / f"{name}.xml", ADAPTIVE_XML)
    write(out / "values" / "ic_launcher_background.xml", COLOR_XML)
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "exports" / "icons" / "android")
    args = parser.parse_args()
    for path in build(args.out):
        print(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)


if __name__ == "__main__":
    main()
