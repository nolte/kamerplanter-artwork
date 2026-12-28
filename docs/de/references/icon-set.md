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

Die Android-App zeichnet ihre Icons aus einer anderen Icon-Bibliothek, der die meisten dieser Glyphen fehlen. Sie übernimmt jede Glyphe als Vector Drawable aus [`exports/icons/android/drawable/`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/android/README.md): `watering-can` heißt dort `ic_mdi_watering_can`.

## Regeln

- **Ein Konzept, eine Glyphe.** Gießen ist überall die Gießkanne, nie ein Tropfen oder eine Dusche.
- **Ein Schlüssel, eine Glyphe.** Steht derselbe Schlüssel in mehreren Gruppen, etwa `harvest` als Phase, Aufgabe und Modul, trägt er überall dieselbe Glyphe.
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
| `pruning` | :material-content-cut:{ .lg } `content-cut` | ✂️ | – | Schere. Steht für Rückschnitt und Entspitzen, nicht für die Ernte. |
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

## Pflegetypen

Erinnerungen der Pflegeplanung (`ReminderType`).

| Schlüssel | Glyphe | Emoji | Bedeutung |
|---|---|:-:|---|
| `watering` | :material-watering-can:{ .lg } `watering-can` | 💧 | Gießkanne. Gießen. |
| `fertilizing` | :material-bottle-tonic:{ .lg } `bottle-tonic` | 🧪 | Flasche. Düngen. |
| `repotting` | :material-flower-pollen:{ .lg } `flower-pollen` | 🪴 | Blüte mit Pollen. Umtopfen. |
| `pest_check` | :material-bug:{ .lg } `bug` | 🐛 | Käfer. Schädlingskontrolle. |
| `location_check` | :material-map-marker:{ .lg } `map-marker` | – | Kartennadel. Standort prüfen. |
| `humidity_check` | :material-water-percent:{ .lg } `water-percent` | – | Tropfen mit Prozentzeichen. Luftfeuchte prüfen. |
| `deadheading` | :material-flower-outline:{ .lg } `flower-outline` | 🌺 | Blüte als Umriss. Verblühtes entfernen. |
| `tuber_dig` | :material-shovel:{ .lg } `shovel` | – | Schaufel. Knollen ausgraben. |
| `storage_check` | :material-package-variant-closed:{ .lg } `package-variant-closed` | – | Geschlossenes Paket. Lager kontrollieren. |
| `spring_uncover` | :material-weather-sunny:{ .lg } `weather-sunny` | ☀️ | Sonne. Winterschutz im Frühjahr abnehmen. |
| `winter_protection` | :material-snowflake:{ .lg } `snowflake` | ❄️ | Schneeflocke. Winterschutz anbringen. |
| `dormancy_health_check` | :material-sleep:{ .lg } `sleep` | – | Schlafzeichen. Gesundheit in der Ruhephase prüfen. |
| `quarter_climate_check` | :material-home-thermometer:{ .lg } `home-thermometer` | – | Haus mit Thermometer. Klima im Winterquartier prüfen. |

## Aufgabenkategorien

Kategorien von Aufgaben (`TaskCategory`). Mehrere Kategorien teilen sich ein Emoji; die Glyphe ist je Kategorie eindeutig.

