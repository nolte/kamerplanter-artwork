---
title: Referenzen
audience: [user, contributor]
content_mode: meta
track: developer-docs
last_updated: 2026-12-26
---

# Referenzen

Nachschlageseiten. Die verbindlichen Designdokumente selbst liegen neben den Assets; diese Seiten fassen sie zusammen und verweisen auf die Quelle.

| Referenz | Inhalt |
|---|---|
| [Kami-Charakterreferenz](kami-character.md) | Anatomie, Palette, Emotionen, Größenstufen, Verbotsliste |
| [Asset-Katalog](asset-catalog.md) | jeder Export-Ordner mit Vorschaubildern |
| [Icon-Set](icon-set.md) | Glyphe, Emoji, Illustration und Farbe je Konzept und Wachstumsphase, für alle Anwendungen |
| [Namenskonventionen](naming-conventions.md) | Dateinamensmuster je Asset-Typ |
| [Render-Pipeline](render-pipeline.md) | Befehle, Manifest-Felder, Job-Zustände, Provider |

## Quelldokumente

| Dokument | Rolle |
|---|---|
| [`characters/kami/KAMI-CHARACTER-REFERENCE.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/characters/kami/KAMI-CHARACTER-REFERENCE.md) | verbindliche Kami-Referenz, bei jeder Generierung anzuwenden |
| [`style/design-guide.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/style/design-guide.md) | generatorunabhängiger Design-Guide für alle visuellen Assets |
| [`style/icon-registry.yaml`](https://github.com/nolte/kamerplanter-artwork/blob/develop/style/icon-registry.yaml) | gemeinsame Zuordnung von Konzept zu Icon für alle Apps: MDI-Glyphe, Emoji, Kami-Illustration und Farbe je Konzept und Wachstumsphase |
| [`brand/UI-NFR-009_Visual-Identity-Brand-Design.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/brand/UI-NFR-009_Visual-Identity-Brand-Design.md) | Anforderungen an Logo, App-Icon, Illustrationsstil und Farbsystem |
| [`prompts/_index.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/prompts/_index.md) | Register: Prompt-Dokument, Motiv, Ziel-Asset, Status, Audit-Lücke |
| [`prompts/_generation-manifest.yaml`](https://github.com/nolte/kamerplanter-artwork/blob/develop/prompts/_generation-manifest.yaml) | maschinenlesbare Render-Jobs |
| [`analysis/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/analysis) | Audits, aus denen sich fehlende oder abweichende Assets ergeben |

Pfade wie `src/frontend/…` in diesen Dokumenten beziehen sich auf das Repository `kamerplanter`, aus dem sie kopiert wurden.
