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

The Android app draws its icons from another icon library, which lacks most of these glyphs. It takes each glyph as a vector drawable from [`exports/icons/android/drawable/`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/android/README.md): `watering-can` is `ic_mdi_watering_can`.

## Rules

- **One concept, one glyph.** Watering is the watering can everywhere, never a drop or a shower.
- **One key, one glyph.** A key that appears in several groups, such as `harvest` as a phase, a task and a module, carries the same glyph in each.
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
| `pruning` | :material-content-cut:{ .lg } `content-cut` | ✂️ | – | Scissors. Stands for pruning and topping, not for the harvest. |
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

## Care types

Reminders of the care schedule (`ReminderType`).

| Key | Glyph | Emoji | Meaning |
|---|---|:-:|---|
| `watering` | :material-watering-can:{ .lg } `watering-can` | 💧 | Watering can. Watering. |
| `fertilizing` | :material-bottle-tonic:{ .lg } `bottle-tonic` | 🧪 | Bottle. Fertilizing. |
| `repotting` | :material-flower-pollen:{ .lg } `flower-pollen` | 🪴 | Blossom with pollen. Repotting. |
| `pest_check` | :material-bug:{ .lg } `bug` | 🐛 | Beetle. Pest check. |
| `location_check` | :material-map-marker:{ .lg } `map-marker` | – | Map pin. Location check. |
| `humidity_check` | :material-water-percent:{ .lg } `water-percent` | – | Drop with a percent sign. Humidity check. |
| `deadheading` | :material-flower-outline:{ .lg } `flower-outline` | 🌺 | Blossom as an outline. Deadheading. |
| `tuber_dig` | :material-shovel:{ .lg } `shovel` | – | Shovel. Digging up tubers. |
| `storage_check` | :material-package-variant-closed:{ .lg } `package-variant-closed` | – | Closed package. Storage check. |
| `spring_uncover` | :material-weather-sunny:{ .lg } `weather-sunny` | ☀️ | Sun. Removing the winter cover in spring. |
| `winter_protection` | :material-snowflake:{ .lg } `snowflake` | ❄️ | Snowflake. Putting on winter protection. |
| `dormancy_health_check` | :material-sleep:{ .lg } `sleep` | – | Sleep sign. Health check during dormancy. |
| `quarter_climate_check` | :material-home-thermometer:{ .lg } `home-thermometer` | – | House with a thermometer. Climate check in the winter quarters. |

## Task categories

Categories of tasks (`TaskCategory`). Several categories share an emoji; the glyph is unique per category.

