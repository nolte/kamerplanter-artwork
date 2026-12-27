---
title: Icon set
audience: [user, contributor]
content_mode: reference
track: user-docs
last_updated: 2026-12-27
---

# Icon set

Which visual stands for which concept in every Kamerplanter application: the web app, the Home Assistant integration and the Android app. The source is [`style/icon-registry.yaml`](https://github.com/nolte/kamerplanter-artwork/blob/develop/style/icon-registry.yaml); this page describes its entries.

## Four visuals per concept

| Visual | Field | What it is | Where it appears |
|---|---|---|---|
| Glyph | `mdi` | single-color sign from the [Material Design Icons](https://pictogrammers.com/library/mdi/), 24 px, tinted by the theme | navigation, tabs, chips, buttons, Home Assistant entities and actions (`mdi:<name>`) |
| Emoji | `emoji` | pictogram for plain text | titles of calendar events in Home Assistant |
| Illustration | `illustration` | multi-color Kami image from `exports/` | page headers, empty states, phase timeline, Lovelace cards |
| Color | `color` | tone for the light and the dark theme | phase badges, timelines, charts |

The glyph is the only required field. The keys are the backend's identifiers (enum values and phase names), so no application needs a mapping of its own.

## Rules

- **One concept, one glyph.** Watering is the watering can everywhere, never a drop or a shower.
- **Illustrations are not icons.** Kami images are not legible below about 48 px and cannot be tinted. Small areas get the glyph.
- **Never color alone.** A phase or a state always carries a glyph or a label as well.
- **Phases without an entry of their own** take the glyph, image and color of the phase the backend maps them to, for example `winter_rest` to `dormancy`.

## Concepts

| Key | Glyph | Emoji | Illustration | Meaning |
|---|---|:-:|:-:|---|
| `plant` | :material-flower:{ .lg } `flower` | 🌱 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-plants.svg" width="72" alt="plant"> | Blossom. Stands for a single plant and for the plant list. |
| `location` | :material-map-marker:{ .lg } `map-marker` | – | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-locations.svg" width="72" alt="location"> | Map pin. Stands for a site, a location and a slot. |
| `task` | :material-clipboard-check-outline:{ .lg } `clipboard-check-outline` | 📌 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tasks.svg" width="72" alt="task"> | Clipboard with a check mark. Stands for a task and for task lists. |
| `overdue` | :material-alert-circle:{ .lg } `alert-circle` | – | – | Exclamation mark in a circle. Stands for "overdue" and "needs attention" in every domain. |
| `watering` | :material-watering-can:{ .lg } `watering-can` | 💧 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-watering.svg" width="72" alt="watering"> | Watering can. Stands for the act of watering and for the next watering date. |
| `fertilizing` | :material-bottle-tonic:{ .lg } `bottle-tonic` | 🧪 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-fertilizer.svg" width="72" alt="fertilizing"> | Bottle. Stands for fertilizing, fertilizer and nutrient solution. |
| `tank` | :material-barrel:{ .lg } `barrel` | – | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tanks.svg" width="72" alt="tank"> | Barrel. Stands for a tank and its supply, not for watering. |
| `humidity` | :material-water-percent:{ .lg } `water-percent` | – | – | Drop with a percent sign. Stands for air humidity, not for water or watering. |
| `repotting` | :material-flower-pollen:{ .lg } `flower-pollen` | 🪴 | – | Blossom with pollen. Stands for repotting and transplanting. |
| `pruning` | :material-content-cut:{ .lg } `content-cut` | ✂️ | – | Scissors. Stands for pruning, topping and removing side shoots, not for the harvest. |
| `pest` | :material-bug:{ .lg } `bug` | 🐛 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ipm.svg" width="72" alt="pest"> | Beetle. Stands for pests, pest checks and pest pressure. |

## Growth phases

The order follows the life cycle. The color column shows the tone for the light theme on top and for the dark theme below.

| Key | Glyph | Emoji | Illustration | Color | Meaning |
|---|---|:-:|:-:|---|---|
| `germination` | :material-seed-outline:{ .lg } `seed-outline` | 🌱 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-germination.svg" width="72" alt="germination"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#81C784;vertical-align:middle"></span> `#81C784`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#A5D6A7;vertical-align:middle"></span> `#A5D6A7` | Seed. The seed swells and germinates. |
| `seedling` | :material-sprout:{ .lg } `sprout` | 🌿 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-seedling.svg" width="72" alt="seedling"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#66BB6A;vertical-align:middle"></span> `#66BB6A`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#81C784;vertical-align:middle"></span> `#81C784` | Sprout with two leaves. The first leaves are out. |
| `juvenile` | :material-sprout-outline:{ .lg } `sprout-outline` | 🌻 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-juvenile.svg" width="72" alt="juvenile"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9CCC65;vertical-align:middle"></span> `#9CCC65`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#AED581;vertical-align:middle"></span> `#AED581` | Sprout as an outline. The young plant grows but does not flower yet. |
| `vegetative` | :material-leaf:{ .lg } `leaf` | 🌾 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-vegetative.svg" width="72" alt="vegetative"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#43A047;vertical-align:middle"></span> `#43A047`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#66BB6A;vertical-align:middle"></span> `#66BB6A` | Leaf. The plant builds foliage. |
| `leaf_phase` | :material-leaf-maple:{ .lg } `leaf-maple` | 🪴 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-leaf-phase.svg" width="72" alt="leaf_phase"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#43A047;vertical-align:middle"></span> `#43A047`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#66BB6A;vertical-align:middle"></span> `#66BB6A` | Maple leaf. Leaf phase of bulb and tuber plants; its own leaf sets it apart from "vegetative". |
| `climbing` | :material-ladder:{ .lg } `ladder` | 🪢 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-climbing.svg" width="72" alt="climbing"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#C0CA33;vertical-align:middle"></span> `#C0CA33`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#D4E157;vertical-align:middle"></span> `#D4E157` | Ladder. The plant climbs and needs a support. |
| `mature` | :material-tree:{ .lg } `tree` | 🌳 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-mature.svg" width="72" alt="mature"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#2E7D32;vertical-align:middle"></span> `#2E7D32`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#43A047;vertical-align:middle"></span> `#43A047` | Tree. The plant is fully grown. |
| `short_day_induction` | :material-weather-night:{ .lg } `weather-night` | 🌙 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-short-day-induction.svg" width="72" alt="short_day_induction"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#7E57C2;vertical-align:middle"></span> `#7E57C2`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9575CD;vertical-align:middle"></span> `#9575CD` | Moon with stars. Long nights trigger flowering. |
| `flowering` | :material-flower:{ .lg } `flower` | 🌺 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-flowering.svg" width="72" alt="flowering"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#AB47BC;vertical-align:middle"></span> `#AB47BC`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#BA68C8;vertical-align:middle"></span> `#BA68C8` | Blossom. The plant flowers. |
| `ripening` | :material-fruit-grapes:{ .lg } `fruit-grapes` | 🍇 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-ripening.svg" width="72" alt="ripening"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF8A65;vertical-align:middle"></span> `#FF8A65`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFAB91;vertical-align:middle"></span> `#FFAB91` | Grapes. The fruit ripens. |
| `flushing` | :material-water:{ .lg } `water` | 💧 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-flushing.svg" width="72" alt="flushing"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#42A5F5;vertical-align:middle"></span> `#42A5F5`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#64B5F6;vertical-align:middle"></span> `#64B5F6` | Water drop. Before the harvest the plant gets plain water only. |
| `harvest` | :material-basket:{ .lg } `basket` | 🧺 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-harvest.svg" width="72" alt="harvest"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#EF5350;vertical-align:middle"></span> `#EF5350`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#E57373;vertical-align:middle"></span> `#E57373` | Basket. The plant is harvested; the basket also stands for the harvest module. |
| `drying` | :material-weather-windy:{ .lg } `weather-windy` | 🌬️ | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-drying.svg" width="72" alt="drying"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF7043;vertical-align:middle"></span> `#FF7043`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF8A65;vertical-align:middle"></span> `#FF8A65` | Wind. The harvest dries. |
| `curing` | :material-archive-outline:{ .lg } `archive-outline` | 🏺 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-curing.svg" width="72" alt="curing"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFA726;vertical-align:middle"></span> `#FFA726`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFB74D;vertical-align:middle"></span> `#FFB74D` | Storage box. The harvest cures in a closed container. |
| `senescence` | :material-leaf-off:{ .lg } `leaf-off` | 🍂 | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-senescence.svg" width="72" alt="senescence"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#8D6E63;vertical-align:middle"></span> `#8D6E63`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#A1887F;vertical-align:middle"></span> `#A1887F` | Crossed-out leaf. The plant ages and dies back. |
| `dormancy` | :material-snowflake:{ .lg } `snowflake` | ❄️ | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/phases/timeline-kami-phase-dormancy.svg" width="72" alt="dormancy"> | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#78909C;vertical-align:middle"></span> `#78909C`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90A4AE;vertical-align:middle"></span> `#90A4AE` | Snowflake. The plant rests. |

## Add an entry

1. Take the key from the backend, in `snake_case`.
2. Choose a glyph that no other concept of the same group carries, and enter it under `mdi`.
3. Add emoji, illustration and color where they exist. Phases need all three.
4. Add the row on this page in both languages.
5. Run `task test`. The test checks that the glyph exists, the illustration is present and this page names the key.
