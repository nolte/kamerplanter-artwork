---
title: Naming conventions
audience: [user, contributor]
content_mode: reference
track: developer-docs
last_updated: 2026-12-26
---

# Naming conventions

File names are lowercase and hyphenated and follow one pattern:

```text
<type>-kami-<motif>[-<variant>].<ext>
```

| Type | Prefix | Example |
|---|---|---|
| App icon | `icon-kami-` | `icon-kami-512.png`, `icon-kami-512-maskable.png` |
| Logo | `logo-kami` | `logo-kami.svg`, `logo-kami-mono-white.svg` |
| Navigation icon | `nav-kami-` | `nav-kami-dashboard.svg` |
| Illustration | `illustration-kami-` | `illustration-kami-willkommen.svg` |
| State | `state-kami-` | `state-kami-empty.svg`, `state-kami-loading.svg` |
| Feature | `feature-kami-` | `feature-kami-tanks.svg` |
| Growth phase | `timeline-kami-phase-` | `timeline-kami-phase-flushing.svg` |
| Development process | `devops-kami-` | `devops-kami-pipeline.svg` |

## Exceptions

| Pattern | Used for |
|---|---|
| `error-<status>.svg` | HTTP error illustrations |
| `<repository>-banner.svg`, `<repository>-tile.svg`, `<repository>-social.png` | per-repository banners, tiles, and social previews |
| `ref-<group>-<name>.png` | reference images under `characters/kami/reference/` |

## Variants

- Dark-mode variants get the suffix `-dark`. The transparent illustrations have no dark variant; one file serves both themes.
- Motif names are English, with a few established German names kept as they are, such as `willkommen`, `glossar`, and `ueberwinterung`.

## Prompt documents

Prompt documents under `prompts/` use the same prefix as the asset they describe, for example `illustration-kami-empty-state.md` or `timeline-kami-phasen.md`. Files starting with `_` are registers, not prompts.