| Key | Glyph | Emoji | Meaning |
|---|---|:-:|---|
| `training` | :material-arrow-expand-horizontal:{ .lg } `arrow-expand-horizontal` | ✂️ | Arrows pointing outwards. Shaping and tying down shoots. |
| `pruning` | :material-content-cut:{ .lg } `content-cut` | ✂️ | Scissors. Pruning. |
| `ausgeizen` | :material-scissors-cutting:{ .lg } `scissors-cutting` | ✂️ | Scissors mid-cut. Removing side shoots. |
| `transplant` | :material-flower-pollen:{ .lg } `flower-pollen` | 🪴 | Blossom with pollen. Transplanting. |
| `feeding` | :material-bottle-tonic:{ .lg } `bottle-tonic` | 🧪 | Bottle. Feeding. |
| `ipm` | :material-shield-bug:{ .lg } `shield-bug` | 🐛 | Shield with a beetle. Integrated pest management. |
| `harvest` | :material-basket:{ .lg } `basket` | 🧺 | Basket. Harvesting. |
| `observation` | :material-eye-outline:{ .lg } `eye-outline` | 👁️ | Eye. Observing. |
| `maintenance` | :material-wrench:{ .lg } `wrench` | 🔧 | Wrench. Maintenance. |
| `care_reminder` | :material-bell:{ .lg } `bell` | 🪴 | Bell. Care reminder. |
| `seasonal` | :material-sun-snowflake-variant:{ .lg } `sun-snowflake-variant` | 🍂 | Sun and snowflake. Seasonal work. |
| `phenological` | :material-flower-tulip:{ .lg } `flower-tulip` | 🌺 | Tulip. Work triggered by a phenological indicator. |
| `watering` | :material-watering-can:{ .lg } `watering-can` | 💧 | Watering can. Watering. |
| `pest_control` | :material-spray:{ .lg } `spray` | 🐛 | Spray bottle. Pest control. |
| `monitoring` | :material-magnify:{ .lg } `magnify` | 🔍 | Magnifier. Checking and measuring. |
| `cleaning` | :material-broom:{ .lg } `broom` | 🧹 | Broom. Cleaning. |
| `mulching` | :material-grass:{ .lg } `grass` | 🍂 | Tuft of grass. Mulching. |
| `weeding` | :material-sickle:{ .lg } `sickle` | 🌿 | Sickle. Weeding. |
| `soil_loosening` | :material-pitchfork:{ .lg } `pitchfork` | 🪱 | Pitchfork. Loosening the soil. |
| `sowing` | :material-seed:{ .lg } `seed` | 🌱 | Seed. Sowing. |
| `pricking_out` | :material-sprout:{ .lg } `sprout` | 🌱 | Sprout. Pricking out. |
| `soil_amendment` | :material-shovel:{ .lg } `shovel` | 🪱 | Shovel. Amending the soil. |
| `liming` | :material-shaker-outline:{ .lg } `shaker-outline` | 🪱 | Shaker. Liming. |
| `ph_adjustment` | :material-ph:{ .lg } `ph` | 🧪 | The letters pH. Adjusting the pH. |
| `ec_check` | :material-flash:{ .lg } `flash` | 🧪 | Flash. Checking the conductivity. |
| `flush` | :material-water:{ .lg } `water` | 💧 | Water drop. Flushing. |
| `thinning` | :material-seed-off-outline:{ .lg } `seed-off-outline` | ✂️ | Crossed-out seed. Thinning. |
| `hilling` | :material-image-filter-hdr:{ .lg } `image-filter-hdr` | 🪱 | Hills. Hilling. |
| `tillage` | :material-tractor:{ .lg } `tractor` | 🪱 | Tractor. Tillage. |
| `covering` | :material-layers-plus:{ .lg } `layers-plus` | ❄️ | Layers with a plus. Covering. |
| `uncovering` | :material-layers-minus:{ .lg } `layers-minus` | ☀️ | Layers with a minus. Uncovering. |
| `ventilating` | :material-fan:{ .lg } `fan` | 🌬️ | Fan. Ventilating. |
| `clearing` | :material-rake:{ .lg } `rake` | 🧹 | Rake. Clearing the bed. |
| `soil_analysis` | :material-test-tube:{ .lg } `test-tube` | 🔍 | Test tube. Soil analysis. |
| `rainfall` | :material-weather-rainy:{ .lg } `weather-rainy` | 🌧️ | Rain cloud. Rainfall. |
| `pollinating` | :material-bee-flower:{ .lg } `bee-flower` | 🐝 | Bee at a blossom. Pollinating. |

## Calendar categories

Categories of calendar events (`CalendarEventCategory`), with the color of the event.

