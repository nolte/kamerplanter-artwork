---
title: Your first asset
audience: [contributor]
content_mode: tutorial
track: developer-docs
last_updated: 2026-12-26
---

# Your first asset

In this tutorial you set up the repository, run the tests, and compose one Kami illustration as an SVG. It takes about five minutes and needs no credentials.

## 1. Clone and install

```bash
git clone https://github.com/nolte/kamerplanter-artwork.git
cd kamerplanter-artwork
uv sync
```

`uv sync` creates `.venv/` and installs the pipeline dependencies together with the test tools.

## 2. Run the tests

```bash
task test
```

All tests pass. They cover the render state machine and every composed illustration series.

## 3. Compose one illustration

The illustrations under `exports/illustrations/` are drawn by scripts, not by an image generator. Compose the "page not found" image:

```bash
uv run python scripts/kami/errors.py --only 404
```

The script prints the path it wrote, `exports/illustrations/errors/error-404.svg`. Open the file in a browser: Kami looks around with a magnifying glass.

<img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/errors/error-404.svg" width="320" alt="Kami searching with a magnifying glass, the 404 illustration">

## 4. Confirm nothing changed

```bash
git status --short exports/
```

The command prints nothing. The scripts are deterministic, so composing an unchanged motif reproduces the committed file exactly. That is how you later tell an intended change from an accidental one.

## 5. Look at the render jobs

A second, separate path generates images with a text-to-image model. Its job list needs no credentials to read:

```bash
task kami:status
```

You see one line per job from `prompts/_generation-manifest.yaml` with its state. On a fresh clone every job is `pending`, because render state lives in the uncommitted `.render/kami/` folder.

## Where to go next

- Change or add a composed illustration: [Compose illustrations](../guides/compose-illustrations.md)
- Generate images with FLUX and review them: [Render and review images](../guides/render-and-review.md)
- Learn the rules every image must follow: [Kami character reference](../references/kami-character.md)
