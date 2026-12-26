---
title: Vektorisieren und exportieren
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Vektorisieren und exportieren

So wird aus einem freigegebenen PNG der Render-Pipeline ein sauberes SVG unter `exports/`. Die Pipeline endet beim freigegebenen PNG; die folgenden Schritte sind Handarbeit.

## 1. Zuschneiden

Schneide das PNG auf die Zielgröße des Jobs zu (`size:` im Manifest oder die Checkliste im Prompt-Dokument). Unter `flux-1-schnell` ist jedes Bild ein Quadrat von 1024×1024, 4:3-Motive werden also hier zugeschnitten.

## 2. Vektorisieren

```bash
uv run python scripts/kami/vectorize.py .render/kami/<id>.png --out exports/illustrations/<group>/<name>.svg
```

`vectorize.py` schneidet den flächigen Hintergrund weg, bildet jede Farbe auf die Palette ab und zeichnet ein SVG mit `viewBox` nach. Für mehrere Eingaben nimmst du `--out-dir` statt `--out`; aus jeder Eingabe wird `<stem>.svg`. `--width` legt die Rasterbreite für das Nachzeichnen fest (Standard 1536).

App-Icons sind die Ausnahme: Sie bleiben deckende PNGs und werden nicht vektorisiert.

## 3. Ergebnis prüfen

Öffne das SVG auf hellem und dunklem Hintergrund und vergleiche es mit den Qualitätskriterien:

- Gesicht und Arme am Topf, Blätter ohne Gesicht
- nur Palettenfarben, dunkelgrüne Kontur
- echte Transparenz, kein eingebrannter Hintergrund und kein Schachbrettmuster
- kein Text, keine Zahlen, keine Wasserzeichen
- in der kleinsten Zielgröße noch erkennbar

## 4. Ablegen und registrieren

1. Benenne die Datei nach den [Namenskonventionen](../references/naming-conventions.md) und lege sie unter dem `out:`-Pfad des Jobs ab.
2. Aktualisiere den Status des Motivs in [`prompts/_index.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/prompts/_index.md).
3. Checke das SVG ein. Rohe, ungeprüfte Generierungen bleiben in `.render/` und werden nie eingecheckt.

Die Einbindung des Assets in eine Anwendung geschieht in deren Repository; siehe [Exportierte Assets verwenden](use-assets.md).

## Logo und App-Icons

Das Logo und die PWA-Icons werden aus den handgefertigten Markenzeichen `brand/logo@2x.png` und `brand/icon@2x.png` abgeleitet, nicht generiert. Ein Text-zu-Bild-Modell kann ein Markenzeichen nicht pixelgenau wiedergeben.

## Quellen

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md), Abschnitt „After approval“