| Key | Glyph | Emoji | Color | Meaning |
|---|---|:-:|---|---|
| `training` | :material-arrow-expand-horizontal:{ .lg } `arrow-expand-horizontal` | ✂️ | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4CAF50;vertical-align:middle"></span> `#4CAF50`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#81C784;vertical-align:middle"></span> `#81C784` | Arrows pointing outwards. Training. |
| `pruning` | :material-content-cut:{ .lg } `content-cut` | ✂️ | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#8BC34A;vertical-align:middle"></span> `#8BC34A`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#AED581;vertical-align:middle"></span> `#AED581` | Scissors. Pruning. |
| `transplanting` | :material-flower-pollen:{ .lg } `flower-pollen` | 🪴 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#795548;vertical-align:middle"></span> `#795548`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#A1887F;vertical-align:middle"></span> `#A1887F` | Blossom with pollen. Transplanting. |
| `feeding` | :material-bottle-tonic:{ .lg } `bottle-tonic` | 🧪 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#2196F3;vertical-align:middle"></span> `#2196F3`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#64B5F6;vertical-align:middle"></span> `#64B5F6` | Bottle. Feeding. |
| `ipm` | :material-shield-bug:{ .lg } `shield-bug` | 🐛 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF9800;vertical-align:middle"></span> `#FF9800`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFB74D;vertical-align:middle"></span> `#FFB74D` | Shield with a beetle. Pest management. |
| `harvest` | :material-basket:{ .lg } `basket` | 🧺 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#F44336;vertical-align:middle"></span> `#F44336`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#E57373;vertical-align:middle"></span> `#E57373` | Basket. Harvest. |
| `maintenance` | :material-wrench:{ .lg } `wrench` | 🔧 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9E9E9E;vertical-align:middle"></span> `#9E9E9E`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#BDBDBD;vertical-align:middle"></span> `#BDBDBD` | Wrench. Maintenance. |
| `phase_transition` | :material-timeline-clock-outline:{ .lg } `timeline-clock-outline` | 📅 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9C27B0;vertical-align:middle"></span> `#9C27B0`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#BA68C8;vertical-align:middle"></span> `#BA68C8` | Timeline with a clock. Phase transition. |
| `tank_maintenance` | :material-barrel:{ .lg } `barrel` | 🔧 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#00BCD4;vertical-align:middle"></span> `#00BCD4`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4DD0E1;vertical-align:middle"></span> `#4DD0E1` | Barrel. Tank maintenance. |
| `watering_forecast` | :material-watering-can:{ .lg } `watering-can` | 💧 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#42A5F5;vertical-align:middle"></span> `#42A5F5`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90CAF9;vertical-align:middle"></span> `#90CAF9` | Watering can. Forecast watering date. |
| `custom` | :material-calendar-star:{ .lg } `calendar-star` | 📌 | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#607D8B;vertical-align:middle"></span> `#607D8B`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90A4AE;vertical-align:middle"></span> `#90A4AE` | Calendar with a star. Custom event. |

## Sensor metrics

Measured quantities, with the line color in the chart.

| Key | Glyph | Color | Meaning |
|---|---|---|---|
| `ph` | :material-ph:{ .lg } `ph` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4CAF50;vertical-align:middle"></span> `#4CAF50`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#81C784;vertical-align:middle"></span> `#81C784` | The letters pH. pH value. |
| `ec_ms` | :material-flash:{ .lg } `flash` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF9800;vertical-align:middle"></span> `#FF9800`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFB74D;vertical-align:middle"></span> `#FFB74D` | Flash. Electrical conductivity. |
| `water_temp_celsius` | :material-thermometer-water:{ .lg } `thermometer-water` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#2196F3;vertical-align:middle"></span> `#2196F3`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#64B5F6;vertical-align:middle"></span> `#64B5F6` | Thermometer in water. Water temperature. |
| `temperature_celsius` | :material-thermometer:{ .lg } `thermometer` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#F44336;vertical-align:middle"></span> `#F44336`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#E57373;vertical-align:middle"></span> `#E57373` | Thermometer. Air temperature. |
| `humidity_percent` | :material-water-percent:{ .lg } `water-percent` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#9C27B0;vertical-align:middle"></span> `#9C27B0`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#BA68C8;vertical-align:middle"></span> `#BA68C8` | Drop with a percent sign. Air humidity. |
| `fill_level_percent` | :material-waves-arrow-up:{ .lg } `waves-arrow-up` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#00BCD4;vertical-align:middle"></span> `#00BCD4`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4DD0E1;vertical-align:middle"></span> `#4DD0E1` | Waves with an arrow. Fill level. |
| `co2_ppm` | :material-molecule-co2:{ .lg } `molecule-co2` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#795548;vertical-align:middle"></span> `#795548`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#A1887F;vertical-align:middle"></span> `#A1887F` | CO₂ molecule. CO₂ level. |
| `vpd_kpa` | :material-gauge:{ .lg } `gauge` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#607D8B;vertical-align:middle"></span> `#607D8B`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90A4AE;vertical-align:middle"></span> `#90A4AE` | Gauge. Vapour pressure deficit. |
| `ppfd` | :material-white-balance-sunny:{ .lg } `white-balance-sunny` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFC107;vertical-align:middle"></span> `#FFC107`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FFD54F;vertical-align:middle"></span> `#FFD54F` | Sun. Light intensity. |
| `tds_ppm` | :material-water-opacity:{ .lg } `water-opacity` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF5722;vertical-align:middle"></span> `#FF5722`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#FF8A65;vertical-align:middle"></span> `#FF8A65` | Half-filled drop. Dissolved solids. |
| `dissolved_oxygen_mgl` | :material-chart-bubble:{ .lg } `chart-bubble` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#03A9F4;vertical-align:middle"></span> `#03A9F4`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#4FC3F7;vertical-align:middle"></span> `#4FC3F7` | Bubbles. Dissolved oxygen. |
| `orp_mv` | :material-sine-wave:{ .lg } `sine-wave` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#8BC34A;vertical-align:middle"></span> `#8BC34A`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#AED581;vertical-align:middle"></span> `#AED581` | Sine wave. Redox potential. |
| `other` | :material-chart-line:{ .lg } `chart-line` | <span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#1976D2;vertical-align:middle"></span> `#1976D2`<br><span style="display:inline-block;width:1em;height:1em;border-radius:50%;background:#90CAF9;vertical-align:middle"></span> `#90CAF9` | Line chart. Any other metric. |

