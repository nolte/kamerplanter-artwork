---
title: Render and review images
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Render and review images

How to generate images with a text-to-image model and gate each one through the conformance review. Use this path for motifs that no scripted series covers, such as the Kami reference set.

## Prerequisites

- A local checkout of [`nolte/claude-shared`](https://github.com/nolte/claude-shared). `render.py` calls the `nolte-media` image generator from it by path. If the checkout is not at `~/repos/github/claude-shared`, set `NOLTE_MEDIA_ROOT` to its `plugins/nolte-media` folder.
- Credentials for the provider you use:

| Provider | Environment variables | Cost |
|---|---|---|
| `cloudflare` (default) | `CLOUDFLARE_API_TOKEN` (scope Workers AI), `CLOUDFLARE_ACCOUNT_ID` | free daily quota |
| `gemini` | `GEMINI_API_KEY` | billing required |
| `pollinations` | none | free |

Put the variables into `.env.local`; `.envrc` loads that file when you use direnv. The file is ignored by Git.

## 1. Preview

```bash
task kami:status
task kami:generate -- --dry-run --only 'ref-pose'
```

The dry run prints the resolved prompt per job and calls nothing.

## 2. Generate a batch

```bash
task kami:generate -- --only 'ref-emotion'
```

`--only` is a regular expression on the job id. Start with a small batch, because the free quota is finite. PNGs and `render-state.json` land in `.render/kami/`, which is not committed.

## 3. Review

```bash
task kami:worklist
```

The command emits the images awaiting review as JSON. In a Claude Code session, hand each entry to the `kami-image-reviewer` agent, one image per agent. The agent reads the PNG and the character reference and records its verdict itself:

```bash
uv run python scripts/kami/render.py verdict --id <id> --status approved --score 90 --note "..."
```

## 4. Re-roll the rejects

Run the same `generate` command again. It only touches `pending` and `rejected` jobs and uses a fresh seed per attempt. Repeat steps 3 and 4 until `task kami:status` shows no `pending`, `generated`, or `rejected` job.

A job that is rejected three times becomes `blocked` and needs a human decision: rewrite the prompt, switch the model, or compose the motif instead.

## Choose the model

| Need | Setting |
|---|---|
| fast square drafts | default `flux-1-schnell` (always 1024×1024) |
| non-square size or reference images | `--model flux-2-klein-4b`, or `model:` in the manifest |
| best mascot fidelity | `--provider gemini` (embeds a watermark) |

## Write prompts for FLUX

FLUX has no negative-prompt channel. A trailing "Avoid: text, numbers" makes text more likely. Phrase every avoidance positively, for example "plain empty background" instead of "no scenery". Inline manifest prompts are already written that way; prompts referenced from a prompt document are normalised by `render.py`.

## Add a job

Append a job to `prompts/_generation-manifest.yaml`; no code change is needed. Fields and states are listed in the [render pipeline reference](../references/render-pipeline.md).

## Sources

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md)
