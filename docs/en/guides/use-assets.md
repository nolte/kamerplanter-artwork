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
| `exports/illustrations/` | features, growth phases, states, onboarding, HTTP errors, development process |
| `exports/banner/` | README banners and square tiles per repository |
| `exports/social/` | social previews (1280×640 PNG) per repository |

## Copy, do not edit

1. Copy the file to its target path in your repository. For the icons, [`exports/icons/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/exports/icons/README.md) names the exact target paths in `kamerplanter`.
2. Keep the file byte-identical. Do not recolour, crop, or optimise it locally.
3. If something is wrong with an asset, open an issue or pull request in this repository. The correction is made here and distributed from here.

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
