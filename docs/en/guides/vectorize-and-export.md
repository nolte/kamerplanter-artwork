---
title: Vectorise and export
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Vectorise and export

How to turn an approved PNG from the render pipeline into a clean SVG under `exports/`. The pipeline stops at the approved PNG; the steps below are manual.

## 1. Crop

Crop the PNG to the target size of the job (`size:` in the manifest, or the checklist in the prompt document). Under `flux-1-schnell` every render is a 1024×1024 square, so 4:3 motifs are cropped here.

## 2. Vectorise

```bash
uv run python scripts/kami/vectorize.py .render/kami/<id>.png --out exports/illustrations/<group>/<name>.svg
```

`vectorize.py` cuts the flat background away, maps every colour onto the palette, and traces an SVG with a `viewBox`. For several inputs, use `--out-dir` instead of `--out`; each input becomes `<stem>.svg`. `--width` sets the raster width used for tracing (default 1536).

App icons are the exception: they stay opaque PNGs and are not vectorised.

## 3. Check the result

Open the SVG on a light and a dark background and compare it with the quality criteria:

- face and arms on the pot, leaves without a face
- only palette colours, dark-green outline
- real transparency, no baked-in background or checkerboard
- no text, numbers, or watermarks
- still recognisable at the smallest target size

## 4. Store and register

1. Name the file after the [naming conventions](../references/naming-conventions.md) and place it under the job's `out:` path.
2. Update the status of the motif in [`prompts/_index.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/prompts/_index.md).
3. Commit the SVG. Raw, unreviewed generations stay in `.render/` and are never committed.

Wiring the asset into an application happens in that application's repository; see [Use the exported assets](use-assets.md).

## Logo and app icons

The logo and the PWA icons are derived from the hand-crafted brand marks `brand/logo@2x.png` and `brand/icon@2x.png`, not generated. A text-to-image model cannot reproduce a pixel-exact brand mark.

## Sources

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md), section "After approval"
