# Illustrations in use

Illustrations that the [`kamerplanter`](https://github.com/nolte/kamerplanter) web frontend
ships today, taken from commit `548cb76d5` and cleaned with `scripts/kami/vectorize.py`.
File names and folders are unchanged, so each file maps back one to one.

All five folders now hold the new vector series from `scripts/kami/errors.py`, `features.py`,
`phases.py` and `states.py`, which write straight into these folders, built
on `characters/kami/reference/base/kami-base.svg`. They replace the shipped images under the same
file names; the cleanup described below was the intermediate step before.

The cleanup keeps every motif and its detail (shading, highlights, drawn structure) and changes:

- colours onto the palette of `characters/kami/KAMI-CHARACTER-REFERENCE.md` §3, each with one
  shade and one light step; the orange pots become terracotta `#8d6e63`, blush cheeks are removed,
- a `viewBox` on every file, so the browser scales it by CSS,
- size: 8.6 MB → 2.8 MB for the 53 files.

The quality findings per image are in
[`analysis/kami-shipped-assets-audit-2026-12.md`](../../analysis/kami-shipped-assets-audit-2026-12.md).

| Folder here | Path in `kamerplanter` | Loaded by | Files |
|---|---|---|---|
| `features/` | `src/frontend/src/assets/brand/illustrations/features/` | `src/frontend/src/assets/brand/illustrations/index.ts` | 27 |
| `onboarding/` | `src/frontend/src/assets/brand/illustrations/onboarding/` | `src/frontend/src/assets/brand/illustrations/index.ts` | 1 |
| `phases/` | `src/frontend/src/assets/brand/illustrations/phases/` | `src/frontend/src/assets/brand/illustrations/index.ts` | 16 |
| `states/` | `src/frontend/src/assets/brand/illustrations/states/` | `src/frontend/src/assets/brand/illustrations/index.ts` | 8 |
| `errors/` | `src/frontend/src/assets/illustrations/errors/` | `src/frontend/src/components/common/ErrorIllustration.tsx` | 9 |
| `devops/` | — (documentation, READMEs, release notes) | — | 9 |

[`android/`](android/README.md) holds a WebP export of 14 of these motifs for
[`kamerplanter-android`](https://github.com/nolte/kamerplanter-android), built with
`task kami:android-illustrations`.

Eight images are new here and not shipped by `kamerplanter` yet; each closes a page group
that had no fitting illustration of its own:

| File | Page group in `kamerplanter` | Replaces |
|---|---|---|
| `features/feature-kami-watering.svg` | `pages/giessprotokoll/`, `pages/standorte/WateringEventListPage.tsx` | `kamiTanks` |
| `features/feature-kami-diary.svg` | `pages/tagebuch/` (diary) | `kamiCare` |
| `states/state-kami-login.svg` | `pages/auth/` (login, registration, password reset) | nothing |
| `states/state-kami-invitation.svg` | `pages/tenants/` (accepting an invitation) | nothing |
| `features/feature-kami-substrates.svg` | `pages/standorte/SubstrateListPage.tsx` | `kamiLocations` |
| `features/feature-kami-garden-planner.svg` | `features/gardenPlanner/` (bed plan, planting, care history) | `kamiStateEmpty` |
| `features/feature-kami-import.svg` | `pages/stammdaten/ImportPage.tsx` | nothing |
| `states/state-kami-offline.svg` | `features/gardenPlanner/offline/OfflineCacheMiss.tsx` | nothing |

To use them, copy them to the paths above and export them from `index.ts`.

`devops/` is not part of the app. Its nine images show the development process, not a
Kamerplanter feature, and are meant for the developer documentation, READMEs and release notes:

| File | Motif |
|---|---|
| `devops-kami-pipeline.svg` | CI pipeline: three green stages, the fourth running |
| `devops-kami-pipeline-failed.svg` | Red pipeline stage; KAMI worried, holding a wrench |
| `devops-kami-test.svg` | Test report with one failing row; KAMI hunts the bug with a magnifier |
| `devops-kami-review.svg` | Code review: KAMI with glasses, a code page and an approving comment |
| `devops-kami-merge.svg` | Git graph: a feature branch merges back into main, which sprouts leaves |
| `devops-kami-release.svg` | Release: a rocket with leaf fins lifts off; KAMI cheers |
| `devops-kami-container.svg` | Container images: stacked shipping containers; KAMI with a hard hat |
| `devops-kami-monitoring.svg` | Monitoring: a screen with a heartbeat line and green status lamps |
| `devops-kami-security.svg` | Dependency security: shield and three packages with update arrows |

The error illustrations (`error-<status>.svg`) do not follow the `<type>-kami-<motif>` naming
convention yet. They keep their names here, so that they still map to their source files.
They are vector compositions in the 3D look, built on
`characters/kami/reference/base/kami-base-3d.svg` (1024×768, 21–29 KB each, with translucent
gradients and contact shadows); rerun `scripts/kami/errors.py` after a change. Features, phases,
states and onboarding use the same look (20–37 KB each). The shipped originals from `548cb76d5`
were vectorized PNGs, and `error-500.svg` was identical to `error-502.svg`; the new series has
a scene of its own for every status code.
