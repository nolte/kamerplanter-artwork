#!/usr/bin/env python3
"""Clean up a KAMI illustration into a palette-true, detailed SVG.

Takes an SVG (rendered first) or a PNG, maps every colour onto the binding
palette of KAMI-CHARACTER-REFERENCE.md §3, cuts the background of a flat PNG
away, re-traces the result with vtracer and writes an SVG with a viewBox.

    uv run python scripts/kami/vectorize.py IN [IN ...] --out-dir DIR [--width 1536]
    uv run python scripts/kami/vectorize.py IN --out FILE.svg

Each palette colour comes with one shade and one light step (`COLORS`), so the
soft inner shading the prompts ask for, highlights and texture survive. The
mapping is role-based, not plain nearest-colour (see `classify`): the orange or
brown pot becomes the terracotta ramp around #8d6e63 by relative lightness, and
blush cheeks are painted over in the pot colour (§3.1 has no blush). Everything
else goes to the perceptually nearest colour.
"""
from __future__ import annotations

import argparse
import io
import re
import sys
from pathlib import Path

import cairosvg
import numpy as np
import vtracer
from PIL import Image, ImageFilter
from scipy import ndimage

PALETTE = [
    # §3.1 body
    "#66bb6a", "#98ee99", "#2e7d32", "#43a047",
    "#8d6e63", "#a1887f", "#6d4c41", "#795548",
    "#000000", "#ffffff", "#1b5e20",
    # §3.3 accents
    "#4fc3f7", "#4dd0e1", "#ffb74d", "#ed6c02", "#d32f2f",
    "#5c6bc0", "#ab47bc", "#ffa726", "#bdbdbd", "#9e9e9e",
]
POT_DARK, POT, POT_LIGHT = "#6d4c41", "#8d6e63", "#a1887f"
SHADE, LIGHT = 0.84, 0.22  # shade: x0.84; light step: 22% toward white


def _hex(rgb) -> str:
    return "#%02x%02x%02x" % tuple(int(round(min(255, max(0, c)))) for c in rgb)


def _steps(h: str) -> list[str]:
    if h in ("#000000", "#ffffff"):
        return []
    rgb = [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    return [_hex([c * SHADE for c in rgb]), _hex([c + (255 - c) * LIGHT for c in rgb])]


# Base palette first, so a base colour has the same index in COLORS as in PALETTE.
COLORS = PALETTE + [x for h in PALETTE for x in _steps(h) if x not in PALETTE]
POT_RAMP = [COLORS.index(h) for h in (POT_DARK, POT, POT_LIGHT)] + [
    COLORS.index(x) for h in (POT_DARK, POT, POT_LIGHT) for x in _steps(h) if x in COLORS]


def _rgb(hexes: list[str]) -> np.ndarray:
    return np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in hexes], dtype=float)


