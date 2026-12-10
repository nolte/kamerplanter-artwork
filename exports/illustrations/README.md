# Illustrations in use

Illustrations that the [`kamerplanter`](https://github.com/nolte/kamerplanter) web frontend
ships today, taken from commit `548cb76d5` and cleaned with `scripts/kami/vectorize.py`.
File names and folders are unchanged, so each file maps back one to one.

All five folders now hold the new vector series from `scripts/kami/errors.py`, `features.py`,
`phases.py` and `states.py` (copies of the matching folders under `sources/illustrations/`), built
on `characters/kami/reference/base/kami-base.svg`. They replace the shipped images under the same
file names; the cleanup described below was the intermediate step before.

The cleanup keeps every motif and its detail (shading, highlights, drawn structure) and changes:

- colours onto the palette of `characters/kami/KAMI-CHARACTER-REFERENCE.md` §3, each with one
  shade and one light step; the orange pots become terracotta `#8d6e63`, blush cheeks are removed,
- a `viewBox` on every file, so the browser scales it by CSS,
- size: 8.6 MB → 2.8 MB for the 53 files.

The quality findings per image are in
[`analysis/kami-shipped-assets-audit-2026-12.md`](../../analysis/kami-shipped-assets-audit-2026-12.md).

They live under `exports/` and not under `sources/`: the render jobs in
`prompts/_generation-manifest.yaml` write new masters to `sources/illustrations/…` with the
same file names, and the shipped versions here must not collide with those.

| Folder here | Path in `kamerplanter` | Loaded by | Files |
|---|---|---|---|
| `features/` | `src/frontend/src/assets/brand/illustrations/features/` | `src/frontend/src/assets/brand/illustrations/index.ts` | 22 |
| `onboarding/` | `src/frontend/src/assets/brand/illustrations/onboarding/` | `src/frontend/src/assets/brand/illustrations/index.ts` | 1 |
| `phases/` | `src/frontend/src/assets/brand/illustrations/phases/` | `src/frontend/src/assets/brand/illustrations/index.ts` | 16 |
| `states/` | `src/frontend/src/assets/brand/illustrations/states/` | `src/frontend/src/assets/brand/illustrations/index.ts` | 5 |
| `errors/` | `src/frontend/src/assets/illustrations/errors/` | `src/frontend/src/components/common/ErrorIllustration.tsx` | 9 |

The error illustrations (`error-<status>.svg`) do not follow the `<type>-kami-<motif>` naming
convention yet. They keep their names here, so that they still map to their source files.
They are the new vector compositions built on `characters/kami/reference/base/kami-base.svg`
(1024×768, 11–17 KB each), copied from `sources/illustrations/errors/`; rerun
`scripts/kami/errors.py` and copy again after a change. The shipped originals from `548cb76d5`
were vectorized PNGs, and `error-500.svg` was identical to `error-502.svg`; the new series has
a scene of its own for every status code.