## Site types

Kinds of sites (`SiteType`).

| Key | Glyph | Meaning |
|---|---|---|
| `outdoor` | :material-nature:{ .lg } `nature` | Tree. Outdoors. |
| `greenhouse` | :material-greenhouse:{ .lg } `greenhouse` | Greenhouse. |
| `indoor` | :material-home:{ .lg } `home` | House. Indoors. |
| `windowsill` | :material-window-closed-variant:{ .lg } `window-closed-variant` | Window. Windowsill. |
| `balcony` | :material-balcony:{ .lg } `balcony` | Balcony. |
| `grow_tent` | :material-tent:{ .lg } `tent` | Tent. Grow tent. |

## Urgency and severity

Levels for task priority and pest pressure. They never appear without a label; the color comes from the application's theme (info, warning, error).

| Key | Glyph | Meaning |
|---|---|---|
| `none` | :material-check-circle-outline:{ .lg } `check-circle-outline` | Check mark in a circle. Nothing found. |
| `low` | :material-information-outline:{ .lg } `information-outline` | Letter i in a circle. Low. |
| `medium` | :material-alert-outline:{ .lg } `alert-outline` | Warning triangle as an outline. Medium. |
| `high` | :material-alert:{ .lg } `alert` | Filled warning triangle. High. |
| `critical` | :material-alert-octagon:{ .lg } `alert-octagon` | Octagon with an exclamation mark. Critical. |

## Modules

Areas of the application (`ModuleKey`) for navigation and page headers. The illustration is the module's hero image.

