---
title: Asset-Katalog
audience: [user, contributor]
content_mode: reference
track: user-docs
last_updated: 2026-12-26
---

# Asset-Katalog

Alles unter [`exports/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports), was Anwendungs-Repositories übernehmen. Die Vorschauen zeigen eine Auswahl; die Ordnerliste auf GitHub zeigt jede Datei.

## Illustrationen

| Ordner | Dateien | Muster | Format |
|---|---:|---|---|
| [`illustrations/features/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/features) | 27 | `feature-kami-<name>.svg` | 4:3, transparent |
| [`illustrations/phases/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/phases) | 16 | `timeline-kami-phase-<name>.svg` | 1024×1024, transparent |
| [`illustrations/states/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/states) | 8 | `state-kami-<name>.svg` | quadratisch oder 4:3, transparent |
| [`illustrations/onboarding/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/onboarding) | 1 | `illustration-kami-willkommen.svg` | 4:3, transparent |
| [`illustrations/errors/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/errors) | 9 | `error-<status>.svg` | 1024×768, transparent |
| [`illustrations/devops/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports/illustrations/devops) | 9 | `devops-kami-<name>.svg` | 4:3, transparent |

### Features

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-dashboard.svg" width="150" alt="Dashboard"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tanks.svg" width="150" alt="Tanks"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-harvest.svg" width="150" alt="Harvest"> |
|---|---|---|
| `feature-kami-dashboard.svg` | `feature-kami-tanks.svg` | `feature-kami-harvest.svg` |

### Wachstumsphasen

`climbing`, `curing`, `dormancy`, `drying`, `flowering`, `flushing`, `germination`, `harvest`, `juvenile`, `leaf-phase`, `mature`, `ripening`, `seedling`, `senescence`, `short-day-induction`, `vegetative`.

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-germination.svg" width="150" alt="Germination"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-flowering.svg" width="150" alt="Flowering"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-harvest.svg" width="150" alt="Harvest"> |
|---|---|---|
| `timeline-kami-phase-germination.svg` | `timeline-kami-phase-flowering.svg` | `timeline-kami-phase-harvest.svg` |

### Zustände

`celebration`, `dashboard-empty`, `dashboard-welcome`, `empty`, `invitation`, `loading`, `login`, `offline`.

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/states/state-kami-empty.svg" width="150" alt="Empty"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/states/state-kami-loading.svg" width="150" alt="Loading"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/states/state-kami-celebration.svg" width="150" alt="Celebration"> |
|---|---|---|
| `state-kami-empty.svg` | `state-kami-loading.svg` | `state-kami-celebration.svg` |

### HTTP-Fehler

Statuscodes 400, 401, 403, 404, 408, 429, 500, 502 und 503.

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/errors/error-404.svg" width="150" alt="404"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/errors/error-500.svg" width="150" alt="500"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/errors/error-503.svg" width="150" alt="503"> |
|---|---|---|
| `error-404.svg` | `error-500.svg` | `error-503.svg` |

### Entwicklungsprozess

`container`, `merge`, `monitoring`, `pipeline`, `pipeline-failed`, `release`, `review`, `security`, `test`. Gedacht für Dokumentation außerhalb der Anwendung.

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/devops/devops-kami-pipeline.svg" width="150" alt="Pipeline"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/devops/devops-kami-review.svg" width="150" alt="Review"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/devops/devops-kami-release.svg" width="150" alt="Release"> |
|---|---|---|
| `devops-kami-pipeline.svg` | `devops-kami-review.svg` | `devops-kami-release.svg` |

### Android-Export

Android unterstützt SVG nicht nativ. Die Motive, für die die Android-App einen Platz hat, gibt es deshalb zusätzlich als WebP: verlustbehaftet mit Qualität 90 und Alphakanal, 240 dp breit, die Höhe folgt der Quelle (quadratisch oder 4:3), eine Datei je Dichte.

| Ordner | Dateien | Muster | Format |
|---|---:|---|---|
| `illustrations/android/drawable-<density>/` | 14 je Dichte | `state_kami_empty.webp`, `error_503.webp`, `feature_kami_care.webp` | WebP, 240 bis 960 px breit, transparent |

Die Dichten sind `mdpi`, `hdpi`, `xhdpi`, `xxhdpi` und `xxxhdpi`. Die Dateien entstehen mit `task kami:android-illustrations` aus den SVGs und werden nie von Hand konvertiert. Ein Vector Drawable scheidet aus: Die Verläufe nutzen Bounding-Box-Einheiten und elliptische Radialverläufe, die das Format nicht verlustfrei abbilden kann. [`exports/illustrations/android/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/illustrations/android/README.md) ordnet jedes Motiv seinem App-Zustand zu.

## Icons

| Datei | Größe | Einsatz |
|---|---|---|
| `icons/icon-kami-192.png` | 192×192 | PWA-Manifest, `apple-touch-icon` |
| `icons/icon-kami-512.png` | 512×512 | PWA-Manifest |
| `icons/icon-kami-512-maskable.png` | 512×512 | PWA-Manifest, `purpose: maskable` |
| `icons/logo-kami.svg` | 514×614 | Logo der Dokumentation |
| `icons/android/` | 108 bis 432 px je Dichte | adaptives Launcher-Icon der Android-App: Vordergrund, einfarbige Ebene, Hintergrundfarbe |
| `icons/android/drawable/ic_mdi_<name>.xml` | 24 dp | ein Vector Drawable je Glyphe des [Icon-Sets](icon-set.md), von der App eingefärbt |

Die genauen Zielpfade in `kamerplanter` stehen in [`exports/icons/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/README.md). Das Android-Icon entsteht mit `task kami:android-icon`; [`exports/icons/android/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/android/README.md) beschreibt die Ebenen und die Einbindung in die App. Die Glyphen-Drawables entstehen mit `task kami:android-glyphs` aus `style/icon-registry.yaml`; dasselbe README nennt die Namensregel und die Lizenz. Die kanonischen Markenzeichen, aus denen die Icons abgeleitet sind, heißen `brand/logo@2x.png` und `brand/icon@2x.png`.

## Banner, Kacheln und Social Previews

Ein Satz je Repository: `kamerplanter`, `kamerplanter-ha`, `kamerplanter-android`, `kamerplanter-goose`, `kamerplanter-appliance`, `kamerplanter-infrastructure`, `kamerplanter-artwork`.

| Datei | Größe | Einsatz |
|---|---|---|
| `banner/<repository>-banner.svg` | 1600×560 | README-Banner |
| `banner/<repository>-tile.svg` | 560×560 | Ökosystem-Tabelle |
| `banner/ecosystem.md` | — | Ökosystem-Tabelle zum Einbetten in ein README |
| `social/<repository>-social.png` | 1280×640 | *Settings → Social preview* |

| <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner/kamerplanter-tile.svg" width="120" alt="kamerplanter"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner/kamerplanter-ha-tile.svg" width="120" alt="kamerplanter-ha"> | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner/kamerplanter-artwork-tile.svg" width="120" alt="kamerplanter-artwork"> |
|---|---|---|
| `kamerplanter-tile.svg` | `kamerplanter-ha-tile.svg` | `kamerplanter-artwork-tile.svg` |

## Quellen

- [`exports/illustrations/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/illustrations/README.md)
- [`exports/icons/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/README.md)
