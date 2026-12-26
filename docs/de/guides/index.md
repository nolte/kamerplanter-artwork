---
title: Anleitungen
audience: [user, contributor]
content_mode: meta
track: developer-docs
last_updated: 2026-12-26
---

# Anleitungen

Aufgabenorientierte Anleitungen. Jede setzt [Dein erstes Asset](../getting-started/first-asset.md) voraus – außer der ersten, die sich an Leute richtet, die Assets nur verwenden.

| Anleitung | Nutze sie, wenn du … |
|---|---|
| [Exportierte Assets verwenden](use-assets.md) | ein Icon, eine Illustration oder ein Banner in ein Anwendungs-Repository übernehmen willst |
| [Illustrationen komponieren](compose-illustrations.md) | eine der geskripteten SVG-Serien zeichnen oder ändern willst |
| [Bilder rendern und prüfen](render-and-review.md) | Bilder mit FLUX erzeugen und durch die Prüfung schicken willst |
| [Vektorisieren und exportieren](vectorize-and-export.md) | aus einem freigegebenen PNG ein sauberes SVG unter `exports/` machen willst |
| [Banner und Social Previews](banners-and-social.md) | README-Banner, Kacheln und Social Previews neu rendern willst |
| [Dokumentation bauen und veröffentlichen](build-docs.md) | an dieser Dokumentation arbeiten willst |

## Die zwei Produktionswege

Ein Asset gelangt auf einem von zwei Wegen nach `exports/`. Komponierte Serien überspringen Generierung und Prüfung vollständig.

```mermaid
flowchart LR
    A[Briefing] --> B{Motiv passt in eine<br/>geskriptete Serie?}
    B -- ja --> C[Als SVG komponieren<br/>scripts/kami/*.py]
    B -- nein --> D[Prompt-Dokument<br/>und Manifest-Job]
    D --> E[Mit FLUX erzeugen]
    E --> F{Prüfung gegen die<br/>Charakterreferenz}
    F -- abgelehnt --> E
    F -- freigegeben --> G[Vektorisieren]
    C --> H[Datei in exports/]
    G --> H
```
