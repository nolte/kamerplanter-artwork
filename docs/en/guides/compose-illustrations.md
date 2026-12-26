---
title: Compose illustrations
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Compose illustrations

How to draw or change an illustration in one of the scripted SVG series.

## Find the script

Each series has one script under `scripts/kami/`. All of them write straight into `exports/illustrations/`; there is no second copy to keep in sync.

| Script | Series | Output | Format |
|---|---|---|---|
| `errors.py` | 9 HTTP error pages | `errors/error-<status>.svg` | 1024×768 |
| `features.py` | 27 feature illustrations | `features/feature-kami-<name>.svg` | 4:3 |
| `phases.py` | 16 growth phases | `phases/timeline-kami-phase-<name>.svg` | 1024×1024 |
| `states.py` | 8 states and the onboarding hero | `states/state-kami-<name>.svg`, `onboarding/` | square or 4:3 |
| `devops.py` | 9 development-process images | `devops/devops-kami-<name>.svg` | 4:3 |

## Re-render a motif

Every script takes `--only` with a comma-separated list of motif names:

```bash
uv run python scripts/kami/features.py --only dashboard,care
uv run python scripts/kami/phases.py --only germination,flowering
```

Without `--only` the script renders its whole series.

## Change a motif

1. Open the series script and find the function for the motif.
2. Build Kami with the shared builder in `compose.py`: `kami()` combines the base drawing with a leaf pose, an emotion face, and two drawn arms. In `phases.py`, pass `foliage=` to replace stem and leaves with the phase plant.
3. Draw props from simple shapes and use only palette colours; see [Kami character reference](../references/kami-character.md).
4. Re-render the motif and open the SVG in a browser.
5. Run `task test`. The tests check each series for the expected files, sizes, and the shared look.
6. Review the change with `git diff --stat exports/`. Only the motifs you touched should differ.

## Add a motif to a series

Add the drawing function and register it in the `SCENES` table of the same script, then extend the matching test under `tests/`. Name the file after the [naming conventions](../references/naming-conventions.md).

## Change the base drawing

`characters/kami/reference/base/kami-base.svg` is the hand-drawn base. After editing it, rebuild the derived leaf variants and then every series:

```bash
uv run python scripts/kami/leaves.py        # six leaf poses
uv run python scripts/kami/leaf_shapes.py   # six leaf outlines
uv run python scripts/kami/leaf_wilt.py     # three wilting stages
```

## The 3D look

All composed series use `kami-base-3d.svg` with translucent light and shade on props and a contact shadow under standing objects. This is a deliberate exception to the "no gradients" rule of the character reference and applies to the composed series only.

## Sources

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md), section "Vector base and leaf poses"
