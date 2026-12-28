# Android icons

Two things for [`kamerplanter-android`](https://github.com/nolte/kamerplanter-android): the
launcher icon and the glyphs of the icon registry. The folder is laid out like an Android
`res` directory.

## Launcher icon

Adaptive launcher icon, derived from the brand mark
[`brand/icon@2x.png`](../../../brand/icon@2x.png) with `task kami:android-icon`.

| Path | Content |
|---|---|
| `mipmap-anydpi-v26/ic_launcher.xml`, `ic_launcher_round.xml` | `adaptive-icon` with background, foreground and monochrome layer |
| `mipmap-<density>/ic_launcher_foreground.png` | Kami on a transparent 108 dp canvas (108 to 432 px) |
| `mipmap-<density>/ic_launcher_monochrome.png` | white stencil of Kami for themed icons (Android 13+) |
| `values/ic_launcher_background.xml` | background colour `#f5f5f5`, the same as the PWA icons |

Kami fits a circle of 62 dp, inside the 66 dp every launcher mask keeps visible, and is
centred on the smallest circle around the figure. The PWA icon
`icon-kami-512-maskable.png` is not suitable as a foreground: its leaf tips reach beyond
that zone. In the monochrome layer the colour fills are solid and the dark outline is cut
out; the arms, which are outline only, drop out.

### Use in the app

1. Copy the folders into `app/src/main/res/`.
2. Set `android:icon="@mipmap/ic_launcher"` and `android:roundIcon="@mipmap/ic_launcher_round"`
   on `<application>` in `AndroidManifest.xml`.

There are no legacy PNG icons: the app has `minSdk` 26, where adaptive icons are always
available. For the Play Store listing use [`../icon-kami-512.png`](../icon-kami-512.png).

## Registry glyphs

`drawable/ic_mdi_<name>.xml` holds one vector drawable for every glyph that
[`style/icon-registry.yaml`](../../../style/icon-registry.yaml) references, in every group.
`task kami:android-glyphs` generates them from the registry; nothing is drawn by hand.

Each file is a `<vector>` of 24 dp with a single path. The path is black, so the app sets
the colour with a tint.

### Mapping rule

Take the `mdi` value of the registry entry, replace every hyphen with an underscore and
prefix `ic_mdi_`: `watering-can` becomes `R.drawable.ic_mdi_watering_can`. The registry keys
are the backend's identifiers, so the app looks up the key, reads `mdi` and applies the rule.

The care types, whose keys are the `reminder_type` values:

| Key | `mdi` | Drawable |
|---|---|---|
| `watering` | `watering-can` | `ic_mdi_watering_can` |
| `fertilizing` | `bottle-tonic` | `ic_mdi_bottle_tonic` |
| `repotting` | `flower-pollen` | `ic_mdi_flower_pollen` |
| `pest_check` | `bug` | `ic_mdi_bug` |
| `location_check` | `map-marker` | `ic_mdi_map_marker` |
| `humidity_check` | `water-percent` | `ic_mdi_water_percent` |
| `deadheading` | `flower-outline` | `ic_mdi_flower_outline` |
| `tuber_dig` | `shovel` | `ic_mdi_shovel` |
| `storage_check` | `package-variant-closed` | `ic_mdi_package_variant_closed` |
| `spring_uncover` | `weather-sunny` | `ic_mdi_weather_sunny` |
| `winter_protection` | `snowflake` | `ic_mdi_snowflake` |
| `dormancy_health_check` | `sleep` | `ic_mdi_sleep` |
| `quarter_climate_check` | `home-thermometer` | `ic_mdi_home_thermometer` |

[The icon set page](../../../docs/en/references/icon-set.md) lists the other groups.

### Use in the app

1. Copy `drawable/` into `app/src/main/res/`.
2. Draw a glyph with `Icon(painterResource(R.drawable.ic_mdi_watering_can), contentDescription = …)`.
   `Icon` tints it with the current content colour.

After a registry change, run `task kami:android-glyphs` here and copy the folder again. The
task also removes the files of glyphs the registry no longer references.

### Licence

The glyphs come from the [Material Design Icons](https://pictogrammers.com/library/mdi/) of
Pictogrammers, in the version bundled with the pinned `mkdocs-material`. Their licence
states: "Some of the icons are redistributed under the Apache 2.0 license. All other icons
are either redistributed under their respective licenses or are distributed under the
Apache 2.0 license." Every file names its glyph and the
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) in a comment, so the notice
travels with the file.
