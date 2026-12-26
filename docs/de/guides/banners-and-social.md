---
title: Banner und Social Previews
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Banner und Social Previews

So renderst du die README-Banner, die quadratischen Kacheln, die Ökosystem-Tabelle und die Social Previews der Kamerplanter-Repositories neu.

## Banner und Kacheln rendern

```bash
uv run python scripts/kami/banner.py
```

Ein Lauf schreibt je Repository das Banner `exports/banner/<repository>-banner.svg` (1600×560) und die Kachel `<repository>-tile.svg` (560×560), dazu die Ökosystem-Tabelle `exports/banner/ecosystem.md`.

Für ein einzelnes Repository:

```bash
uv run python scripts/kami/banner.py --only kamerplanter-ha
```

Mit `--only` wird `ecosystem.md` nicht neu geschrieben.

## Social Previews rendern

```bash
uv run python scripts/kami/banner.py --social
```

Das schreibt zusätzlich `exports/social/<repository>-social.png` (1280×640). GitHub bietet für das Social Preview keine API; lade jede Datei von Hand unter *Settings → Social preview* ihres Repositorys hoch.

Die PNG-Bytes können sich zwischen cairo-Versionen unterscheiden. Rendere die Previews nur, wenn sich Szene, Name oder Beschreibung geändert haben, und checke nur die Dateien ein, die du ändern wolltest.

## Eine Beschreibung ändern oder ein Repository ergänzen

1. Bearbeite den Eintrag des Repositorys in `scripts/kami/banner.py` (Szene, Kartenfarben, Name, Beschreibung).
2. Führe `banner.py` ohne `--only` aus, damit `ecosystem.md` neu entsteht.
3. Kopiere den Block zwischen den Markern `kamerplanter-ecosystem` in das README jedes Kamerplanter-Repositorys. Die Kacheln werden vom Branch `develop` dieses Repositorys geladen; eine neu gerenderte Kachel braucht also keine Kopie, ein geänderter Text oder eine neue Zeile schon.

## Reduzierte Bewegung

Die Banner tragen eine dezente CSS-Animation im SVG. Für Leser mit `prefers-reduced-motion` ist sie abgeschaltet. Behalte diese Regel bei, wenn du Animation ergänzt.

## Quellen

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md), Abschnitt zu `banner.py`
