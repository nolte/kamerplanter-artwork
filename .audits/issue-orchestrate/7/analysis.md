---
artifact-type: issue-orchestration-analysis
repo: "nolte/kamerplanter-artwork"
issue: "7"
classification: "feature-request"
secondary-classes: []
route: "direct"
status: approved
created: "2026-12-28"
---

# Issue Orchestration — Pre-analysis

## Issue metadata

- **Repository**: nolte/kamerplanter-artwork
- **Issue**: #7 — Export the registry glyphs as Android vector drawables
- **URL**: https://github.com/nolte/kamerplanter-artwork/issues/7
- **Labels**: none
- **Linked items**: none (`closedByPullRequestsReferences: []`, no PR mentions the issue)
- **Prior art checked**: PR #6 (registry), PR #9 (`exports/icons/android/`), PR #10 (illustrations); no `project/` tree; no open PR against `develop` (`gh pr list` → `[]`)
- **Working copy**: `~/repos/.worktrees/kamerplanter-artwork/issue-7-android-glyphs`, branch `feat/android-registry-glyphs`; no-taskfile target, created via fallback `git worktree add -b` off `origin/develop` (f028975); `git check-ignore -q`: not ignored
- **Author trust**: issue author `nolte` is the repository owner; no comments
- **Requirements gate**: no `project/requirements/` artefact; the issue states format, naming, source and acceptance itself; operator override recorded at the single gate

## Classification

- **Primary class**: feature-request
- **Secondary class(es)**: none
- **Rationale**: adds a new export format and its generator; nothing existing is broken
- **Asserted cause verified**: confirmed in part. Established: the registry references 100 distinct MDI glyphs, 13 in `care` (python over `style/icon-registry.yaml`); all 100 exist in the MDI set bundled with `mkdocs-material==9.8.0` and each is `<svg viewBox="0 0 24 24"><path d="…"/></svg>` with exactly one path (script over `.venv/…/material/templates/.icons/material/`). Unestablished: that `material-icons-extended` lacks these glyphs and that the app shows no care icon — would be settled by reading `kamerplanter-android`; not needed for the export.

## Scope

- **In scope**: generator `scripts/kami/android_glyphs.py`, task `kami:android-glyphs`, one vector drawable per registry glyph under `exports/icons/android/drawable/ic_mdi_<name>.xml` (hyphen → underscore), licence notice inside every file and in the README, tests, docs rows (de/en).
- **Out of scope**: copying the files into `kamerplanter-android` (deferred by the operator), a Kotlin key→drawable map, emoji/illustration/colour fields of the registry.

## Route

- **Decision**: direct
- **Rationale**: one outcome, one PR strand, no roadmap item

## Work packages

### P1 — Generator, export, tests

- **Problem statement**: turn each MDI glyph the registry references into an Android `<vector>` (24 dp, viewport 24, one `<path>`, `android:fillColor="#FF000000"` so the consumer tints it), from the SVGs bundled with the pinned `mkdocs-material` (docs dependency group; already the source of `test_mdi_name_exists`).
- **Acceptance criteria**:
  - every registry glyph has `exports/icons/android/drawable/ic_mdi_<name>.xml`; file names match `[a-z][a-z0-9_]*`
  - a test fails when the registry references a glyph without an export, and when an export has no registry reference
  - shipped tree equals a fresh build byte for byte
  - path data is safe for Android's `PathParser`: arc flags separated, no construct outside the SVG path grammar; tested
  - each file carries an XML comment naming the glyph, Pictogrammers and Apache 2.0
  - generator removes drawables of glyphs no longer referenced and fails before writing when a glyph is missing in the source
  - `task test` green
- **Touched files / artifacts**: `scripts/kami/android_glyphs.py`, `tests/test_android_glyphs.py`, `Taskfile.yaml`, `exports/icons/android/drawable/*.xml`
- **Specialist**: `nolte-engineering:fullstack-developer`
- **Depends on**: none

### P2 — README and docs

- **Problem statement**: state the mapping rule, the licence, and the usage next to the files and in the catalog.
- **Acceptance criteria**: `exports/icons/android/README.md` has a glyph section (rule `mdi:<a-b>` → `R.drawable.ic_mdi_a_b`, care table key → drawable, licence); `docs/{de,en}/references/asset-catalog.md`, `docs/{de,en}/guides/use-assets.md` and `docs/{de,en}/references/icon-set.md` point to it; `task docs` strict build green.
- **Touched files / artifacts**: those files, root `README.md` row
- **Specialist**: orchestrator inline (small prose; no audience artefact exists for `audience-doc-author`) — "no matching specialised agent — generalist remediation"
- **Depends on**: P1

## Existing installations / upgrade / rollback

health gate: none (asset repository consumed by copying files). New paths only; `exports/icons/android/mipmap-*` and `values/` stay untouched, guarded by `tests/test_kami_android_icon.py`.

## Risks

- Android lint is not installed in this repository's toolchain. An SDK with `aapt2` exists only in another session's scratch directory. `aapt2 compile` proves resource validity, not lint cleanliness.
- The MDI version is whatever `mkdocs-material==9.8.0` bundles; a pin bump can change path data (freshness test will show it).
- The Pictogrammers licence says "some icons" are Apache 2.0 and others under "their respective licenses"; the README quotes that wording instead of claiming more.

## Open questions

- Export all 100 glyphs or only `care` (13)?
- How far to prove the lint criterion?

## Findings

(none yet)