def _lab(rgb: np.ndarray) -> np.ndarray:
    """sRGB (0..255, shape (..., 3)) to CIELAB."""
    c = rgb / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def _hsv(rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    c = rgb / 255.0
    mx, mn = c.max(-1), c.min(-1)
    d = mx - mn
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    with np.errstate(divide="ignore", invalid="ignore"):
        h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
        s = np.where(mx > 0, d / mx, 0)
    return np.nan_to_num(h), s, mx


PAL_RGB = _rgb(COLORS)
PAL_LAB = _lab(PAL_RGB)


def classify(a: np.ndarray) -> np.ndarray:
    """Index into COLORS per pixel of an RGBA array; transparent pixels get len(COLORS).

    1. Every colour goes to its perceptually nearest entry of COLORS; near-black goes to
       black, or to the outline green when it is clearly green.
    2. The pot: colours close in hue to the image's dominant terracotta tone (orange
       or brown) that form a large connected area. Each pot pixel keeps its lightness
       relative to that dominant tone and takes the nearest step of the pot ramp.
       Smaller areas that touch the pot join it: in the pot tone (arms, handles), or
       small and ochre to orange (eye rims, edge shading). Orange props that are
       large or apart from the pot (signs, helmets, dots) keep their own colour.
    3. Blush: reddish spots that the pot surrounds are painted over in the pot colour;
       red props (tomatoes, stop signs) are not surrounded by pot and stay red.
    """
    opaque = a[..., 3] >= 128
    flat = a[..., :3].reshape(-1, 3)
    uniq, inv = np.unique(flat, axis=0, return_inverse=True)
    inv = inv.reshape(a.shape[:2])
    u = uniq.astype(float)
    ulab = _lab(u)
    idx = np.argmin(((ulab[:, None, :] - PAL_LAB[None]) ** 2).sum(-1), axis=1)
    h, s, v = _hsv(u)
    dark = v < 0.3
    greenish = (h > 70) & (h < 170) & (s > 0.3)
    idx = np.where(dark & greenish, COLORS.index("#1b5e20"), np.where(dark, COLORS.index("#000000"), idx))
    cls = idx[inv].astype(np.uint8)
    cls[~opaque] = len(COLORS)
    n_opaque = max(1, int(opaque.sum()))

    potlike_u = (h >= 12) & (h < 33) & (s > 0.4) & (v > 0.35)
    potlike = potlike_u[inv] & opaque
    pot = np.zeros_like(opaque)
    if potlike.any():
        lab = ulab[inv]
        a0, b0 = np.median(lab[potlike, 1]), np.median(lab[potlike, 2])
        near = opaque & (np.hypot(lab[..., 1] - a0, lab[..., 2] - b0) < 20) & (v[inv] > 0.3)
        labels, n = ndimage.label(near, structure=np.ones((3, 3)))
        sizes = ndimage.sum(near, labels, range(1, n + 1))
        keep = np.flatnonzero(sizes >= 0.01 * n_opaque) + 1
        pot = np.isin(labels, keep)
        # Arms and handles drawn in the pot tone touch the pot: they join it.
        touching = np.unique(labels[ndimage.binary_dilation(pot, iterations=3) & near])
        pot = np.isin(labels, touching[touching > 0])
        # Small ochre-to-orange bits on the pot (eye rims, arm stubs, edge shading)
        # join it too; large ones (signs, helmets) are props and stay as they are.
        warm = opaque & ~pot & ((h >= 12) & (h < 45) & (s > 0.3) & (v > 0.3))[inv]
        wl, wn = ndimage.label(warm, structure=np.ones((3, 3)))
        if wn:
            wsizes = ndimage.sum(warm, wl, range(1, wn + 1))
            small = np.flatnonzero(wsizes < 0.005 * n_opaque) + 1
            adjacent = np.unique(wl[ndimage.binary_dilation(pot, iterations=2) & warm])
            pot |= np.isin(wl, np.intersect1d(small, adjacent))
        if pot.any():
            base = np.median(lab[pot, 0])
            target = PAL_LAB[COLORS.index(POT), 0] + (lab[pot, 0] - base)
            ramp_l = PAL_LAB[POT_RAMP, 0]
            cls[pot] = np.array(POT_RAMP)[np.argmin(np.abs(target[:, None] - ramp_l[None]), axis=1)]

    blush_u = ((h < 15) | (h > 335)) & (s > 0.25) & (v > 0.6)
    blush = blush_u[inv] & opaque & ~pot
    if blush.any() and pot.any():
        labels, n = ndimage.label(blush, structure=np.ones((3, 3)))
        for i, sl in enumerate(ndimage.find_objects(labels), start=1):
            comp = labels[sl] == i
            if comp.sum() > 0.02 * n_opaque:
                continue
            pad = tuple(slice(max(0, x.start - 4), x.stop + 4) for x in sl)
            region = labels[pad] == i
            ring = ndimage.binary_dilation(region, iterations=4) & ~region
            if ring.any() and pot[pad][ring].mean() >= 0.5:
                cls[pad][region] = COLORS.index(POT)
    return cls


def load(path: Path, width: int) -> Image.Image:
    if path.suffix.lower() == ".svg":
        return Image.open(io.BytesIO(cairosvg.svg2png(url=str(path), output_width=width))).convert("RGBA")
    img = Image.open(path).convert("RGBA")
    if img.width != width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    return img


def cut_background(img: Image.Image, tolerance: int = 24) -> Image.Image:
    """Make the flat background of an opaque render transparent (the part touching the border)."""
    a = np.array(img)
    if a[..., 3].min() < 250:
        return img
    rgb = a[..., :3].astype(int)
    bg = np.median(np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]]), axis=0)
    near = np.abs(rgb - bg).max(-1) <= tolerance
    labels, _ = ndimage.label(near)
    border = np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))
    a[np.isin(labels, border[border > 0]), 3] = 0
    return Image.fromarray(a)


