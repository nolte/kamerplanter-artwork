# KAMI image render + auto-review pipeline

Turns the KAMI graphic-prompt docs under `prompts/` (authored for kamerplanter issue #593)
into generated images via the **`nolte-media`** plugin, and gates every image
through an **automatic Claude-vision conformance review** against
`characters/kami/KAMI-CHARACTER-REFERENCE.md`, regenerating rejected images until they
pass or a per-job attempt budget is hit.

```
manifest ──> render.py generate ──> images (.render/kami/) ──> kami-image-reviewer
   ▲                                                                   │ verdict
   └──────────────── regenerate (fresh seed) ◀── rejected ────────────┘
```

## Components

| File | Role |
|------|------|
| `prompts/_generation-manifest.yaml` | **Machine SSOT.** Every render job (id, gap, variant, emotion, pose, size, out) + its FLUX prompt (inline, or a `doc:`+`motif_heading:` reference into a prompt-doc). |
| `scripts/kami/render.py` | Deterministic driver: resolves prompts, calls the nolte-media generator, tracks per-job state, applies reviewer verdicts, regenerates rejects with a fresh seed. Never judges conformance itself. |
| `.claude/agents/kami-image-reviewer.md` | The Claude-vision reviewer: checks ONE PNG against the KAMI reference (§3 palette, §3.2 outline, §4.2 emotion, §5 size, §6 composition, §8 avoid) and writes a verdict back via `render.py verdict`. |

## Model / provider (nolte-media check)

The generator is nolte-media `skills/image-generate/scripts/image_generate.py`. Providers:

| Provider | Model (`--model`) | Cost | Notes |
|----------|-------------------|------|-------|
| **`cloudflare`** (default) | **`flux-1-schnell`** (default) — `@cf/black-forest-labs/flux-1-schnell` | **Free** (10k neurons/day, no card) | Apache-2.0 weights, no watermark, no feed. **Ignores width/height → always 1024² square**; the tool warns on stderr when a job asks for another size. |
| `cloudflare` | `flux-2-klein-4b` — `@cf/black-forest-labs/flux-2-klein-4b` | **Free** (same 10k neurons/day budget, no card) | Apache-2.0 weights, no watermark, no feed. **Honours width/height**; accepts up to four `--ref-image` inputs. |
| `gemini` | `gemini-3.1-flash-image` | **Billing required** (free quota = 0) | Best mascot fidelity, embeds a SynthID watermark. Replaces `gemini-2.5-flash-image`, which shuts down 2026-10-02. |
| `pollinations` | FLUX | Free, auth-free | Output licence unsettled; honours width/height. |

The licence is a property of the **model ID**, not of the `cloudflare` provider:
nolte-media offers exactly the two Apache-2.0 FLUX models above.

### Choosing the FLUX model

The Cloudflare model is resolved like the provider — a job's own `model:` wins over
the run-wide value, which is `--model` or else the manifest's `defaults.model`:

```yaml
defaults:
  model: flux-2-klein-4b     # optional; unset = the tool default flux-1-schnell
jobs:
  - id: hero-4x3
    model: flux-2-klein-4b   # optional per-job override
    width: 1024
    height: 768
```

```bash
python3 scripts/kami/render.py generate --model flux-2-klein-4b --only 'hero'
```

### Reference images (`ref_images:`)

A job may list up to four repo-relative reference images; `render.py` passes each
as `--ref-image`. This needs `provider: cloudflare` + `model: flux-2-klein-4b`
(otherwise the job fails with a clear error). If a listed file does not exist yet —
typically an upstream reference image still awaiting approval — the job is reported
as `WAIT` and stays `pending`, without counting as a failure.

```yaml
  - id: ref-usecase-watering
    model: flux-2-klein-4b
    ref_images: [brand/logo@2x.png, characters/kami/reference/turnaround/ref-turnaround-front.png]
```

### Composed jobs (`compose:`)

A job with `compose:` is not sent to any generator: `scripts/kami/arms.py` finds
the terracotta pot in an armless KAMI image and draws exactly two arms as thick dark-green
strokes with a round ball hand (reference §2.2) — the only way to get one identical arm style, since
FLUX invents a new one per image and duplicates the arms of armed references.

```yaml
  - id: ref-pose-wave
    compose:
      base: characters/kami/reference/base/ref-base-armless.png
      arms:                       # Bezier control points after the arm root,
        left: [[0.10, -0.12], [0.13, -0.32]]          # pot-height units,
        right: [[0.22, 0.02], [0.30, 0.30], [0.24, 0.50]]  # x outward, y up
      # prop: crate               # optional held prop
      # rotate: 15                # optional tilt, degrees counter-clockwise
```

A side may say `reach` instead of control points: the base image then shows a
prop floating beside the pot on that side, and the arm is drawn to it so the ball
hand lands on the prop's edge nearest the pot. KAMI is found as one connected
figure (pot, outfit, leaves); the prop is the largest separate object on that side,
or — when it touches a leaf — the largest non-green part of the figure beside the
pot. Held-prop usecases use this with an armless FLUX job as base:

```yaml
  - id: ref-usecase-lab
    compose:
      base: .render/kami/ref-usecase-lab-armless.png   # FLUX job, no arms
      arms: {left: reach, right: reach}
```

Composed images go through the same state machine (`generated` → review →
`approved`); a missing base image is a `WAIT`.

The KAMI reference set (`ref-*` jobs, `KAMI-CHARACTER-REFERENCE.md` §11) uses this:
generate and approve `ref-turnaround-front` first, copy it to its `out:` path, then
the remaining reference jobs unblock.

With no model set anywhere, `render.py` passes no `--model` and the tool default
`flux-1-schnell` applies (unchanged behaviour). The model is passed on only for the
`cloudflare` provider; `gemini`/`pollinations` jobs ignore it. A job's
`width`/`height` only take effect under `flux-2-klein-4b` (or `pollinations`) —
under `flux-1-schnell` the render is 1024² and non-square targets are cropped in
post-processing. The manifest's `size:` field is the final asset target for the
reviewer's legibility judgement, not a generation parameter.

**FLUX has no negative-prompt channel.** The prompt-docs were authored for Gemini
with a trailing `Avoid: text, numbers …` clause — under FLUX that clause makes text
*more* likely. So:
- inline manifest prompts are already FLUX-normalised (avoidance as positive phrasing);
- `doc:`+`motif_heading:` jobs are normalised on the fly by `render.py`
  (`flux_normalize`: strips the `Avoid:` clause, and for `variant: dark` swaps the
  outline line to `#c8e6c9`).

## Prerequisites

This pipeline drives the `nolte-media` plugin's `image-generate` script directly by
path — it does **not** require the plugin to be loaded into Claude Code. You only need a local checkout
of `nolte/claude-shared`; `render.py` resolves the script via `$NOLTE_MEDIA_ROOT` →
`$CLAUDE_PLUGIN_ROOT` → the dogfooding default `~/repos/github/claude-shared/plugins/nolte-media`.

```bash
# Cloudflare (default provider, free) — both are required:
export CLOUDFLARE_API_TOKEN=...      # scope: Workers AI — https://dash.cloudflare.com/profile/api-tokens
export CLOUDFLARE_ACCOUNT_ID=...

# Only if you render with `--provider gemini` (best mascot fidelity, but BILLING
# required — the free-tier quota for gemini-3.1-flash-image is 0):
export GEMINI_API_KEY=...            # https://aistudio.google.com/apikey

# Point at your nolte-media plugin checkout (only if not the dogfooding default
# ~/repos/github/claude-shared/plugins/nolte-media):
export NOLTE_MEDIA_ROOT=~/repos/github/claude-shared/plugins/nolte-media
```

The `pollinations` provider needs no credentials at all (optional
`POLLINATIONS_API_TOKEN` only removes the watermark). No credentials are needed to
`--dry-run` or to exercise the review state machine.

## Run the loop

```bash
# 0. See the plan (no credentials needed)
python3 scripts/kami/render.py status
python3 scripts/kami/render.py generate --dry-run --only 'empty-state|app-icon'

# 1. Generate (a subset first is wise — FLUX is fast but quota is finite)
python3 scripts/kami/render.py generate --only 'empty-state|loading|celebration'

# 2. Review — hand each pending image to the reviewer agent. From Claude Code:
python3 scripts/kami/render.py worklist --json
#    then, per image, dispatch the `kami-image-reviewer` agent with that job's
#    id/image/variant/emotion/pose (it calls `render.py verdict` itself).

# 3. Regenerate the rejects (seed auto-bumps each attempt) and re-review
python3 scripts/kami/render.py generate --only 'empty-state|loading|celebration'

# repeat 2–3 until:
python3 scripts/kami/render.py status      # no pending/generated/rejected left
```

`render.py generate` only touches jobs in `pending`/`rejected`. It leaves
`approved` alone, leaves `generated` (awaiting review) alone so quota isn't wasted,
and moves a job to `blocked` (needs a human) once `max_attempts` rejects pile up.

### Driving the review automatically from Claude Code

The review step is a Claude-vision judgement, so it runs from a Claude Code session
(this is the "automatic Claude check" the issue asked for). The orchestration a
session performs each round:

1. `render.py generate --only <batch>`
2. `render.py worklist --json` → for each entry, dispatch the **`kami-image-reviewer`**
   agent (one per image, so each review stays in its own small context). Multiple
   images can be reviewed in parallel.
3. Each agent reads the PNG + the KAMI reference and runs
   `render.py verdict --id <id> --status approved|rejected --score N --note "..."`.
4. `render.py generate --only <batch>` again to re-roll the rejects.
5. Loop until `render.py status` is clean.

## After approval (downstream, per the prompt-docs' post-processing checklists)

`render.py` stops at an **approved PNG**. The rest stays exactly as the prompt-docs
specify and is out of this pipeline's scope:

1. Crop to the target size in each job's `out:` / the doc checklist.
2. `scripts/kami/vectorize.py` for the transparent motifs (app-icons stay opaque PNGs):
   it cuts the flat background away, maps every colour onto the palette (§3, each colour
   with one shade and one light step, pot ramp around `#8d6e63`, blush removed) and traces
   a detailed SVG with a `viewBox`:

   ```bash
   uv run python scripts/kami/vectorize.py .render/kami/<id>.png --out exports/illustrations/<group>/<name>.svg
   ```

   The same tool cleaned the shipped illustrations under `exports/illustrations/`.
3. Place the approved result under the job's `out:` path.
4. Wiring the asset into a consuming application (in `kamerplanter`: barrel
   `index.ts`, `Sidebar.tsx`, `manifest.json`, `KAMI_PHASE_IMAGES`, …) happens in that
   repository.

## Vector base and leaf poses

`characters/kami/reference/base/kami-base.svg` is the hand-drawn vector base image (emotion
"happy"). `leaves.py` derives the six leaf poses of reference §4.1 from it into
`characters/kami/reference/leaves/`; rerun it after editing the base:

```bash
uv run python scripts/kami/leaves.py
```

`leaf_shapes.py` swaps the leaf of `kami-base-3d.svg` for six other outlines (rund, herz,
lanzett, gezahnt, gelappt, sukkulent) in the same frame and derives the inner detail (lit and
shaded halves, contours, veins, midrib, tip) from each outline. It writes
`characters/kami/reference/leaves/shapes/kami-leafshape-<name>.svg`; the leaf poses of
`leaves.py` work on every variant:

```bash
uv run python scripts/kami/leaf_shapes.py
```

`leaf_wilt.py` recolours the leaves for three wilting stages: `vergilbt` (yellow-green),
`welk` (yellow-brown with spots, olive stem) and `vertrocknet` (brown with a dry edge, brown
stem). Only the leaf group and the stem change; it works on the base and on every leaf shape,
and combines with the drooping poses (`SAGGING`, `haengend`). It writes
`characters/kami/reference/leaves/wilted/kami-leaves-<stage>.svg`:

```bash
uv run python scripts/kami/leaf_wilt.py
```

`errors.py` composes the nine HTTP error illustrations of
`prompts/illustration-kami-http-errors.md` from the same base: leaf pose, emotion face, two
drawn arms and a hand-drawn prop per status code. It writes
`exports/illustrations/errors/error-<status>.svg` (1024×768, transparent); no FLUX job is
involved. All five series use the 3D look: `kami()` builds KAMI from `kami-base-3d.svg` (arms
with an inner line and shaded ball hands), `document()` carries `DEPTH_DEFS` and lays the same
translucent light/shade over every filled prop shape outside KAMI (`lit()` / `with_depth()`), and
standing props get a contact shadow (`ground()`). That is a deliberate exception to reference §8
for the composed series:

```bash
uv run python scripts/kami/errors.py [--only 404,500]
```

`features.py` does the same for the 27 feature illustrations
(`prompts/feature-kami-kernfunktionen.md`, `prompts/feature-kami-fachmodule.md`, plus `watering`,
`diary`, `substrates`, `garden-planner` and `import` for page groups those documents do not cover) and writes
`exports/illustrations/features/feature-kami-<name>.svg`. Both build on `compose.py`, which holds
the KAMI builder (base + leaf pose + face + arms), the emotion faces and shared props. All five
scripts write straight into `exports/illustrations/`; there is no second copy to keep in sync:

```bash
uv run python scripts/kami/features.py [--only dashboard,care]
```

`phases.py` composes the 16 growth-phase images (`prompts/timeline-kami-phase*.md`) as squares
(1024×1024). In a phase KAMI's own plant changes: the phase foliage replaces the stem and the two
leaves of the base drawing (`kami(..., foliage=...)`), pot, face and arms stay.

```bash
uv run python scripts/kami/phases.py [--only germination,flowering]
```

`states.py` composes the eight state images (including `login`, `invitation` and `offline` for the
auth, tenant and offline pages) and the onboarding welcome hero
(`prompts/illustration-kami-{empty-state,loading,erfolg-celebration,dashboard-willkommen,onboarding-willkommen}.md`).
Motifs shown at <= 180 px are square, hero motifs 4:3:

```bash
uv run python scripts/kami/states.py [--only empty,loading]
```

`devops.py` composes the nine development-process images (pipeline, failed pipeline, test,
review, merge, release, container, monitoring, security) for documentation outside the app,
4:3, into `exports/illustrations/devops/devops-kami-<name>.svg`:

```bash
uv run python scripts/kami/devops.py [--only pipeline,release]
```

`banner.py` composes the README banners (1600x560) of the Kamerplanter repositories into
`exports/banner/<repository>-banner.svg`:

| Banner | Scene |
|---|---|
| `kamerplanter-artwork` | KAMI in a sun hat paints the landscape onto a canvas at an easel outdoors |
| `kamerplanter-android` | KAMI holds a USB microscope to a leaf; the phone shows the mite, the photo uploads |
| `kamerplanter-ha` | KAMI with a moisture sensor in a smart home; a wall tablet shows plant, tank and care cards |
| `kamerplanter-goose` | KAMI in a chef's hat asks, a goose with the recipe book answers, fed by Kamerplanter and the house |
| `kamerplanter` | From seed to harvest: seed, seedling, plant and flower in a greenhouse; KAMI waters, a basket fills |
| `kamerplanter-appliance` | KAMI stands on a mini PC with a boot stick; containers come up, a monitor shows the heartbeat |
| `kamerplanter-infrastructure` | KAMI in a hard hat builds from a blueprint: the appliance lands on a rack, in a cloud, on a mini PC |

Unlike the series, each banner sits on a rounded background card, so it reads on light and dark
README themes. A gentle CSS animation inside the SVG is switched off for `prefers-reduced-motion`.

```bash
uv run python scripts/kami/banner.py [--only kamerplanter-ha]
```

The same run writes one square tile per repository (`<repository>-tile.svg`, 560x560: KAMI and the
one prop that stands for the repository, in the card colours of its banner) and, when run without
`--only`, `exports/banner/ecosystem.md`. That file is the ecosystem table every Kamerplanter README
embeds between the `kamerplanter-ecosystem` markers: tile in the first column, repository name and
one-line description in the second. The tiles are loaded from this repository's `develop` branch, so
a re-rendered tile reaches every README without touching the other repositories; a changed
description or a new repository means copying the block again.

`--social` additionally renders the social preview of each repository to
`exports/social/<repository>-social.png` (1280x640 PNG): the tile scene on the left, the project
name and the description from the ecosystem table on the right, full bleed because platforms crop
and round the card themselves. It is the image a platform shows when a repository link is shared.
GitHub offers no API for it, so each file is uploaded by hand under *Settings → Social preview* of
its repository. The lettering is set in `brand/fonts/Quicksand.ttf`, so it does not depend on the
fonts installed; the PNG bytes can still differ between cairo versions, which is why the previews
are only rendered on request and the tests check file size and pixel dimensions, not the bytes.

## Logo & app-icons come from brand/, not FLUX

The app logo and PWA icons are hand-crafted brand marks that already exist under
`brand/` (`logo@2x.png`, `icon@2x.png` — 512×512, transparent, the canonical
**face-on-pot** Kami). A text-to-image model cannot reproduce a pixel-exact brand
mark, so they are **not** FLUX render jobs. Derive them deterministically:

```bash
# PWA icons (opaque #f5f5f5 background, mascot at 80% maskable safe-zone):
#   brand/icon@2x.png -> kamerplanter: src/frontend/public/icons/icon-{192,512}.png
# App logo SVG (when needed): vectorise brand/logo@2x.png via
#   nolte-media:png-to-transparent-svg
```

The manifest's `# G-01/G-02` section documents this; those four ids
(`app-icon-512/192`, `app-logo-light/dark`) were removed as render jobs.

## Manifest coverage

Illustrations are **light-only** (51 jobs total): a transparent KAMI reads on both
light and dark UI, and FLUX renders a "dark" variant as a near-duplicate, so the
per-illustration `*-dark` jobs were dropped — one canonical transparent asset per
motif.

- **Batch 1 (inline FLUX prompts):** the #593 single/small-motif *illustration* docs —
  empty-state, loading, celebration, onboarding, dashboard (welcome+empty),
  phase (drying+curing). Logo/app-icons are brand-sourced (see above).
- **Batch 2 (`doc:`+`motif_heading:` references):** feature illustrations (G-06).
- **Batch 3 (reference set, 48 `ref-*` jobs):** model sheet (turnaround, action poses,
  emotion sheet, size levels) and usecase outfits, rendered with `flux-2-klein-4b` +
  `ref_images:`. Action poses are drawn (`compose:`); each emotion/usecase job takes the
  drawn pose closest to its arm gesture as its only reference, and its prompt does not
  describe the arms (it only asks to keep them as in the reference), so FLUX copies the
  arm style instead of adding arms. Approved PNGs are masters under
  `characters/kami/reference/`.

**Not FLUX jobs** (motif doesn't fit a text-to-image model): the **sidebar nav-icons**
(G-04) need simple glyphs at ~24px, not KAMI scenes — the app keeps its MUI icons; and
**tank fill-levels** (G-05) are a numeric state that FLUX renders as literal "40%/60%"
text — better authored as a parametric SVG with a programmatic fill. Both were dropped.

Every prompt is prepended with `defaults.anatomy_anchor` (face-on-pot invariant).
Add a job by appending to the manifest; no code change needed. `render.py status`
validates the manifest (unique ids, resolvable prompt source) on every run.
