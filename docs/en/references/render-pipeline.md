---
title: Render pipeline
audience: [contributor]
content_mode: reference
track: developer-docs
last_updated: 2026-12-26
---

# Render pipeline

Commands, manifest fields, and job states of the image render and review pipeline. For the procedure, see [Render and review images](../guides/render-and-review.md).

## Task targets

| Target | Action |
|---|---|
| `task test` | run the unit tests; pass pytest arguments after `--` |
| `task kami:status` | show the state of every render job |
| `task kami:generate` | generate pending and rejected jobs; pass options after `--` |
| `task kami:worklist` | emit the images awaiting review as JSON |
| `task docs` | build this site strictly |
| `task docs:serve` | serve this site with live reload |
| `task docs:lock` | regenerate `docs/requirements.lock.txt` |

## `render.py`

Call it as `uv run python scripts/kami/render.py <command>`. Global options: `--manifest` (job manifest, default `prompts/_generation-manifest.yaml`) and `--render-dir`.

| Command | Options | Effect |
|---|---|---|
| `status` | `-v`, `--verbose` | validate the manifest and print the per-job state |
| `generate` | `--only <regex>`, `--provider`, `--model`, `--max-attempts`, `--dry-run`, `--force` | generate every `pending` or `rejected` job |
| `worklist` | `--json` | list images awaiting review |
| `verdict` | `--id`, `--status approved\|rejected`, `--score`, `--note` | record a reviewer verdict for one job |

## Job states

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> generated: generate
    generated --> approved: verdict approved
    generated --> rejected: verdict rejected
    rejected --> generated: generate, new seed
    rejected --> blocked: attempts exhausted
    approved --> [*]
    blocked --> [*]
```

| State | Meaning |
|---|---|
| `pending` | never generated |
| `generated` | image exists and awaits review; `generate` leaves it alone |
| `approved` | passed the review; `generate` leaves it alone |
| `rejected` | failed the review; the next `generate` re-rolls it |
| `blocked` | `max_attempts` rejections reached; needs a human |

A job whose reference or base image does not exist yet is reported as `WAIT` and stays `pending`.

## Manifest

[`prompts/_generation-manifest.yaml`](https://github.com/nolte/kamerplanter-artwork/blob/develop/prompts/_generation-manifest.yaml) is the source of truth for generation.

### `defaults`

| Key | Value | Meaning |
|---|---|---|
| `provider` | `cloudflare` | provider when a job sets none |
| `model` | unset | Cloudflare model; unset means `flux-1-schnell` |
| `base_seed` | `4200` | attempt N uses seed `base_seed + N` |
| `max_attempts` | `3` | rejections before a job becomes `blocked` |
| `render_dir` | `.render/kami` | PNGs and `render-state.json` |
| `anatomy_anchor` | text | prepended to every prompt; encodes the face-on-pot rule |

### Job fields

| Field | Meaning |
|---|---|
| `id` | unique job id; `--only` matches against it |
| `gap` | audit gap or work package the job belongs to |
| `variant`, `emotion`, `pose` | what the reviewer checks the image against |
| `size` | final asset target, for the legibility judgement; not a generation parameter |
| `out` | target path of the finished asset |
| `prompt` | inline, FLUX-normalised prompt |
| `doc`, `motif_heading` | alternative to `prompt`: take the prompt from a section of a prompt document |
| `provider`, `model` | per-job override |
| `width`, `height` | generation size; honoured by `flux-2-klein-4b` and `pollinations` only |
| `ref_images` | up to four reference images; needs `cloudflare` with `flux-2-klein-4b` |
| `compose` | draw arms onto an armless base image instead of generating; `base`, `arms`, optional `prop` and `rotate` |

## Providers and models

| Provider | Model | Size | Notes |
|---|---|---|---|
| `cloudflare` | `flux-1-schnell` (default) | always 1024×1024 | free daily quota, Apache-2.0 weights |
| `cloudflare` | `flux-2-klein-4b` | honours `width`/`height` | free daily quota, accepts reference images |
| `gemini` | `gemini-3.1-flash-image` | — | billing required, embeds a SynthID watermark |
| `pollinations` | FLUX | honours `width`/`height` | no credentials, output licence unsettled |

## Environment variables

| Variable | Needed for |
|---|---|
| `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` | provider `cloudflare` |
| `GEMINI_API_KEY` | provider `gemini` |
| `POLLINATIONS_API_TOKEN` | optional, removes the watermark |
| `NOLTE_MEDIA_ROOT` | path to the `nolte-media` plugin when it is not at the default location |

## Not render jobs

| Asset | Reason | Source instead |
|---|---|---|
| Logo and app icons | a model cannot reproduce a pixel-exact brand mark | derived from `brand/` |
| Sidebar navigation icons | need simple glyphs at about 24 px | the application keeps its own icon set |
| Tank fill levels | a numeric state renders as literal text | parametric SVG |
| Composed series | deterministic and consistent arms | `scripts/kami/*.py` |

## Sources

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md)
- [`scripts/kami/render.py`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/render.py)