| Schlüssel | Glyphe | Emoji | Bedeutung |
|---|---|:-:|---|
| `training` | :material-arrow-expand-horizontal:{ .lg } `arrow-expand-horizontal` | ✂️ | Pfeile nach außen. Triebe formen und herunterbinden. |
| `pruning` | :material-content-cut:{ .lg } `content-cut` | ✂️ | Schere. Rückschnitt. |
| `ausgeizen` | :material-scissors-cutting:{ .lg } `scissors-cutting` | ✂️ | Schere beim Schnitt. Geiztriebe ausbrechen. |
| `transplant` | :material-flower-pollen:{ .lg } `flower-pollen` | 🪴 | Blüte mit Pollen. Umpflanzen. |
| `feeding` | :material-bottle-tonic:{ .lg } `bottle-tonic` | 🧪 | Flasche. Düngen. |
| `ipm` | :material-shield-bug:{ .lg } `shield-bug` | 🐛 | Schild mit Käfer. Integrierter Pflanzenschutz. |
| `harvest` | :material-basket:{ .lg } `basket` | 🧺 | Korb. Ernten. |
| `observation` | :material-eye-outline:{ .lg } `eye-outline` | 👁️ | Auge. Beobachten. |
| `maintenance` | :material-wrench:{ .lg } `wrench` | 🔧 | Schraubenschlüssel. Wartung. |
| `care_reminder` | :material-bell:{ .lg } `bell` | 🪴 | Glocke. Pflege-Erinnerung. |
| `seasonal` | :material-sun-snowflake-variant:{ .lg } `sun-snowflake-variant` | 🍂 | Sonne und Schneeflocke. Saisonale Arbeit. |
| `phenological` | :material-flower-tulip:{ .lg } `flower-tulip` | 🌺 | Tulpe. Arbeit nach phänologischem Zeiger. |
| `watering` | :material-watering-can:{ .lg } `watering-can` | 💧 | Gießkanne. Gießen. |
| `pest_control` | :material-spray:{ .lg } `spray` | 🐛 | Sprühflasche. Schädlinge bekämpfen. |
| `monitoring` | :material-magnify:{ .lg } `magnify` | 🔍 | Lupe. Kontrollieren und messen. |
| `cleaning` | :material-broom:{ .lg } `broom` | 🧹 | Besen. Reinigen. |
| `mulching` | :material-grass:{ .lg } `grass` | 🍂 | Grasbüschel. Mulchen. |
| `weeding` | :material-sickle:{ .lg } `sickle` | 🌿 | Sichel. Unkraut jäten. |
| `soil_loosening` | :material-pitchfork:{ .lg } `pitchfork` | 🪱 | Grabegabel. Boden lockern. |
| `sowing` | :material-seed:{ .lg } `seed` | 🌱 | Samenkorn. Aussäen. |
| `pricking_out` | :material-sprout:{ .lg } `sprout` | 🌱 | Keimling. Pikieren. |
| `soil_amendment` | :material-shovel:{ .lg } `shovel` | 🪱 | Schaufel. Boden verbessern. |
| `liming` | :material-shaker-outline:{ .lg } `shaker-outline` | 🪱 | Streuer. Kalken. |
| `ph_adjustment` | :material-ph:{ .lg } `ph` | 🧪 | Schriftzug pH. pH-Wert einstellen. |
| `ec_check` | :material-flash:{ .lg } `flash` | 🧪 | Blitz. Leitwert prüfen. |
| `flush` | :material-water:{ .lg } `water` | 💧 | Wassertropfen. Spülen. |
| `thinning` | :material-seed-off-outline:{ .lg } `seed-off-outline` | ✂️ | Durchgestrichenes Samenkorn. Ausdünnen. |
| `hilling` | :material-image-filter-hdr:{ .lg } `image-filter-hdr` | 🪱 | Hügel. Anhäufeln. |
| `tillage` | :material-tractor:{ .lg } `tractor` | 🪱 | Traktor. Boden bearbeiten. |
| `covering` | :material-layers-plus:{ .lg } `layers-plus` | ❄️ | Lagen mit Plus. Abdecken. |
| `uncovering` | :material-layers-minus:{ .lg } `layers-minus` | ☀️ | Lagen mit Minus. Abdeckung entfernen. |
| `ventilating` | :material-fan:{ .lg } `fan` | 🌬️ | Ventilator. Lüften. |
| `clearing` | :material-rake:{ .lg } `rake` | 🧹 | Rechen. Beet räumen. |
| `soil_analysis` | :material-test-tube:{ .lg } `test-tube` | 🔍 | Reagenzglas. Bodenprobe. |
| `rainfall` | :material-weather-rainy:{ .lg } `weather-rainy` | 🌧️ | Regenwolke. Niederschlag. |
| `pollinating` | :material-bee-flower:{ .lg } `bee-flower` | 🐝 | Biene an Blüte. Bestäuben. |

## Kalenderkategorien

Kategorien von Kalendereinträgen (`CalendarEventCategory`), mit der Farbe des Eintrags.

