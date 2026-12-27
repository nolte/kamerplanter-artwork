---
title: Icon-Set
audience: [user, contributor]
content_mode: reference
track: user-docs
last_updated: 2026-12-27
---

# Icon-Set

Welche Darstellung für welches Konzept gilt, in jeder Kamerplanter-Anwendung: Web-App, Home-Assistant-Integration und Android-App. Die Quelle ist [`style/icon-registry.yaml`](https://github.com/nolte/kamerplanter-artwork/blob/develop/style/icon-registry.yaml); diese Seite beschreibt ihre Einträge.

## Vier Darstellungen je Konzept

| Darstellung | Feld | Was es ist | Wo es steht |
|---|---|---|---|
| Glyphe | `mdi` | einfarbiges Zeichen aus den [Material Design Icons](https://pictogrammers.com/library/mdi/), 24 px, wird vom Theme eingefärbt | Navigation, Tabs, Chips, Buttons, Home-Assistant-Entities und -Aktionen (`mdi:<name>`) |
| Emoji | `emoji` | Piktogramm für reinen Text | Titel von Kalendereinträgen in Home Assistant |
| Illustration | `illustration` | mehrfarbiges Kami-Bild aus `exports/` | Seitenköpfe, Leerzustände, Phasen-Zeitleiste, Lovelace-Karten |
| Farbe | `color` | Farbton für helles und dunkles Theme | Phasen-Badges, Zeitleisten, Diagramme |

Die Glyphe ist die einzige Pflichtangabe. Die Schlüssel sind die Bezeichner des Backends (Enum-Werte und Phasennamen), sodass keine Anwendung eine eigene Zuordnung braucht.

## Regeln

- **Ein Konzept, eine Glyphe.** Gießen ist überall die Gießkanne, nie ein Tropfen oder eine Dusche.
- **Illustrationen sind keine Icons.** Kami-Bilder sind unter etwa 48 px nicht lesbar und lassen sich nicht einfärben. Kleine Flächen bekommen die Glyphe.
- **Farbe nie allein.** Eine Phase oder ein Zustand trägt immer zusätzlich Glyphe oder Beschriftung.
- **Phasen ohne eigenen Eintrag** übernehmen Glyphe, Bild und Farbe der Phase, auf die das Backend sie abbildet, etwa `winter_rest` auf `dormancy`.

## Konzepte

| Schlüssel | Glyphe | Emoji | Illustration | Bedeutung |
|---|---|:-:|:-:|---|
| `plant` | :material-flower:{ .lg } `flower` | 🌱 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-plants.svg" width="72" alt="plant"> | Blüte. Steht für eine einzelne Pflanze und für die Pflanzenliste. |
| `location` | :material-map-marker:{ .lg } `map-marker` | – | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-locations.svg" width="72" alt="location"> | Kartennadel. Steht für Standort, Site und Stellplatz. |
| `task` | :material-clipboard-check-outline:{ .lg } `clipboard-check-outline` | 📌 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tasks.svg" width="72" alt="task"> | Klemmbrett mit Haken. Steht für eine Aufgabe und für Aufgabenlisten. |
| `overdue` | :material-alert-circle:{ .lg } `alert-circle` | – | – | Ausrufezeichen im Kreis. Steht für „überfällig“ und „braucht Aufmerksamkeit“, unabhängig vom Fachgebiet. |
| `watering` | :material-watering-can:{ .lg } `watering-can` | 💧 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-watering.svg" width="72" alt="watering"> | Gießkanne. Steht für das Gießen als Handlung und für den nächsten Gießtermin. |
| `fertilizing` | :material-bottle-tonic:{ .lg } `bottle-tonic` | 🧪 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-fertilizer.svg" width="72" alt="fertilizing"> | Flasche. Steht für Düngen, Dünger und Nährlösung. |
| `tank` | :material-barrel:{ .lg } `barrel` | – | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tanks.svg" width="72" alt="tank"> | Fass. Steht für einen Tank und seinen Vorrat, nicht für das Gießen. |
| `humidity` | :material-water-percent:{ .lg } `water-percent` | – | – | Tropfen mit Prozentzeichen. Steht für Luftfeuchte, nicht für Wasser oder Gießen. |
| `repotting` | :material-flower-pollen:{ .lg } `flower-pollen` | 🪴 | – | Blüte mit Pollen. Steht für Umtopfen und Umpflanzen. |
| `pruning` | :material-content-cut:{ .lg } `content-cut` | ✂️ | – | Schere. Steht für Rückschnitt, Entspitzen und Ausgeizen, nicht für die Ernte. |
| `pest` | :material-bug:{ .lg } `bug` | 🐛 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ipm.svg" width="72" alt="pest"> | Käfer. Steht für Schädlinge, Schädlingskontrolle und Befallsdruck. |

## Wachstumsphasen

Die Reihenfolge folgt dem Lebenszyklus. Die Farbspalte zeigt oben den Ton für das helle, unten den für das dunkle Theme.

| Schlüssel | Glyphe | Emoji | Illustration | Farbe | Bedeutung |
|---|---|:-:|:-:|---|---|
| `germination` | :material-seed-outline:{ .lg } `seed-outline` | 🌱 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-germination.svg" width="72" alt="germination"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#81C784;vertical-align:middle"></span> `#81C784`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#A5D6A7;vertical-align:middle"></span> `#A5D6A7` | Samenkorn. Der Samen quillt und keimt. |
| `seedling` | :material-sprout:{ .lg } `sprout` | 🌿 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-seedling.svg" width="72" alt="seedling"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#66BB6A;vertical-align:middle"></span> `#66BB6A`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#81C784;vertical-align:middle"></span> `#81C784` | Keimling mit zwei Blättern. Die ersten Blätter sind da. |
| `juvenile` | :material-sprout-outline:{ .lg } `sprout-outline` | 🌻 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-juvenile.svg" width="72" alt="juvenile"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9CCC65;vertical-align:middle"></span> `#9CCC65`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#AED581;vertical-align:middle"></span> `#AED581` | Keimling als Umriss. Die Jungpflanze wächst, blüht aber noch nicht. |
| `vegetative` | :material-leaf:{ .lg } `leaf` | 🌾 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-vegetative.svg" width="72" alt="vegetative"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#43A047;vertical-align:middle"></span> `#43A047`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#66BB6A;vertical-align:middle"></span> `#66BB6A` | Blatt. Die Pflanze bildet Blattmasse. |
| `leaf_phase` | :material-leaf-maple:{ .lg } `leaf-maple` | 🪴 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-leaf-phase.svg" width="72" alt="leaf_phase"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#43A047;vertical-align:middle"></span> `#43A047`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#66BB6A;vertical-align:middle"></span> `#66BB6A` | Ahornblatt. Blattphase von Zwiebel- und Knollenpflanzen; das eigene Blatt unterscheidet sie von „vegetativ“. |
| `climbing` | :material-ladder:{ .lg } `ladder` | 🪢 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-climbing.svg" width="72" alt="climbing"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#C0CA33;vertical-align:middle"></span> `#C0CA33`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#D4E157;vertical-align:middle"></span> `#D4E157` | Leiter. Die Pflanze rankt und braucht eine Kletterhilfe. |
| `mature` | :material-tree:{ .lg } `tree` | 🌳 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-mature.svg" width="72" alt="mature"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#2E7D32;vertical-align:middle"></span> `#2E7D32`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#43A047;vertical-align:middle"></span> `#43A047` | Baum. Die Pflanze ist ausgewachsen. |
| `short_day_induction` | :material-weather-night:{ .lg } `weather-night` | 🌙 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-short-day-induction.svg" width="72" alt="short_day_induction"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#7E57C2;vertical-align:middle"></span> `#7E57C2`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9575CD;vertical-align:middle"></span> `#9575CD` | Mond mit Sternen. Lange Nächte lösen die Blüte aus. |
| `flowering` | :material-flower:{ .lg } `flower` | 🌺 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-flowering.svg" width="72" alt="flowering"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#AB47BC;vertical-align:middle"></span> `#AB47BC`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#BA68C8;vertical-align:middle"></span> `#BA68C8` | Blüte. Die Pflanze blüht. |
| `ripening` | :material-fruit-grapes:{ .lg } `fruit-grapes` | 🍇 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-ripening.svg" width="72" alt="ripening"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF8A65;vertical-align:middle"></span> `#FF8A65`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFAB91;vertical-align:middle"></span> `#FFAB91` | Trauben. Die Früchte reifen. |
| `flushing` | :material-water:{ .lg } `water` | 💧 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-flushing.svg" width="72" alt="flushing"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#42A5F5;vertical-align:middle"></span> `#42A5F5`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#64B5F6;vertical-align:middle"></span> `#64B5F6` | Wassertropfen. Vor der Ernte wird nur noch mit Wasser gespült. |
| `harvest` | :material-basket:{ .lg } `basket` | 🧺 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-harvest.svg" width="72" alt="harvest"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#EF5350;vertical-align:middle"></span> `#EF5350`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#E57373;vertical-align:middle"></span> `#E57373` | Korb. Es wird geerntet; der Korb steht auch für das Ernte-Modul. |
| `drying` | :material-weather-windy:{ .lg } `weather-windy` | 🌬️ | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-drying.svg" width="72" alt="drying"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF7043;vertical-align:middle"></span> `#FF7043`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF8A65;vertical-align:middle"></span> `#FF8A65` | Wind. Das Erntegut trocknet. |
| `curing` | :material-archive-outline:{ .lg } `archive-outline` | 🏺 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-curing.svg" width="72" alt="curing"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFA726;vertical-align:middle"></span> `#FFA726`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFB74D;vertical-align:middle"></span> `#FFB74D` | Vorratsbox. Das Erntegut reift im geschlossenen Behälter nach. |
| `senescence` | :material-leaf-off:{ .lg } `leaf-off` | 🍂 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-senescence.svg" width="72" alt="senescence"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#8D6E63;vertical-align:middle"></span> `#8D6E63`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#A1887F;vertical-align:middle"></span> `#A1887F` | Durchgestrichenes Blatt. Die Pflanze altert und zieht ein. |
| `dormancy` | :material-snowflake:{ .lg } `snowflake` | ❄️ | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-dormancy.svg" width="72" alt="dormancy"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#78909C;vertical-align:middle"></span> `#78909C`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90A4AE;vertical-align:middle"></span> `#90A4AE` | Schneeflocke. Die Pflanze ruht. |

## Eintrag ergänzen

1. Den Schlüssel aus dem Backend übernehmen, in `snake_case`.
2. Eine Glyphe wählen, die noch kein anderes Konzept derselben Gruppe trägt, und unter `mdi` eintragen.
3. Emoji, Illustration und Farbe ergänzen, soweit vorhanden. Phasen brauchen alle drei.
4. Die Zeile auf dieser Seite in beiden Sprachen nachtragen.
5. `task test` ausführen. Der Test prüft, dass die Glyphe existiert, die Illustration vorliegt und diese Seite den Schlüssel nennt.
