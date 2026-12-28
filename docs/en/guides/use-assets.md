---
title: Use the exported assets
audience: [user]
content_mode: how-to
track: user-docs
last_updated: 2026-12-26
---

# Use the exported assets

How to take a finished asset into an application repository.

## Pick the file

Everything meant for consumption lives under [`exports/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/exports). The [asset catalog](../references/asset-catalog.md) lists every folder with previews.

| Folder | Content |
|---|---|
| `exports/icons/` | PWA icons and the docs logo |
| `exports/icons/android/` | launcher icon and the glyphs of the icon set as vector drawables for the Android app |
| `exports/illustrations/` | features, growth phases, states, onboarding, HTTP errors, development process |
| `exports/illustrations/android/` | the motifs the Android app uses, as WebP per density |
| `exports/banner/` | README banners and square tiles per repository |
| `exports/social/` | social previews (1280×640 PNG) per repository |

## Copy, do not edit

1. Copy the file to its target path in your repository. For the icons, [`exports/icons/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/README.md) names the exact target paths in `kamerplanter`.
2. Keep the file byte-identical. Do not recolour, crop, or optimise it locally.
3. If something is wrong with an asset, open an issue or pull request in this repository. The correction is made here and distributed from here.

## Android

Android cannot render the SVG illustrations. Copy the `drawable-<density>` folders from `exports/illustrations/android/` into `app/src/main/res/` and reference a motif as `R.drawable.state_kami_empty`. [`exports/illustrations/android/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/illustrations/android/README.md) lists the motifs. The launcher icon is under `exports/icons/android/`.

The app also cannot use the Material Design Icons names of the [icon set](../references/icon-set.md). Copy `exports/icons/android/drawable/` into `app/src/main/res/`: the glyph `watering-can` is `R.drawable.ic_mdi_watering_can`. [`exports/icons/android/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/android/README.md) states the rule and the license.

## Link instead of copying

README banners and ecosystem tiles can be loaded directly from the `develop` branch, so a re-rendered file reaches every README without a change in the other repository:

```markdown
![Kamerplanter](https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/exports/banner/kamerplanter-banner.svg)
```

The ready-made ecosystem table for a README is [`exports/banner/ecosystem.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/banner/ecosystem.md); copy the block between the `kamerplanter-ecosystem` markers.

## Light and dark themes

The illustrations are transparent and use a dark-green outline that reads on light and dark backgrounds, so there is one file per motif. Banners sit on their own rounded background card for the same reason.

## License

The assets are published under the [MIT license](https://github.com/nolte/kamerplanter-artwork/blob/develop/LICENSE). The Quicksand typeface under `brand/fonts/` is under the SIL Open Font License.
