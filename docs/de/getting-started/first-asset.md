---
title: Dein erstes Asset
audience: [contributor]
content_mode: tutorial
track: developer-docs
last_updated: 2026-12-26
---

# Dein erstes Asset

In diesem Tutorial richtest du das Repository ein, führst die Tests aus und komponierst eine Kami-Illustration als SVG. Das dauert etwa fünf Minuten und braucht keine Zugangsdaten.

## 1. Klonen und installieren

```bash
git clone https://github.com/nolte/kamerplanter-artwork.git
cd kamerplanter-artwork
uv sync
```

`uv sync` legt `.venv/` an und installiert die Abhängigkeiten der Pipeline samt Testwerkzeugen.

## 2. Tests ausführen

```bash
task test
```

Alle Tests laufen durch. Sie decken den Zustandsautomaten der Render-Pipeline und jede komponierte Illustrationsserie ab.

## 3. Eine Illustration komponieren

Die Illustrationen unter `exports/illustrations/` werden von Skripten gezeichnet, nicht von einem Bildgenerator. Komponiere das Bild für „Seite nicht gefunden“:

```bash
uv run python scripts/kami/errors.py --only 404
```

Das Skript gibt den geschriebenen Pfad aus, `exports/illustrations/errors/error-404.svg`. Öffne die Datei im Browser: Kami sieht sich mit einer Lupe um.

<img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/errors/error-404.svg" width="320" alt="Kami sucht mit einer Lupe, die 404-Illustration">

## 4. Prüfen, dass sich nichts geändert hat

```bash
git status --short exports/
```

Der Befehl gibt nichts aus. Die Skripte sind deterministisch: Ein unverändertes Motiv ergibt exakt die eingecheckte Datei. So unterscheidest du später eine gewollte Änderung von einer versehentlichen.

## 5. Die Render-Jobs ansehen

Ein zweiter, getrennter Weg erzeugt Bilder mit einem Text-zu-Bild-Modell. Seine Jobliste lässt sich ohne Zugangsdaten lesen:

```bash
task kami:status
```

Du siehst je Job aus `prompts/_generation-manifest.yaml` eine Zeile mit seinem Zustand. In einem frischen Klon ist jeder Job `pending`, weil der Render-Zustand im nicht eingecheckten Ordner `.render/kami/` liegt.

## Wie es weitergeht

- Eine komponierte Illustration ändern oder ergänzen: [Illustrationen komponieren](../guides/compose-illustrations.md)
- Bilder mit FLUX erzeugen und prüfen: [Bilder rendern und prüfen](../guides/render-and-review.md)
- Die Regeln kennenlernen, die jedes Bild einhalten muss: [Kami-Charakterreferenz](../references/kami-character.md)
