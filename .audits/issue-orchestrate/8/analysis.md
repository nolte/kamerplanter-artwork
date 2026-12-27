---
artifact-type: issue-orchestration-analysis
repo: "nolte/kamerplanter-artwork"
issue: "8"
classification: "feature-request"
secondary-classes: ["docs"]
route: "direct"
status: approved
created: "2026-12-27"
---

# Issue Orchestration — Pre-analysis

## Issue metadata

- **Repository**: nolte/kamerplanter-artwork
- **Issue**: #8 — Provide the Kami illustrations in a format Android can render
- **URL**: https://github.com/nolte/kamerplanter-artwork/issues/8
- **Labels**: none
- **Linked items**: none (`closedByPullRequestsReferences` is empty; no PR references the issue)
- **Prior art checked**: PR #9 (Android launcher icon, merged as `9a23377`) set the pattern: script under `scripts/kami/`, task, output laid out like an Android `res` directory. No `project/` or `spec/` tree exists in this repository.
- **Working copy**: `~/repos/.worktrees/kamerplanter-artwork/issue-8-android-illustrations`, branch `feat/android-illustrations`; detect=200 (no `worktree:add` target in `Taskfile.yaml`); created via fallback `git worktree add -b`; ignore check: not ignored (exit 1)
- **Author trust**: issue author `nolte` is the repository owner; no comments.
- **Requirements gate**: no artefact under `project/requirements/`. Operator override requested at the gate: the issue carries its own acceptance list and its one open question (format) is settled by the measurements below.

## Classification

- **Primary class**: feature-request
- **Secondary class(es)**: docs
- **Rationale**: a new export format and generator for a consumer, plus a recorded rule in the asset catalog.
- **Asserted cause verified**: confirmed with one correction. "roughly 20 KB each, linear and radial gradients": the 14 motifs are 20.2 to 27.9 KB and each has 5 `linearGradient` and 6 `radialGradient` (`stat`, `grep -o '<[a-zA-Z]*'`). "Android has no native SVG support" is platform fact, not measured here. "17 places in the app" is unestablished: the app repository was not searched for it; it does not affect this plan.

## Format decision (the issue's open question)

Measured on the 14 motifs named in the issue:

- **Vector drawable: not lossless.** Every gradient uses bounding-box units (`x1="0" … x2="1"`, bare `<radialGradient id="g-ground">`), and VectorDrawable gradients take absolute coordinates only. A radial gradient on a non-square shape (the ground shadow ellipse) is elliptical, which VectorDrawable cannot express without wrapping the shape in a scaled group. Each motif also has 20 `<use>` references, 11 or 12 `clipPath`s built from `<use>`, about 490 group transforms in total across the set, and 250 to 380 drawing elements, well above what a VectorDrawable is meant for. No filters or masks are used. A converter would have to be written here and its output could not be rendered for comparison: no `aapt2`/`vd-tool` is installed. Established by `grep` over `exports/illustrations/`; the rendering fidelity of such a converter is unestablished and would need an Android toolchain.
- **WebP per density: faithful and cheap to produce.** `cairosvg` (already a dependency) renders the SVG; Pillow writes WebP with alpha. At 240 dp, measured on three motifs: lossy q90 8/13/18/31/44 KB for mdpi…xxxhdpi (about 120 KB per motif, about 1.7 MB for 14), lossless 17/29/41/66/92 KB (about 3.5 MB for 14).
- **SVG decoded in the app:** the app already ships Coil 3.7.0 (`gradle/libs.versions.toml:21`), so it would need the `coil-svg` artifact only. It loads asynchronously, which is awkward for the loading and empty states, and it moves the fidelity risk to a runtime decoder.

**Recommendation: WebP per density, lossy q90 with alpha**, five densities, 240 dp edge.

## Scope

- **In scope**: generator script and task; the 14 motifs as WebP under `exports/illustrations/android/drawable-<density>/` with Android resource names; tests; the format rule in the asset catalog (de/en), `exports/illustrations/README.md` and the use-assets guide; a light/dark rendering check on the Material surface colours.
- **Out of scope**: any change in `kamerplanter-android` (the operator deferred the other repositories); wiring the motifs into the 17 app states; motifs not named in the issue.

## Route

- **Decision**: direct
- **Rationale**: one outcome, one PR strand, no roadmap item (this repository has no roadmap).

## Work packages

### P1 — Generator and export

- **Problem statement**: the motifs exist only as SVG.
- **Acceptance**: `task kami:android-illustrations` writes, for each of the 14 motifs, one WebP per density (`drawable-mdpi` … `drawable-xxxhdpi`, 240/360/480/720/960 px, alpha kept) under `exports/illustrations/android/`; file names are valid Android resource names (`[a-z0-9_]`, e.g. `state_kami_empty.webp`, `error_503.webp`); a test checks sizes, names, transparency of the corners and that the shipped files match the motif list.
- **Files**: `scripts/kami/android_illustrations.py`, `tests/test_kami_android_illustrations.py`, `Taskfile.yaml`, `exports/illustrations/android/**`
- **Specialist**: `nolte-engineering:fullstack-developer`
- **Depends on**: none

### P2 — Record the format rule

- **Problem statement**: `exports/` does not say what it promises to an Android consumer.
- **Acceptance**: the asset catalog (de/en) names the format, the densities, the edge length and the task; `exports/illustrations/android/README.md` lists motif → app state and how the app uses the files; `task docs` passes strict.
- **Files**: `docs/de|en/references/asset-catalog.md`, `docs/de|en/guides/use-assets.md`, `exports/illustrations/android/README.md`, `exports/illustrations/README.md`
- **Specialist**: no matching specialised agent — generalist remediation (`nolte-shared:audience-doc-author` needs an audience artefact this repository does not have).
- **Depends on**: P1

### P3 — Light and dark check

- **Problem statement**: the issue asks for one motif verified in both themes.
- **Acceptance**: one motif composited on the Material light and dark surface colours is viewed and judged readable; the result is recorded in the PR. Verification on a device stays open unless the operator authorises it (an adb device is attached, but showing the motif in the app needs a change in `kamerplanter-android`).
- **Specialist**: generalist (a rendering check, no code).
- **Depends on**: P1

## Risks and open questions

- The 240 dp edge is an assumption; the app's layouts were not read. Larger display sizes would upscale.
- The issue's acceptance line "verified on a device" cannot be met from this repository alone.
- `.github/workflows/ci.yml` runs the docs job only; the tests run locally.

## Findings

| # | Source | Finding | Triage | Head SHA |
|---|---|---|---|---|

## Gate (2026-12-27)

Operator approved the plan. Format: WebP lossy q90 with alpha. Device check: verified locally on light and dark surface colours; the on-device check stays open, so the issue is **not** closed after the merge. Requirements gate: operator override, work proceeds on the issue's acceptance list.