| Schlüssel | Glyphe | Emoji | Farbe | Bedeutung |
|---|---|:-:|---|---|
| `training` | :material-arrow-expand-horizontal:{ .lg } `arrow-expand-horizontal` | ✂️ | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4CAF50;vertical-align:middle"></span> `#4CAF50`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#81C784;vertical-align:middle"></span> `#81C784` | Pfeile nach außen. Triebe formen. |
| `pruning` | :material-content-cut:{ .lg } `content-cut` | ✂️ | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#8BC34A;vertical-align:middle"></span> `#8BC34A`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#AED581;vertical-align:middle"></span> `#AED581` | Schere. Rückschnitt. |
| `transplanting` | :material-flower-pollen:{ .lg } `flower-pollen` | 🪴 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#795548;vertical-align:middle"></span> `#795548`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#A1887F;vertical-align:middle"></span> `#A1887F` | Blüte mit Pollen. Umpflanzen. |
| `feeding` | :material-bottle-tonic:{ .lg } `bottle-tonic` | 🧪 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#2196F3;vertical-align:middle"></span> `#2196F3`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#64B5F6;vertical-align:middle"></span> `#64B5F6` | Flasche. Düngen. |
| `ipm` | :material-shield-bug:{ .lg } `shield-bug` | 🐛 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF9800;vertical-align:middle"></span> `#FF9800`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFB74D;vertical-align:middle"></span> `#FFB74D` | Schild mit Käfer. Pflanzenschutz. |
| `harvest` | :material-basket:{ .lg } `basket` | 🧺 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#F44336;vertical-align:middle"></span> `#F44336`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#E57373;vertical-align:middle"></span> `#E57373` | Korb. Ernte. |
| `maintenance` | :material-wrench:{ .lg } `wrench` | 🔧 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9E9E9E;vertical-align:middle"></span> `#9E9E9E`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#BDBDBD;vertical-align:middle"></span> `#BDBDBD` | Schraubenschlüssel. Wartung. |
| `phase_transition` | :material-timeline-clock-outline:{ .lg } `timeline-clock-outline` | 📅 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9C27B0;vertical-align:middle"></span> `#9C27B0`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#BA68C8;vertical-align:middle"></span> `#BA68C8` | Zeitleiste mit Uhr. Phasenwechsel. |
| `tank_maintenance` | :material-barrel:{ .lg } `barrel` | 🔧 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#00BCD4;vertical-align:middle"></span> `#00BCD4`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4DD0E1;vertical-align:middle"></span> `#4DD0E1` | Fass. Tankwartung. |
| `watering_forecast` | :material-watering-can:{ .lg } `watering-can` | 💧 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#42A5F5;vertical-align:middle"></span> `#42A5F5`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90CAF9;vertical-align:middle"></span> `#90CAF9` | Gießkanne. Voraussichtlicher Gießtermin. |
| `custom` | :material-calendar-star:{ .lg } `calendar-star` | 📌 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#607D8B;vertical-align:middle"></span> `#607D8B`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90A4AE;vertical-align:middle"></span> `#90A4AE` | Kalender mit Stern. Eigener Termin. |

## Sensor-Metriken

Messgrößen, mit der Linienfarbe im Diagramm.

| Schlüssel | Glyphe | Farbe | Bedeutung |
|---|---|---|---|
| `ph` | :material-ph:{ .lg } `ph` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4CAF50;vertical-align:middle"></span> `#4CAF50`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#81C784;vertical-align:middle"></span> `#81C784` | Schriftzug pH. pH-Wert. |
| `ec_ms` | :material-flash:{ .lg } `flash` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF9800;vertical-align:middle"></span> `#FF9800`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFB74D;vertical-align:middle"></span> `#FFB74D` | Blitz. Elektrische Leitfähigkeit. |
| `water_temp_celsius` | :material-thermometer-water:{ .lg } `thermometer-water` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#2196F3;vertical-align:middle"></span> `#2196F3`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#64B5F6;vertical-align:middle"></span> `#64B5F6` | Thermometer im Wasser. Wassertemperatur. |
| `temperature_celsius` | :material-thermometer:{ .lg } `thermometer` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#F44336;vertical-align:middle"></span> `#F44336`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#E57373;vertical-align:middle"></span> `#E57373` | Thermometer. Lufttemperatur. |
| `humidity_percent` | :material-water-percent:{ .lg } `water-percent` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9C27B0;vertical-align:middle"></span> `#9C27B0`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#BA68C8;vertical-align:middle"></span> `#BA68C8` | Tropfen mit Prozentzeichen. Luftfeuchte. |
| `fill_level_percent` | :material-waves-arrow-up:{ .lg } `waves-arrow-up` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#00BCD4;vertical-align:middle"></span> `#00BCD4`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4DD0E1;vertical-align:middle"></span> `#4DD0E1` | Wellen mit Pfeil. Füllstand. |
| `co2_ppm` | :material-molecule-co2:{ .lg } `molecule-co2` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#795548;vertical-align:middle"></span> `#795548`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#A1887F;vertical-align:middle"></span> `#A1887F` | CO₂-Molekül. CO₂-Gehalt. |
| `vpd_kpa` | :material-gauge:{ .lg } `gauge` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#607D8B;vertical-align:middle"></span> `#607D8B`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90A4AE;vertical-align:middle"></span> `#90A4AE` | Zeigerinstrument. Dampfdruckdefizit. |
| `ppfd` | :material-white-balance-sunny:{ .lg } `white-balance-sunny` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFC107;vertical-align:middle"></span> `#FFC107`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFD54F;vertical-align:middle"></span> `#FFD54F` | Sonne. Lichtstärke. |
| `tds_ppm` | :material-water-opacity:{ .lg } `water-opacity` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF5722;vertical-align:middle"></span> `#FF5722`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF8A65;vertical-align:middle"></span> `#FF8A65` | Halb gefüllter Tropfen. Gelöste Stoffe. |
| `dissolved_oxygen_mgl` | :material-chart-bubble:{ .lg } `chart-bubble` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#03A9F4;vertical-align:middle"></span> `#03A9F4`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4FC3F7;vertical-align:middle"></span> `#4FC3F7` | Blasen. Gelöster Sauerstoff. |
| `orp_mv` | :material-sine-wave:{ .lg } `sine-wave` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#8BC34A;vertical-align:middle"></span> `#8BC34A`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#AED581;vertical-align:middle"></span> `#AED581` | Sinuswelle. Redoxpotenzial. |
| `other` | :material-chart-line:{ .lg } `chart-line` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#1976D2;vertical-align:middle"></span> `#1976D2`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90CAF9;vertical-align:middle"></span> `#90CAF9` | Liniendiagramm. Jede andere Messgröße. |

