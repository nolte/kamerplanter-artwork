---
title: Namenskonventionen
audience: [user, contributor]
content_mode: reference
track: developer-docs
last_updated: 2026-12-26
---

# Namenskonventionen

Dateinamen sind kleingeschrieben, mit Bindestrichen getrennt und folgen einem Muster:

```text
<typ>-kami-<motiv>[-<variante>].<ext>
```

| Typ | Präfix | Beispiel |
|---|---|---|
| App-Icon | `icon-kami-` | `icon-kami-512.png`, `icon-kami-512-maskable.png` |
| Logo | `logo-kami` | `logo-kami.svg`, `logo-kami-mono-white.svg` |
| Navigations-Icon | `nav-kami-` | `nav-kami-dashboard.svg` |
| Illustration | `illustration-kami-` | `illustration-kami-willkommen.svg` |
| Zustand | `state-kami-` | `state-kami-empty.svg`, `state-kami-loading.svg` |
| Feature | `feature-kami-` | `feature-kami-tanks.svg` |
| Wachstumsphase | `timeline-kami-phase-` | `timeline-kami-phase-flushing.svg` |
| Entwicklungsprozess | `devops-kami-` | `devops-kami-pipeline.svg` |

## Ausnahmen

| Muster | Verwendet für |
|---|---|
| `error-<status>.svg` | HTTP-Fehler-Illustrationen |
| `<repository>-banner.svg`, `<repository>-tile.svg`, `<repository>-social.png` | Banner, Kacheln und Social Previews je Repository |
| `ref-<gruppe>-<name>.png` | Referenzbilder unter `characters/kami/reference/` |

## Varianten

- Dark-Mode-Varianten erhalten das Suffix `-dark`. Die transparenten Illustrationen haben keine dunkle Variante; eine Datei dient beiden Themes.
- Motivnamen sind englisch; einige etablierte deutsche Namen bleiben, etwa `willkommen`, `glossar` und `ueberwinterung`.

## Prompt-Dokumente

Prompt-Dokumente unter `prompts/` tragen dasselbe Präfix wie das Asset, das sie beschreiben, zum Beispiel `illustration-kami-empty-state.md` oder `timeline-kami-phasen.md`. Dateien, die mit `_` beginnen, sind Register, keine Prompts.