| Key | Glyph | Illustration | Meaning |
|---|---|:-:|---|
| `dashboard` | :material-view-dashboard:{ .lg } `view-dashboard` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-dashboard.svg" width="72" alt="dashboard"> | Tiles. Dashboard. |
| `plants` | :material-flower:{ .lg } `flower` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-plants.svg" width="72" alt="plants"> | Blossom. Plants. |
| `locations` | :material-map-marker:{ .lg } `map-marker` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-locations.svg" width="72" alt="locations"> | Map pin. Locations. |
| `garden_planner` | :material-floor-plan:{ .lg } `floor-plan` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-garden-planner.svg" width="72" alt="garden_planner"> | Floor plan. Garden planner. |
| `calendar` | :material-calendar-month:{ .lg } `calendar-month` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-calendar.svg" width="72" alt="calendar"> | Calendar sheet. Calendar. |
| `tasks` | :material-clipboard-check-outline:{ .lg } `clipboard-check-outline` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tasks.svg" width="72" alt="tasks"> | Clipboard with a check mark. Tasks. |
| `watering` | :material-watering-can:{ .lg } `watering-can` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-watering.svg" width="72" alt="watering"> | Watering can. Watering. |
| `nutrition` | :material-bottle-tonic:{ .lg } `bottle-tonic` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-fertilizer.svg" width="72" alt="nutrition"> | Bottle. Fertilizing and nutrients. |
| `tanks` | :material-barrel:{ .lg } `barrel` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-tanks.svg" width="72" alt="tanks"> | Barrel. Tanks. |
| `aquaponics` | :material-fish:{ .lg } `fish` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-aquaponik.svg" width="72" alt="aquaponics"> | Fish. Aquaponics. |
| `substrates` | :material-layers:{ .lg } `layers` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-substrates.svg" width="72" alt="substrates"> | Layers. Substrates. |
| `phases` | :material-timeline-clock-outline:{ .lg } `timeline-clock-outline` | – | Timeline with a clock. Growth phases. |
| `runs` | :material-playlist-check:{ .lg } `playlist-check` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-planting-runs.svg" width="72" alt="runs"> | List with a check mark. Planting runs. |
| `propagation` | :material-source-branch:{ .lg } `source-branch` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-propagation.svg" width="72" alt="propagation"> | Branch. Propagation. |
| `ipm` | :material-shield-bug:{ .lg } `shield-bug` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ipm.svg" width="72" alt="ipm"> | Shield with a beetle. Pest management. |
| `harvest` | :material-basket:{ .lg } `basket` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-harvest.svg" width="72" alt="harvest"> | Basket. Harvest. |
| `post_harvest` | :material-archive-outline:{ .lg } `archive-outline` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-post-harvest.svg" width="72" alt="post_harvest"> | Storage box. Post-harvest. |
| `overwintering` | :material-snowflake:{ .lg } `snowflake` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ueberwinterung.svg" width="72" alt="overwintering"> | Snowflake. Overwintering. |
| `diary` | :material-notebook-edit-outline:{ .lg } `notebook-edit-outline` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-diary.svg" width="72" alt="diary"> | Notebook with a pen. Diary. |
| `inventory` | :material-package-variant-closed:{ .lg } `package-variant-closed` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-inventree.svg" width="72" alt="inventory"> | Closed package. Inventory. |
| `master_data` | :material-database:{ .lg } `database` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-masterdata.svg" width="72" alt="master_data"> | Database cylinder. Master data. |
| `companion` | :material-handshake:{ .lg } `handshake` | – | Handshake. Companion planting. |
| `calculators` | :material-calculator:{ .lg } `calculator` | – | Calculator. Calculations. |
| `automation` | :material-tune-variant:{ .lg } `tune-variant` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-environment.svg" width="72" alt="automation"> | Sliders. Environment control. |
| `ai` | :material-creation:{ .lg } `creation` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ki-recognition.svg" width="72" alt="ai"> | Sparkles. AI image recognition. |
| `ai_assistant` | :material-robot-happy-outline:{ .lg } `robot-happy-outline` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-ki-assistent.svg" width="72" alt="ai_assistant"> | Friendly robot. AI assistant. |
| `glossary` | :material-book-open-variant:{ .lg } `book-open-variant` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/features/feature-kami-glossar.svg" width="72" alt="glossary"> | Open book. Glossary. |
| `onboarding` | :material-rocket-launch:{ .lg } `rocket-launch` | <img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/illustrations/onboarding/illustration-kami-willkommen.svg" width="72" alt="onboarding"> | Launching rocket. Onboarding. |
| `settings` | :material-cog:{ .lg } `cog` | – | Cog. Settings. |

## Add an entry

1. Take the key from the backend, in `snake_case`.
2. Choose a glyph that no other concept of the same group carries, and enter it under `mdi`.
3. Add emoji, illustration and color where they exist. Phases need all three.
4. Add the row on this page in both languages.
5. Run `task kami:android-glyphs` to regenerate the Android drawables.
6. Run `task test`. The test checks that the glyph exists, the illustration is present, this page names the key and the Android drawable is up to date.