## Standorttypen

Arten von Standorten (`SiteType`).

| Schlüssel | Glyphe | Bedeutung |
|---|---|---|
| `outdoor` | :material-nature:{ .lg } `nature` | Baum. Freiland. |
| `greenhouse` | :material-greenhouse:{ .lg } `greenhouse` | Gewächshaus. |
| `indoor` | :material-home:{ .lg } `home` | Haus. Innenraum. |
| `windowsill` | :material-window-closed-variant:{ .lg } `window-closed-variant` | Fenster. Fensterbank. |
| `balcony` | :material-balcony:{ .lg } `balcony` | Balkon. |
| `grow_tent` | :material-tent:{ .lg } `tent` | Zelt. Growzelt. |

## Dringlichkeit und Schwere

Stufen für Aufgabenpriorität und Befallsdruck. Sie stehen nie ohne Beschriftung; die Farbe kommt vom Theme der Anwendung (Info, Warnung, Fehler).

| Schlüssel | Glyphe | Bedeutung |
|---|---|---|
| `none` | :material-check-circle-outline:{ .lg } `check-circle-outline` | Haken im Kreis. Kein Befund. |
| `low` | :material-information-outline:{ .lg } `information-outline` | i im Kreis. Niedrig. |
| `medium` | :material-alert-outline:{ .lg } `alert-outline` | Warndreieck als Umriss. Mittel. |
| `high` | :material-alert:{ .lg } `alert` | Gefülltes Warndreieck. Hoch. |
| `critical` | :material-alert-octagon:{ .lg } `alert-octagon` | Achteck mit Ausrufezeichen. Kritisch. |

## Module

Bereiche der Anwendung (`ModuleKey`) für Navigation und Seitenköpfe. Die Illustration ist das Titelbild des Moduls.

