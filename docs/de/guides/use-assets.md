---
title: Exportierte Assets verwenden
audience: [user]
content_mode: how-to
track: user-docs
last_updated: 2026-12-26
---

# Exportierte Assets verwenden

So übernimmst du ein fertiges Asset in ein Anwendungs-Repository.

## Datei auswählen

Alles, was zur Übernahme gedacht ist, liegt unter [`exports/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports). Der [Asset-Katalog](../references/asset-catalog.md) führt jeden Ordner mit Vorschaubildern auf.

| Ordner | Inhalt |
|---|---|
| `exports/icons/` | PWA-Icons und das Doku-Logo |
| `exports/icons/android/` | Launcher-Icon und die Glyphen des Icon-Sets als Vector Drawables für die Android-App |
| `exports/illustrations/` | Features, Wachstumsphasen, Zustände, Onboarding, HTTP-Fehler, Entwicklungsprozess |
| `exports/illustrations/android/` | die Motive, die die Android-App nutzt, als WebP je Dichte |
| `exports/banner/` | README-Banner und quadratische Kacheln je Repository |
| `exports/social/` | Social Previews (1280×640 PNG) je Repository |

## Kopieren, nicht bearbeiten

1. Kopiere die Datei an ihren Zielpfad in deinem Repository. Für die Icons nennt [`exports/icons/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/README.md) die genauen Zielpfade in `kamerplanter`.
2. Lass die Datei byte-identisch. Färbe sie lokal nicht um, beschneide und optimiere sie nicht.
3. Stimmt etwas mit einem Asset nicht, eröffne ein Issue oder einen Pull Request in diesem Repository. Die Korrektur entsteht hier und wird von hier verteilt.

## Android

Android kann die SVG-Illustrationen nicht darstellen. Kopiere die Ordner `drawable-<density>` aus `exports/illustrations/android/` nach `app/src/main/res/` und sprich ein Motiv als `R.drawable.state_kami_empty` an. [`exports/illustrations/android/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/illustrations/android/README.md) listet die Motive. Das Launcher-Icon liegt unter `exports/icons/android/`.

Auch die Material-Design-Icons-Namen des [Icon-Sets](../references/icon-set.md) kann die App nicht verwenden. Kopiere `exports/icons/android/drawable/` nach `app/src/main/res/`: Die Glyphe `watering-can` heißt dort `R.drawable.ic_mdi_watering_can`. [`exports/icons/android/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/android/README.md) nennt die Regel und die Lizenz.

## Verlinken statt kopieren

README-Banner und Ökosystem-Kacheln lassen sich direkt vom Branch `develop` laden. Eine neu gerenderte Datei erreicht so jedes README, ohne dass sich im anderen Repository etwas ändert:

```markdown
![Kamerplanter](https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner/kamerplanter-banner.svg)
```

Die fertige Ökosystem-Tabelle für ein README ist [`exports/banner/ecosystem.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/banner/ecosystem.md); kopiere den Block zwischen den Markern `kamerplanter-ecosystem`.

## Helle und dunkle Themes

Die Illustrationen sind transparent und haben eine dunkelgrüne Kontur, die auf hellem wie dunklem Hintergrund lesbar ist. Deshalb gibt es je Motiv nur eine Datei. Aus demselben Grund sitzen die Banner auf einer eigenen abgerundeten Hintergrundkarte.

## Lizenz

Die Assets stehen unter der [MIT-Lizenz](https://github.com/nolte/kamerplanter-artwork/blob/develop/LICENSE). Die Schrift Quicksand unter `brand/fonts/` steht unter der SIL Open Font License.
