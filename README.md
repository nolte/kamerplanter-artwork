# Kamerplanter Artwork

![Kami painting a landscape outdoors at an easel](exports/banner/kamerplanter-artwork-banner.svg)

Central home for the visual design foundations of [Kamerplanter](https://github.com/nolte/kamerplanter):
brand values, the character reference for the mascot **Kami**, style rules, prompt documents,
and approved source assets.

**Goal:** generate icons and images of the highest possible quality from one authoritative
source, so they look the same across every channel — web app, PWA, Android, the Home Assistant
integration, documentation, and social media.

---

## Contents

- [Why a separate repository?](#why-a-separate-repository)
- [Repository layout](#repository-layout)
- [Design foundations](#design-foundations)
- [Workflow: from brief to asset](#workflow-from-brief-to-asset)
- [Quality criteria](#quality-criteria)
- [Naming conventions](#naming-conventions)
- [Consuming repositories](#consuming-repositories)
- [Kamerplanter ecosystem](#kamerplanter-ecosystem)
- [License](#license)

---

## Why a separate repository?

The artwork foundations used to be scattered: the character reference and prompt documents
lived in `kamerplanter/spec/design/`, raw generations in a separate image folder, and finished
icons in each application repository. That causes drift — the same motif in slightly different
colors, proportions, or styles.

This repository is the **single source of truth** for everything that defines how Kamerplanter
looks. Application repositories consume only finished, approved exports.

## Repository layout

```text
kamerplanter-artwork/
├── brand/            # Brand core: visual identity requirements, logo, palette, typography
├── characters/
│   └── kami/         # Kami character reference: anatomy, palette, emotions, sizes
│       └── reference/  # Approved reference images (model sheet + usecase outfits)
├── style/            # Style rules that apply to every motif (design guide)
├── prompts/          # Generator-ready prompt documents per motif, register, render manifest
├── analysis/         # Audits that derive which assets are missing
├── exports/          # Files the applications take over (icons, illustrations)
├── scripts/kami/     # Vector composition of the illustrations, FLUX render pipeline
├── tests/            # Unit tests for the render pipeline
└── .claude/agents/   # kami-image-reviewer: Claude-vision conformance check per image
```

| Path | Content |
|---|---|
| [`brand/UI-NFR-009_Visual-Identity-Brand-Design.md`](brand/UI-NFR-009_Visual-Identity-Brand-Design.md) | Requirements for logo, app icon, illustration style, and color system |
| [`style/design-guide.md`](style/design-guide.md) | Generator-agnostic design guide for all visual assets |
| [`style/icon-registry.yaml`](style/icon-registry.yaml) | Shared concept-to-icon map for all apps: MDI glyph, emoji, Kami illustration, and color per concept and growth phase |
| [`characters/kami/KAMI-CHARACTER-REFERENCE.md`](characters/kami/KAMI-CHARACTER-REFERENCE.md) | Binding Kami reference — **must be applied to every generation** |
| [`prompts/_index.md`](prompts/_index.md) | Register: prompt document ↔ motif ↔ target asset ↔ status ↔ audit gap |
| [`prompts/_generation-manifest.yaml`](prompts/_generation-manifest.yaml) | Machine-readable render jobs with FLUX-normalised prompts |
| [`prompts/midjourney-prompts.md`](prompts/midjourney-prompts.md) | Original Midjourney prompts for logo and identity variants |
| `prompts/*-kami-*.md` | One prompt document per motif or motif series |
| [`analysis/kami-illustration-audit-2026-07.md`](analysis/kami-illustration-audit-2026-07.md) | Illustration audit with the prioritised gaps G-01…G-17 |
| [`analysis/kami-shipped-assets-audit-2026-12.md`](analysis/kami-shipped-assets-audit-2026-12.md) | Quality audit of every shipped icon and illustration against the Kami reference v1.3 |
| [`brand/logo@2x.png`](brand/logo@2x.png), [`brand/icon@2x.png`](brand/icon@2x.png) | Canonical brand mark (512×512, transparent); app icons and the logo are derived from it |
| [`exports/icons/`](exports/icons/README.md) | Icons currently shipped by `kamerplanter` (PWA icons, docs logo) with their target paths |
| [`exports/icons/android/`](exports/icons/android/README.md) | Adaptive launcher icon for `kamerplanter-android` (foreground, monochrome layer, background colour) and the registry glyphs as vector drawables |
| `exports/banner/` | README banners and square tiles of all Kamerplanter repositories (`kamerplanter`, `-android`, `-ha`, `-goose`, `-appliance`, `-infrastructure`, `-artwork`) and the ecosystem table `ecosystem.md` built from the tiles, composed by `scripts/kami/banner.py` |
| `exports/social/` | Social previews (1280×640 PNG, with the project name) of all Kamerplanter repositories, to upload under *Settings → Social preview*; rendered by `scripts/kami/banner.py --social` |
| `brand/fonts/` | Quicksand, the brand typeface for lettering in generated images (SIL Open Font License, see `OFL.txt`) |
| [`exports/illustrations/`](exports/illustrations/README.md) | Illustrations currently shipped by the `kamerplanter` frontend (features, phases, states, onboarding, errors) |
| [`scripts/kami/README.md`](scripts/kami/README.md) | Render pipeline: providers, models, prerequisites, review loop |
| [`.claude/agents/kami-image-reviewer.md`](.claude/agents/kami-image-reviewer.md) | Reviewer agent that approves or rejects one generated image |

The illustrations under `exports/illustrations/` are generated directly there by the vector
scripts in `scripts/kami/`. Raw, unreviewed FLUX generations do not belong in this repository.

The design documents are written in German. They were copied from the `kamerplanter`
repository; paths such as `src/frontend/…` or `docs/…` inside them still refer to that
repository.

## Design foundations

The binding rules come from `UI-NFR-009`, the design guide, and the Kami character reference.
In short:

### Guiding theme: "nature meets technology"

A modern flat comic style with depth: clear, rounded outlines, flat color fills, soft shadows,
a warm and lively palette. Playful, yet professional — never a children's toy.

### Kami — the mascot

A friendly **terracotta flower pot with a face**, with a seedling of two leaves growing out of it.

- The face (two round eyes with glints, a small smile) and the arms sit **on the pot**.
- The leaves are plain foliage with a central vein — **never a face on the leaves**. This is the
  most common generation error.
- Proportions: leaves about 45 %, stem 10–15 %, pot 35–40 % of the total height.
- Built from simple geometric shapes; target below 25 paths per SVG.

### Color palette (excerpt)

| Element | Hex |
|---|---|
| Leaves base / highlight / shadow | `#66bb6a` / `#98ee99` / `#2e7d32` |
| Stem | `#43a047` |
| Pot base / decor stripe / shadow | `#8d6e63` / `#a1887f` / `#6d4c41` |
| Soil | `#795548` |
| Outline, light mode | `#1b5e20` |
| Outline, dark mode | `#c8e6c9` |

Outlines are always dark or light green — pure black only in the monochrome variant. Accent
colors (water, nutrient solution, sunlight, warning, bloom, harvest …) are reserved for props.

### Size simplification

Icons are not simply scaled down; each size gets its own level of detail:

| Size | Level of detail |
|---|---|
| 512 px and up | Full detail, about 25 paths |
| 256 px | Reduced highlights and shadows |
| 128 px | Single-color fills, eyes as dots |
| 64 px | Silhouettes, no arms, no mouth |
| 32 px and below | Basic shape only: two leaves and a trapezoid pot |

## Workflow: from brief to asset

```mermaid
flowchart LR
    A[Brief] --> B[Prompt in prompts/]
    B --> C[Generation]
    C --> D{Review against<br/>character reference}
    D -- rejected --> C
    D -- approved --> E[Remove background &<br/>vectorise]
    E --> G[File in exports/]
```

1. **Brief** — define motif, placement, target size, and emotion.
2. **Prompt** — add a prompt document under `prompts/` and register it in `prompts/_index.md`.
   Always apply the character reference and the style rules in full. Phrase prompts per
   generator: FLUX has no negative-prompt channel, so avoidances must be written as positive
   phrasing (see `prompts/_generation-manifest.yaml`).
3. **Generation** — produce several seeds instead of patching a single result
   (`task kami:generate`).
4. **Review** — check every image against anatomy, palette, outline, and the avoid list
   (`kami-image-reviewer` agent). Rejected images are regenerated with a new seed.
5. **Background removal and vectorisation** — remove fake transparency (checkerboard
   background), vectorise with `vtracer`, clean up paths and snap colors to the palette.
6. **Store the file** — put the approved SVG under its target path in `exports/`.

The illustrations under `exports/illustrations/` skip steps 3 to 5: `scripts/kami/errors.py`,
`features.py`, `phases.py` and `states.py` compose them as vectors from the base drawing and
write them there directly.

### Running the render pipeline

The pipeline needs [uv](https://docs.astral.sh/uv/), [Task](https://taskfile.dev/), and a
local checkout of the `nolte-media` plugin. Credentials and providers are described in
[`scripts/kami/README.md`](scripts/kami/README.md).

```bash
task kami:status                          # job states, no credentials needed
task kami:generate -- --dry-run           # preview the resolved prompts
task kami:generate -- --only 'ref-emotion'   # regex over job ids
task kami:worklist                        # images awaiting review, for kami-image-reviewer
task test                                 # unit tests
```

Generated PNGs and the per-job state land in `.render/kami/` and are not committed. The
pipeline stops at an approved PNG; background removal, vectorisation, and placing the file
in `exports/` follow the steps above.

## Quality criteria

An asset is approved when it:

- [ ] matches the Kami anatomy (face and arms on the pot, leaves without a face),
- [ ] uses only colors from the defined palette,
- [ ] uses the matching outline system for light or dark mode,
- [ ] has real transparency (no baked-in background),
- [ ] is a clean SVG within the path budget of its target size,
- [ ] contains no text, numbers, or watermarks,
- [ ] is still recognisable at its smallest target size.

## Naming conventions

File names are lowercase and hyphenated, following `<type>-kami-<motif>[-<variant>].<ext>`:

| Type | Example |
|---|---|
| App icon | `icon-kami-512.png`, `icon-kami-192-maskable.png` |
| Logo | `logo-kami-horizontal.svg`, `logo-kami-mono-white.svg` |
| Navigation icon | `nav-kami-dashboard.svg` |
| Illustration | `illustration-kami-willkommen.svg` |
| State | `state-kami-empty.svg`, `state-kami-loading.svg` |
| Feature | `feature-kami-tankmanagement.svg` |
| Growth phase | `timeline-kami-phase-flushing.svg` |

Dark-mode variants get the suffix `-dark`.

## Consuming repositories

| Repository | Usage |
|---|---|
| [`kamerplanter`](https://github.com/nolte/kamerplanter) | Web frontend, PWA icons, documentation |
| `kamerplanter-android` | App icons, adaptive icons |
| `kamerplanter-ha` | Home Assistant integration icon and banners |

Application repositories take files from `exports/` only and do not modify them
locally. Corrections happen here and are distributed from here.

## Kamerplanter ecosystem

The repositories that make up Kamerplanter, each with its Kami tile:

<!-- kamerplanter-ecosystem:start -->
| | Project |
|---|---|
| <a href="https://github.com/nolte/kamerplanter"><img src="exports/banner/kamerplanter-tile.svg" width="96" height="96" alt="Kamerplanter"></a> | **[kamerplanter](https://github.com/nolte/kamerplanter)**<br>The plant lifecycle management system itself: plan, grow, care for and harvest plants, from seed to harvest. |
| <a href="https://github.com/nolte/kamerplanter-ha"><img src="exports/banner/kamerplanter-ha-tile.svg" width="96" height="96" alt="Kamerplanter Home Assistant"></a> | **[kamerplanter-ha](https://github.com/nolte/kamerplanter-ha)**<br>Custom integration that brings plants, tanks and care tasks from Kamerplanter into Home Assistant. |
| <a href="https://github.com/nolte/kamerplanter-android"><img src="exports/banner/kamerplanter-android-tile.svg" width="96" height="96" alt="Kamerplanter Android"></a> | **[kamerplanter-android](https://github.com/nolte/kamerplanter-android)**<br>Native Android companion app: capture pest photos with a USB/UVC microscope and upload them to Kamerplanter. |
| <a href="https://github.com/nolte/kamerplanter-goose"><img src="exports/banner/kamerplanter-goose-tile.svg" width="96" height="96" alt="Kamerplanter Goose"></a> | **[kamerplanter-goose](https://github.com/nolte/kamerplanter-goose)**<br>Shareable Goose recipes that wire the Kamerplanter and Home Assistant MCP servers into repeatable plant-care runs. |
| <a href="https://github.com/nolte/kamerplanter-appliance"><img src="exports/banner/kamerplanter-appliance-tile.svg" width="96" height="96" alt="Kamerplanter Appliance"></a> | **[kamerplanter-appliance](https://github.com/nolte/kamerplanter-appliance)**<br>Bootable, self-updating appliance that runs Kamerplanter on Proxmox VE, hosted servers and mini PCs. |
| <a href="https://github.com/nolte/kamerplanter-infrastructure"><img src="exports/banner/kamerplanter-infrastructure-tile.svg" width="96" height="96" alt="Kamerplanter Infrastructure"></a> | **[kamerplanter-infrastructure](https://github.com/nolte/kamerplanter-infrastructure)**<br>Terraform modules and scripts that deploy the Kamerplanter appliance on Proxmox VE and hosting providers. |
| <a href="https://github.com/nolte/kamerplanter-artwork"><img src="exports/banner/kamerplanter-artwork-tile.svg" width="96" height="96" alt="Kamerplanter Artwork"></a> | **[kamerplanter-artwork](https://github.com/nolte/kamerplanter-artwork)**<br>Kami, the mascot: character reference, illustrations, icons and the banners of all Kamerplanter repositories. |
<!-- kamerplanter-ecosystem:end -->

## License

[MIT](LICENSE) © 2026 nolte
