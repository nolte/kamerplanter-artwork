---
title: Kami-Charakterreferenz
audience: [user, contributor]
content_mode: reference
track: developer-docs
last_updated: 2026-12-26
---

# Kami-Charakterreferenz

Eine Zusammenfassung der verbindlichen Regeln für das Zeichnen von Kami. Maßgeblich ist [`KAMI-CHARACTER-REFERENCE.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/characters/kami/KAMI-CHARACTER-REFERENCE.md); die Abschnittsnummern unten beziehen sich darauf.

<img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/characters/kami/reference/base/kami-base.svg" width="220" alt="Kami, die Basiszeichnung">

## Identität

Kami ist ein freundlicher Terrakotta-Blumentopf mit Gesicht; aus ihm wächst ein Keimling mit zwei Blättern. Das Leitmotiv ist „Natur trifft Technologie“: ein moderner, flächiger Comic-Stil, verspielt und zugleich professionell.

## Anatomie (§2)

| Teil | Regel |
|---|---|
| Gesicht | zwei runde Augen mit Glanzpunkt und ein kleines Lächeln, **auf dem Topf** |
| Arme | zwei kräftige dunkelgrüne Striche mit runder Kugelhand, am Topf angesetzt |
| Blätter | schlichtes Laub mit Mittelader — **niemals ein Gesicht auf den Blättern** |
| Proportionen | Blätter etwa 45 %, Stängel 10–15 %, Topf 35–40 % der Gesamthöhe |
| Aufbau | einfache geometrische Formen, bei vollem Detail unter 25 Pfade je SVG |

Ein Gesicht auf den Blättern ist der häufigste Generierungsfehler.

## Körperfarben (§3.1)

| Element | Hex |
|---|---|
| Blätter Basis / Highlight / Schatten | `#66bb6a` / `#98ee99` / `#2e7d32` |
| Stängel | `#43a047` |
| Topf Basis / Dekostreifen / Schatten | `#8d6e63` / `#a1887f` / `#6d4c41` |
| Erde | `#795548` |

## Kontur (§3.2)

| Modus | Hex |
|---|---|
| Hell | `#1b5e20` |
| Dunkel | `#c8e6c9` |

Konturen sind immer dunkel- oder hellgrün. Reines Schwarz kommt nur in der Monochrom-Variante vor.

## Akzentfarben (§3.3)

Reserviert für Requisiten und Kontext, nie für Kamis Körper.

| Rolle | Hex |
|---|---|
| Wasser, Bewässerung | `#4fc3f7` |
| Nährlösung | `#4dd0e1` |
| Sonnenlicht | `#ffb74d` |
| Warnung | `#ed6c02` |
| Fehler, Schädlinge | `#d32f2f` |
| Indigo, Technik | `#5c6bc0` |
| Blüte | `#ab47bc` |
| Ernte, Gold | `#ffa726` |
| Neutralgrau / Dunkelgrau | `#bdbdbd` / `#9e9e9e` |
| Warmes Braun | `#795548` |

## Emotionen (§4.2, §10)

Die Stimmung tragen Blattpose, Augen, Mund und Arme.

| Emotion | Typischer Einsatz |
|---|---|
| Happy | Standard, Profilbild, neutrale Zustände |
| Stolz / zufrieden | Füllstand 60 %, korrekte Werte, Bestätigung |
| Glücklich / begeistert | Füllstand 80 %, guter Fortschritt |
| Triumphierend / feiernd | Füllstand 100 %, Ernte, Phasenwechsel |
| Besorgt / unsicher | Füllstand 20 %, unklarer Status, Warnung |
| Skeptisch / nachdenklich | Füllstand 40 %, Suche, Analyse |
| Panisch / erschrocken | Füllstand 0 %, kritischer Fehler |
| Traurig / enttäuscht | Fehler, Verbindungsproblem, fehlgeschlagene Aktion |
| Konzentriert / fokussiert | Mischvorgang, präzise Arbeit |
| Neugierig / suchend | leere Listen, Empty State, Laden |
| Einladend / willkommen | Onboarding, Login, erste Nutzung |
| Friedlich / genießerisch | Blühphase, ruhige Szene |
| Energisch / kraftvoll | vegetative Phase, optimaler Zustand |

## Größenstufen (§5)

Icons werden nicht verkleinert; jede Größe hat ihre eigene Detailstufe.

| Größe | Detail | Pfade |
|---|---|---|
| ab 512 px | volle Details | etwa 25 |
| 256 px | reduzierte Highlights und Schatten, Erde als Linie | etwa 18 |
| 128 px | einfarbige Flächen, Augen als Punkte, Mund als Linie | etwa 12 |
| 64 px | Silhouetten, zwei Punkte als Augen, kein Mund, keine Arme | etwa 8 |
| 32 px | nur Grundform: zwei Blätter und ein Trapez-Topf | etwa 5 |

## Verbotsliste (§8)

- Fotorealismus, 3D-Rendering, realistische Texturen
- Verlaufsfüllungen und harte Schlagschatten
- Text, Buchstaben, Zahlen, Beschriftungen, Wasserzeichen
- schwarze Konturen
- komplexe Hintergründe oder Szenerien
- generischer Clip-Art- oder kindlicher Cartoon-Stil
- Elemente dünner als 3 px
- mehr als 10 unterschiedliche Farben je Bild

Die komponierten SVG-Serien nutzen als dokumentierte Ausnahme einen weichen 3D-Look; siehe [Illustrationen komponieren](../guides/compose-illustrations.md).

## Referenzbild-Set (§11)

Freigegebene Master-Bilder liegen unter [`characters/kami/reference/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/characters/kami/reference):

| Ordner | Inhalt |
|---|---|
| `base/` | handgezeichnete Vektorbasis und ihre Varianten |
| `turnaround/` | Ansichten von mehreren Seiten |
| `pose/` | Aktionsposen mit gezeichneten Armen |
| `emotion/` | ein Bild je Emotion |
| `size/` | die fünf Größenstufen |
| `leaves/` | Blattposen, Blattumrisse, Welkestufen |
| `usecase/` | Ausstattung und Requisiten je Anwendungsfall |

## Quellen

- [`characters/kami/KAMI-CHARACTER-REFERENCE.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/characters/kami/KAMI-CHARACTER-REFERENCE.md)
- [`style/design-guide.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/style/design-guide.md)
