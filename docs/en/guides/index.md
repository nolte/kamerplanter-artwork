---
title: Guides
audience: [user, contributor]
content_mode: meta
track: developer-docs
last_updated: 2026-12-26
---

# Guides

Task-oriented how-tos. Each guide assumes you have completed [Your first asset](../getting-started/first-asset.md), except the first one, which is written for people who only consume assets.

| Guide | Use it when you want to … |
|---|---|
| [Use the exported assets](use-assets.md) | take an icon, illustration, or banner into an application repository |
| [Compose illustrations](compose-illustrations.md) | draw or change one of the scripted SVG series |
| [Render and review images](render-and-review.md) | generate images with FLUX and gate them through the reviewer |
| [Vectorise and export](vectorize-and-export.md) | turn an approved PNG into a clean SVG under `exports/` |
| [Banners and social previews](banners-and-social.md) | re-render README banners, tiles, and social previews |
| [Build and publish the docs](build-docs.md) | work on this documentation site |

## The two production paths

An asset reaches `exports/` on one of two paths. Composed series skip generation and review entirely.

```mermaid
flowchart LR
    A[Brief] --> B{Motif fits a<br/>scripted series?}
    B -- yes --> C[Compose as SVG<br/>scripts/kami/*.py]
    B -- no --> D[Prompt document<br/>and manifest job]
    D --> E[Generate with FLUX]
    E --> F{Review against<br/>character reference}
    F -- rejected --> E
    F -- approved --> G[Vectorise]
    C --> H[File in exports/]
    G --> H
```