def quantize(img: Image.Image) -> Image.Image:
    """Snap every opaque pixel to the palette; alpha becomes 0 or 255.

    The mode filter runs on palette indices (transparent is its own class), so it
    removes the anti-aliasing fringe without inventing colours.
    """
    a = np.array(img)
    cls = classify(a)
    cls = np.array(Image.fromarray(cls, "L").filter(ImageFilter.ModeFilter(5)))
    out = np.zeros_like(a)
    solid = cls < len(COLORS)
    out[solid, :3] = PAL_RGB.astype(np.uint8)[cls[solid]]
    out[solid, 3] = 255
    return Image.fromarray(out)


def trace(img: Image.Image) -> str:
    cfg = vtracer.Config(
        mode="spline", hierarchical="stacked", filter_speckle=4, color_precision=8,
        layer_difference=4, corner_threshold=45, length_threshold=3.5, splice_threshold=45,
        path_precision=2,
    )
    return cfg.convert_pixels(img.tobytes(), img.width, img.height)


def finish(svg: str, width: int, height: int, out_w: int, out_h: int) -> str:
    """Snap fills to the palette, drop the generator comment, set a viewBox."""
    pal = PAL_RGB

    def snap(m: re.Match) -> str:
        c = np.array([int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4)], dtype=float)
        return 'fill="%s"' % COLORS[int(np.argmin(((pal - c) ** 2).sum(-1)))]

    svg = re.sub(r'fill="#([0-9A-Fa-f]{6})"', snap, svg)
    svg = re.sub(r"<!--.*?-->\s*", "", svg, flags=re.S)
    svg = re.sub(r"<svg\b[^>]*>",
                 f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
                 f'width="{out_w}" height="{out_h}">', svg, count=1)
    return svg


def vectorize(src: Path, dst: Path, width: int = 1536) -> dict:
    img = load(src, width)
    src_w, src_h = _intrinsic_size(src, img)
    img = quantize(cut_background(img))
    svg = finish(trace(img), img.width, img.height, src_w, src_h)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(svg)
    fills = set(re.findall(r'fill="(#[0-9a-f]{6})"', svg))
    return {"paths": svg.count("<path"), "colors": len(fills), "bytes": dst.stat().st_size}


def _intrinsic_size(src: Path, rendered: Image.Image) -> tuple[int, int]:
    if src.suffix.lower() == ".svg":
        head = re.search(r"<svg\b[^>]*>", src.read_text(errors="replace"))
        w = re.search(r'\bwidth="(\d+)', head.group(0)) if head else None
        h = re.search(r'\bheight="(\d+)', head.group(0)) if head else None
        if w and h:
            return int(w.group(1)), int(h.group(1))
    return Image.open(src).size if src.suffix.lower() != ".svg" else rendered.size


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("inputs", nargs="+", type=Path)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--out", type=Path, help="output SVG (single input only)")
    g.add_argument("--out-dir", type=Path, help="write <stem>.svg per input here")
    p.add_argument("--width", type=int, default=1536, help="raster width used for tracing")
    a = p.parse_args(argv)
    if a.out and len(a.inputs) != 1:
        p.error("--out takes exactly one input")
    for src in a.inputs:
        dst = a.out or a.out_dir / (src.stem + ".svg")
        r = vectorize(src, dst, a.width)
        print(f"{src} -> {dst}  paths={r['paths']} colors={r['colors']} kb={r['bytes'] // 1024}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
