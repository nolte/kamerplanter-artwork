---
title: References
audience: [user, contributor]
content_mode: meta
track: developer-docs
last_updated: 2026-12-26
---

# References

Lookup pages. The binding design documents themselves are written in German and live next to the assets; these pages summarise them and point to the source.

| Reference | Content |
|---|---|
| [Kami character reference](kami-character.md) | anatomy, palette, emotions, size levels, avoid list |
| [Asset catalog](asset-catalog.md) | every export folder with previews |
| [Icon set](icon-set.md) | glyph, emoji, illustration, and color per concept and growth phase, for all applications |
| [Naming conventions](naming-conventions.md) | file-name pattern per asset type |
| [Render pipeline](render-pipeline.md) | commands, manifest fields, job states, providers |

## Source documents

| Document | Role |
|---|---|
| [`characters/kami/KAMI-CHARACTER-REFERENCE.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/characters/kami/KAMI-CHARACTER-REFERENCE.md) | binding Kami reference, applied to every generation |
| [`style/design-guide.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/style/design-guide.md) | generator-agnostic design guide for all visual assets |
| [`style/icon-registry.yaml`](https://github.com/nolte/kamerplanter-artwork/blob/develop/style/icon-registry.yaml) | shared concept-to-icon map for all apps: MDI glyph, emoji, Kami illustration, and color per concept and growth phase |
| [`brand/UI-NFR-009_Visual-Identity-Brand-Design.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/brand/UI-NFR-009_Visual-Identity-Brand-Design.md) | requirements for logo, app icon, illustration style, colour system |
| [`prompts/_index.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/prompts/_index.md) | register: prompt document, motif, target asset, status, audit gap |
| [`prompts/_generation-manifest.yaml`](https://github.com/nolte/kamerplanter-artwork/blob/develop/prompts/_generation-manifest.yaml) | machine-readable render jobs |
| [`analysis/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/analysis) | audits that derive which assets are missing or off-reference |

Paths such as `src/frontend/…` inside the German documents refer to the `kamerplanter` repository, from which they were copied.