| Schlüssel | Glyphe | Illustration | Bedeutung |
|---|---|:-:|---|
| `dashboard` | :material-view-dashboard:{ .lg } `view-dashboard` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-dashboard.svg" width="72" alt="dashboard"> | Kacheln. Übersicht. |
| `plants` | :material-flower:{ .lg } `flower` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-plants.svg" width="72" alt="plants"> | Blüte. Pflanzen. |
| `locations` | :material-map-marker:{ .lg } `map-marker` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-locations.svg" width="72" alt="locations"> | Kartennadel. Standorte. |
| `garden_planner` | :material-floor-plan:{ .lg } `floor-plan` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-garden-planner.svg" width="72" alt="garden_planner"> | Grundriss. Gartenplaner. |
| `calendar` | :material-calendar-month:{ .lg } `calendar-month` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-calendar.svg" width="72" alt="calendar"> | Kalenderblatt. Kalender. |
| `tasks` | :material-clipboard-check-outline:{ .lg } `clipboard-check-outline` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tasks.svg" width="72" alt="tasks"> | Klemmbrett mit Haken. Aufgaben. |
| `watering` | :material-watering-can:{ .lg } `watering-can` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-watering.svg" width="72" alt="watering"> | Gießkanne. Gießen. |
| `nutrition` | :material-bottle-tonic:{ .lg } `bottle-tonic` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-fertilizer.svg" width="72" alt="nutrition"> | Flasche. Düngung und Nährstoffe. |
| `tanks` | :material-barrel:{ .lg } `barrel` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tanks.svg" width="72" alt="tanks"> | Fass. Tanks. |
| `aquaponics` | :material-fish:{ .lg } `fish` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-aquaponik.svg" width="72" alt="aquaponics"> | Fisch. Aquaponik. |
| `substrates` | :material-layers:{ .lg } `layers` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-substrates.svg" width="72" alt="substrates"> | Schichten. Substrate. |
| `phases` | :material-timeline-clock-outline:{ .lg } `timeline-clock-outline` | – | Zeitleiste mit Uhr. Wachstumsphasen. |
| `runs` | :material-playlist-check:{ .lg } `playlist-check` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-planting-runs.svg" width="72" alt="runs"> | Liste mit Haken. Pflanzdurchläufe. |
| `propagation` | :material-source-branch:{ .lg } `source-branch` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-propagation.svg" width="72" alt="propagation"> | Verzweigung. Vermehrung. |
| `ipm` | :material-shield-bug:{ .lg } `shield-bug` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ipm.svg" width="72" alt="ipm"> | Schild mit Käfer. Pflanzenschutz. |
| `harvest` | :material-basket:{ .lg } `basket` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-harvest.svg" width="72" alt="harvest"> | Korb. Ernte. |
| `post_harvest` | :material-archive-outline:{ .lg } `archive-outline` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-post-harvest.svg" width="72" alt="post_harvest"> | Vorratsbox. Nachernte. |
| `overwintering` | :material-snowflake:{ .lg } `snowflake` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ueberwinterung.svg" width="72" alt="overwintering"> | Schneeflocke. Überwinterung. |
| `diary` | :material-notebook-edit-outline:{ .lg } `notebook-edit-outline` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-diary.svg" width="72" alt="diary"> | Notizbuch mit Stift. Tagebuch. |
| `inventory` | :material-package-variant-closed:{ .lg } `package-variant-closed` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-inventree.svg" width="72" alt="inventory"> | Geschlossenes Paket. Inventar. |
| `master_data` | :material-database:{ .lg } `database` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-masterdata.svg" width="72" alt="master_data"> | Datenbank-Zylinder. Stammdaten. |
| `companion` | :material-handshake:{ .lg } `handshake` | – | Handschlag. Mischkultur. |
| `calculators` | :material-calculator:{ .lg } `calculator` | – | Taschenrechner. Berechnungen. |
| `automation` | :material-tune-variant:{ .lg } `tune-variant` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-environment.svg" width="72" alt="automation"> | Schieberegler. Umgebungssteuerung. |
| `ai` | :material-creation:{ .lg } `creation` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ki-recognition.svg" width="72" alt="ai"> | Funkeln. KI-Bilderkennung. |
| `ai_assistant` | :material-robot-happy-outline:{ .lg } `robot-happy-outline` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ki-assistent.svg" width="72" alt="ai_assistant"> | Freundlicher Roboter. KI-Assistent. |
| `glossary` | :material-book-open-variant:{ .lg } `book-open-variant` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-glossar.svg" width="72" alt="glossary"> | Offenes Buch. Glossar. |
| `onboarding` | :material-rocket-launch:{ .lg } `rocket-launch` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/onboarding/illustration-kami-willkommen.svg" width="72" alt="onboarding"> | Startende Rakete. Einstieg. |
| `settings` | :material-cog:{ .lg } `cog` | – | Zahnrad. Einstellungen. |

## Eintrag ergänzen

1. Den Schlüssel aus dem Backend übernehmen, in `snake_case`.
2. Eine Glyphe wählen, die noch kein anderes Konzept derselben Gruppe trägt, und unter `mdi` eintragen.
3. Emoji, Illustration und Farbe ergänzen, soweit vorhanden. Phasen brauchen alle drei.
4. Die Zeile auf dieser Seite in beiden Sprachen nachtragen.
5. `task kami:android-glyphs` ausführen, damit die Android-Drawables neu entstehen.
6. `task test` ausführen. Der Test prüft, dass die Glyphe existiert, die Illustration vorliegt, diese Seite den Schlüssel nennt und das Android-Drawable aktuell ist.
