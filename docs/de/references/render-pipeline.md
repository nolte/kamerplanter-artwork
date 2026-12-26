---
title: Render-Pipeline
audience: [contributor]
content_mode: reference
track: developer-docs
last_updated: 2026-12-26
---

# Render-Pipeline

Befehle, Manifest-Felder und Job-Zustände der Pipeline zum Rendern und Prüfen von Bildern. Den Ablauf beschreibt [Bilder rendern und prüfen](../guides/render-and-review.md).

## Task-Targets

| Target | Aktion |
|---|---|
| `task test` | Unit-Tests ausführen; pytest-Argumente nach `--` |
| `task kami:status` | Zustand jedes Render-Jobs anzeigen |
| `task kami:generate` | Jobs in `pending` und `rejected` erzeugen; Optionen nach `--` |
| `task kami:worklist` | Bilder, die auf Prüfung warten, als JSON ausgeben |
| `task docs` | diese Seite strikt bauen |
| `task docs:serve` | diese Seite mit Live-Reload ausliefern |
| `task docs:lock` | `docs/requirements.lock.txt` neu erzeugen |

## `render.py`

Aufruf: `uv run python scripts/kami/render.py <befehl>`. Globale Optionen: `--manifest` (Job-Manifest, Standard `prompts/_generation-manifest.yaml`) und `--render-dir`.

| Befehl | Optionen | Wirkung |
|---|---|---|
| `status` | `-v`, `--verbose` | Manifest validieren und Zustand je Job ausgeben |
| `generate` | `--only <regex>`, `--provider`, `--model`, `--max-attempts`, `--dry-run`, `--force` | jeden Job in `pending` oder `rejected` erzeugen |
| `worklist` | `--json` | Bilder auflisten, die auf Prüfung warten |
| `verdict` | `--id`, `--status approved\|rejected`, `--score`, `--note` | Prüfurteil für einen Job festhalten |

## Job-Zustände

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> generated: generate
    generated --> approved: Urteil approved
    generated --> rejected: Urteil rejected
    rejected --> generated: generate, neuer Seed
    rejected --> blocked: Versuche aufgebraucht
    approved --> [*]
    blocked --> [*]
```

| Zustand | Bedeutung |
|---|---|
| `pending` | noch nie erzeugt |
| `generated` | Bild existiert und wartet auf Prüfung; `generate` lässt es in Ruhe |
| `approved` | Prüfung bestanden; `generate` lässt es in Ruhe |
| `rejected` | Prüfung nicht bestanden; das nächste `generate` würfelt neu |
| `blocked` | `max_attempts` Ablehnungen erreicht; braucht einen Menschen |

Ein Job, dessen Referenz- oder Basisbild noch nicht existiert, wird als `WAIT` gemeldet und bleibt `pending`.

## Manifest

[`prompts/_generation-manifest.yaml`](https://github.com/nolte/kamerplanter-artwork/blob/develop/prompts/_generation-manifest.yaml) ist die maßgebliche Quelle für die Generierung.

### `defaults`

| Schlüssel | Wert | Bedeutung |
|---|---|---|
| `provider` | `cloudflare` | Provider, wenn ein Job keinen setzt |
| `model` | nicht gesetzt | Cloudflare-Modell; ohne Angabe `flux-1-schnell` |
| `base_seed` | `4200` | Versuch N nutzt den Seed `base_seed + N` |
| `max_attempts` | `3` | Ablehnungen, bevor ein Job `blocked` wird |
| `render_dir` | `.render/kami` | PNGs und `render-state.json` |
| `anatomy_anchor` | Text | wird jedem Prompt vorangestellt; kodiert die Regel „Gesicht auf dem Topf“ |

### Job-Felder

| Feld | Bedeutung |
|---|---|
| `id` | eindeutige Job-ID; `--only` vergleicht dagegen |
| `gap` | Audit-Lücke oder Arbeitspaket, zu dem der Job gehört |
| `variant`, `emotion`, `pose` | wogegen die Prüfung das Bild hält |
| `size` | endgültige Zielgröße für das Lesbarkeitsurteil; kein Generierungsparameter |
| `out` | Zielpfad des fertigen Assets |
| `prompt` | Inline-Prompt, für FLUX normalisiert |
| `doc`, `motif_heading` | Alternative zu `prompt`: den Prompt aus einem Abschnitt eines Prompt-Dokuments nehmen |
| `provider`, `model` | Überschreibung je Job |
| `width`, `height` | Generierungsgröße; nur `flux-2-klein-4b` und `pollinations` beachten sie |
| `ref_images` | bis zu vier Referenzbilder; braucht `cloudflare` mit `flux-2-klein-4b` |
| `compose` | Arme auf ein armloses Basisbild zeichnen statt generieren; `base`, `arms`, optional `prop` und `rotate` |

## Provider und Modelle

| Provider | Modell | Größe | Hinweise |
|---|---|---|---|
| `cloudflare` | `flux-1-schnell` (Standard) | immer 1024×1024 | kostenloses Tageskontingent, Apache-2.0-Gewichte |
| `cloudflare` | `flux-2-klein-4b` | beachtet `width`/`height` | kostenloses Tageskontingent, nimmt Referenzbilder an |
| `gemini` | `gemini-3.1-flash-image` | — | Abrechnung erforderlich, bettet ein SynthID-Wasserzeichen ein |
| `pollinations` | FLUX | beachtet `width`/`height` | keine Zugangsdaten, Lizenz der Ausgabe ungeklärt |

## Umgebungsvariablen

| Variable | Nötig für |
|---|---|
| `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` | Provider `cloudflare` |
| `GEMINI_API_KEY` | Provider `gemini` |
| `POLLINATIONS_API_TOKEN` | optional, entfernt das Wasserzeichen |
| `NOLTE_MEDIA_ROOT` | Pfad zum Plugin `nolte-media`, wenn es nicht am Standardort liegt |

## Keine Render-Jobs

| Asset | Grund | Stattdessen |
|---|---|---|
| Logo und App-Icons | ein Modell kann ein Markenzeichen nicht pixelgenau wiedergeben | aus `brand/` abgeleitet |
| Navigations-Icons der Seitenleiste | brauchen einfache Glyphen bei etwa 24 px | die Anwendung behält ihren eigenen Icon-Satz |
| Tank-Füllstände | ein Zahlenwert wird als wörtlicher Text gerendert | parametrisches SVG |
| Komponierte Serien | deterministisch und mit einheitlichen Armen | `scripts/kami/*.py` |

## Quellen

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md)
- [`scripts/kami/render.py`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/render.py)
