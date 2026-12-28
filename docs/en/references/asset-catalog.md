---
title: Asset catalog
audience: [user, contributor]
content_mode: reference
track: user-docs
last_updated: 2026-12-26
---

# Asset catalog

Everything under [`exports/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports) that application repositories take over. Previews show a selection; the folder listing on GitHub shows every file.

## Illustrations

| Folder | Files | Pattern | Format |
|---|---:|---|---|
| [`illustrations/features/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/features) | 27 | `feature-kami-<name>.svg` | 4:3, transparent |
| [`illustrations/phases/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/phases) | 16 | `timeline-kami-phase-<name>.svg` | 1024×1024, transparent |
| [`illustrations/states/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/states) | 8 | `state-kami-<name>.svg` | square or 4:3, transparent |
| [`illustrations/onboarding/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/onboarding) | 1 | `illustration-kami-willkommen.svg` | 4:3, transparent |
| [`illustrations/errors/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/errors) | 9 | `error-<status>.svg` | 1024×768, transparent |
| [`illustrations/devops/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/devops) | 9 | `devops-kami-<name>.svg` | 4:3, transparent |

### Features

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-dashboard.svg" width="150" alt="Dashboard"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tanks.svg" width="150" alt="Tanks"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-harvest.svg" width="150" alt="Harvest"> |
|---|---|---|
| `feature-kami-dashboard.svg` | `feature-kami-tanks.svg` | `feature-kami-harvest.svg` |

### Growth phases

`climbing`, `curing`, `dormancy`, `drying`, `flowering`, `flushing`, `germination`, `harvest`, `juvenile`, `leaf-phase`, `mature`, `ripening`, `seedling`, `senescence`, `short-day-induction`, `vegetative`.

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-germination.svg" width="150" alt="Germination"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-flowering.svg" width="150" alt="Flowering"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-harvest.svg" width="150" alt="Harvest"> |
|---|---|---|
| `timeline-kami-phase-germination.svg` | `timeline-kami-phase-flowering.svg` | `timeline-kami-phase-harvest.svg` |

### States

`celebration`, `dashboard-empty`, `dashboard-welcome`, `empty`, `invitation`, `loading`, `login`, `offline`.

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/states/state-kami-empty.svg" width="150" alt="Empty"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/states/state-kami-loading.svg" width="150" alt="Loading"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/states/state-kami-celebration.svg" width="150" alt="Celebration"> |
|---|---|---|
| `state-kami-empty.svg` | `state-kami-loading.svg` | `state-kami-celebration.svg` |

### HTTP errors

Status codes 400, 401, 403, 404, 408, 429, 500, 502, and 503.

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/errors/error-404.svg" width="150" alt="404"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/errors/error-500.svg" width="150" alt="500"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/errors/error-503.svg" width="150" alt="503"> |
|---|---|---|
| `error-404.svg` | `error-500.svg` | `error-503.svg` |

### Development process

`container`, `merge`, `monitoring`, `pipeline`, `pipeline-failed`, `release`, `review`, `security`, `test`. Meant for documentation outside the application.

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/devops/devops-kami-pipeline.svg" width="150" alt="Pipeline"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/devops/devops-kami-review.svg" width="150" alt="Review"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/devops/devops-kami-release.svg" width="150" alt="Release"> |
|---|---|---|
| `devops-kami-pipeline.svg` | `devops-kami-review.svg` | `devops-kami-release.svg` |

### Android export

Android has no native SVG support, so the motifs the Android app has a place for are also exported as WebP: lossy at quality 90 with alpha, 240 dp wide with the height following the source (square or 4:3), one file per density.

| Folder | Files | Pattern | Format |
|---|---:|---|---|
| `illustrations/android/drawable-<density>/` | 14 per density | `state_kami_empty.webp`, `error_503.webp`, `feature_kami_care.webp` | WebP, 240 to 960 px wide, transparent |

The densities are `mdpi`, `hdpi`, `xhdpi`, `xxhdpi` and `xxxhdpi`. The files are built from the SVGs with `task kami:android-illustrations`, never converted by hand. A vector drawable was ruled out: the gradients use bounding-box units and elliptical radial gradients, which the format cannot express without loss. [`exports/illustrations/android/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/illustrations/android/README.md) maps each motif to its app state.

## Icons

| File | Size | Use |
|---|---|---|
| `icons/icon-kami-192.png` | 192×192 | PWA manifest, `apple-touch-icon` |
| `icons/icon-kami-512.png` | 512×512 | PWA manifest |
| `icons/icon-kami-512-maskable.png` | 512×512 | PWA manifest, `purpose: maskable` |
| `icons/logo-kami.svg` | 514×614 | documentation logo |
| `icons/android/` | 108 to 432 px per density | adaptive launcher icon of the Android app: foreground, monochrome layer, background colour |
| `icons/android/drawable/ic_mdi_<name>.xml` | 24 dp | one vector drawable per glyph of the [icon set](icon-set.md), tinted by the app |

The exact target paths in `kamerplanter` are listed in [`exports/icons/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/README.md). The Android icon is built with `task kami:android-icon`; [`exports/icons/android/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/android/README.md) describes the layers and how the app uses them. The glyph drawables are built with `task kami:android-glyphs` from `style/icon-registry.yaml`; the same README states the naming rule and the license. The canonical brand marks the icons derive from are `brand/logo@2x.png` and `brand/icon@2x.png`.

## Banners, tiles, and social previews

One set per repository: `kamerplanter`, `kamerplanter-ha`, `kamerplanter-android`, `kamerplanter-goose`, `kamerplanter-appliance`, `kamerplanter-infrastructure`, `kamerplanter-artwork`.

| File | Size | Use |
|---|---|---|
| `banner/<repository>-banner.svg` | 1600×560 | README banner |
| `banner/<repository>-tile.svg` | 560×560 | ecosystem table |
| `banner/ecosystem.md` | — | ecosystem table to embed in a README |
| `social/<repository>-social.png` | 1280×640 | *Settings → Social preview* |

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner/kamerplanter-tile.svg" width="120" alt="kamerplanter"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner/kamerplanter-ha-tile.svg" width="120" alt="kamerplanter-ha"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner/kamerplanter-artwork-tile.svg" width="120" alt="kamerplanter-artwork"> |
|---|---|---|
| `kamerplanter-tile.svg` | `kamerplanter-ha-tile.svg` | `kamerplanter-artwork-tile.svg` |

## Sources

- [`exports/illustrations/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/illustrations/README.md)
- [`exports/icons/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/README.md)
