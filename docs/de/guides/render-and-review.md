---
title: Bilder rendern und prüfen
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Bilder rendern und prüfen

So erzeugst du Bilder mit einem Text-zu-Bild-Modell und schickst jedes durch die Konformitätsprüfung. Nutze diesen Weg für Motive, die keine geskriptete Serie abdeckt, etwa das Kami-Referenzset.

## Voraussetzungen

- Ein lokaler Checkout von [`nolte/claude-shared`](https://github.com/nolte/claude-shared). `render.py` ruft daraus den Bildgenerator von `nolte-media` über seinen Pfad auf. Liegt der Checkout nicht unter `~/repos/github/claude-shared`, setze `NOLTE_MEDIA_ROOT` auf dessen Ordner `plugins/nolte-media`.
- Zugangsdaten für den verwendeten Provider:

| Provider | Umgebungsvariablen | Kosten |
|---|---|---|
| `cloudflare` (Standard) | `CLOUDFLARE_API_TOKEN` (Scope Workers AI), `CLOUDFLARE_ACCOUNT_ID` | kostenloses Tageskontingent |
| `gemini` | `GEMINI_API_KEY` | Abrechnung erforderlich |
| `pollinations` | keine | kostenlos |

Trage die Variablen in `.env.local` ein; `.envrc` lädt diese Datei, wenn du direnv nutzt. Git ignoriert die Datei.

## 1. Vorschau

```bash
task kami:status
task kami:generate -- --dry-run --only 'ref-pose'
```

Der Probelauf gibt je Job den aufgelösten Prompt aus und ruft nichts auf.

## 2. Einen Stapel erzeugen

```bash
task kami:generate -- --only 'ref-emotion'
```

`--only` ist ein regulärer Ausdruck auf die Job-ID. Beginne mit einem kleinen Stapel, denn das kostenlose Kontingent ist endlich. PNGs und `render-state.json` landen in `.render/kami/`; der Ordner wird nicht eingecheckt.

## 3. Prüfen

```bash
task kami:worklist
```

Der Befehl gibt die Bilder, die auf Prüfung warten, als JSON aus. Übergib in einer Claude-Code-Sitzung jeden Eintrag an den Agenten `kami-image-reviewer`, ein Bild je Agent. Der Agent liest das PNG und die Charakterreferenz und hält sein Urteil selbst fest:

```bash
uv run python scripts/kami/render.py verdict --id <id> --status approved --score 90 --note "..."
```

## 4. Abgelehnte Bilder neu würfeln

Führe denselben `generate`-Befehl erneut aus. Er fasst nur Jobs in `pending` und `rejected` an und nutzt je Versuch einen neuen Seed. Wiederhole die Schritte 3 und 4, bis `task kami:status` keinen Job mehr in `pending`, `generated` oder `rejected` zeigt.

Ein Job, der dreimal abgelehnt wurde, wird `blocked` und braucht eine menschliche Entscheidung: den Prompt umschreiben, das Modell wechseln oder das Motiv stattdessen komponieren.

## Das Modell wählen

| Bedarf | Einstellung |
|---|---|
| schnelle quadratische Entwürfe | Standard `flux-1-schnell` (immer 1024×1024) |
| nicht quadratische Größe oder Referenzbilder | `--model flux-2-klein-4b` oder `model:` im Manifest |
| beste Maskottchen-Treue | `--provider gemini` (bettet ein Wasserzeichen ein) |

## Prompts für FLUX schreiben

FLUX hat keinen Kanal für Negativ-Prompts. Ein angehängtes „Avoid: text, numbers“ macht Text wahrscheinlicher. Formuliere jede Vermeidung positiv, zum Beispiel „plain empty background“ statt „no scenery“. Inline-Prompts im Manifest sind bereits so geschrieben; Prompts, die auf ein Prompt-Dokument verweisen, normalisiert `render.py`.

## Einen Job ergänzen

Hänge einen Job an `prompts/_generation-manifest.yaml` an; eine Codeänderung ist nicht nötig. Felder und Zustände stehen in der [Referenz zur Render-Pipeline](../references/render-pipeline.md).

## Quellen

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md)
