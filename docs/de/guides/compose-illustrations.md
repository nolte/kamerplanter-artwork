---
title: Illustrationen komponieren
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Illustrationen komponieren

So zeichnest oder änderst du eine Illustration in einer der geskripteten SVG-Serien.

## Das Skript finden

Jede Serie hat ein Skript unter `scripts/kami/`. Alle schreiben direkt nach `exports/illustrations/`; es gibt keine zweite Kopie, die synchron zu halten wäre.

| Skript | Serie | Ausgabe | Format |
|---|---|---|---|
| `errors.py` | 9 HTTP-Fehlerseiten | `errors/error-<status>.svg` | 1024×768 |
| `features.py` | 27 Feature-Illustrationen | `features/feature-kami-<name>.svg` | 4:3 |
| `phases.py` | 16 Wachstumsphasen | `phases/timeline-kami-phase-<name>.svg` | 1024×1024 |
| `states.py` | 8 Zustände und das Onboarding-Hero | `states/state-kami-<name>.svg`, `onboarding/` | quadratisch oder 4:3 |
| `devops.py` | 9 Bilder zum Entwicklungsprozess | `devops/devops-kami-<name>.svg` | 4:3 |

## Ein Motiv neu rendern

Jedes Skript kennt `--only` mit einer kommagetrennten Liste von Motivnamen:

```bash
uv run python scripts/kami/features.py --only dashboard,care
uv run python scripts/kami/phases.py --only germination,flowering
```

Ohne `--only` rendert das Skript seine ganze Serie.

## Ein Motiv ändern

1. Öffne das Serienskript und suche die Funktion des Motivs.
2. Baue Kami mit dem gemeinsamen Baukasten in `compose.py`: `kami()` verbindet die Basiszeichnung mit einer Blattpose, einem Emotionsgesicht und zwei gezeichneten Armen. In `phases.py` ersetzt `foliage=` Stängel und Blätter durch die Pflanze der Phase.
3. Zeichne Requisiten aus einfachen Formen und nutze nur Palettenfarben; siehe [Kami-Charakterreferenz](../references/kami-character.md).
4. Rendere das Motiv neu und öffne das SVG im Browser.
5. Führe `task test` aus. Die Tests prüfen je Serie die erwarteten Dateien, Größen und den gemeinsamen Look.
6. Sieh dir die Änderung mit `git diff --stat exports/` an. Nur die angefassten Motive dürfen sich unterscheiden.

## Ein Motiv ergänzen

Lege die Zeichenfunktion an, trage sie im selben Skript in die Tabelle `SCENES` ein und erweitere den passenden Test unter `tests/`. Benenne die Datei nach den [Namenskonventionen](../references/naming-conventions.md).

## Die Basiszeichnung ändern

`characters/kami/reference/base/kami-base.svg` ist die handgezeichnete Basis. Nach einer Änderung baust du zuerst die abgeleiteten Blattvarianten und danach jede Serie neu:

```bash
uv run python scripts/kami/leaves.py        # sechs Blattposen
uv run python scripts/kami/leaf_shapes.py   # sechs Blattumrisse
uv run python scripts/kami/leaf_wilt.py     # drei Welkestufen
```

## Der 3D-Look

Alle komponierten Serien nutzen `kami-base-3d.svg` mit durchscheinendem Licht und Schatten auf Requisiten und einem Kontaktschatten unter stehenden Objekten. Das ist eine bewusste Ausnahme von der Regel „keine Verläufe“ der Charakterreferenz und gilt nur für die komponierten Serien.

## Quellen

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md), Abschnitt „Vector base and leaf poses“
