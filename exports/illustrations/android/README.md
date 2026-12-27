# Android illustrations

WebP export of the Kami illustrations that
[`kamerplanter-android`](https://github.com/nolte/kamerplanter-android) has a place for.
Android has no native SVG support, so the SVGs in the sibling folders cannot be used there
as they are. The folder is laid out like an Android `res` directory and is built with
`task kami:android-illustrations`; do not convert or edit the files by hand.

## Format

| Property | Value |
|---|---|
| Format | WebP, lossy at quality 90, with alpha |
| Size | 240 dp wide; the height follows the source: 240 dp for the `state` motifs, 180 dp for the `error` and `feature` motifs (4:3) |
| Densities, by width | `mdpi` 240 px, `hdpi` 360 px, `xhdpi` 480 px, `xxhdpi` 720 px, `xxxhdpi` 960 px |
| Resource name | file name of the SVG with `-` replaced by `_` |

A vector drawable was ruled out: every gradient in the SVGs uses bounding-box units, and
the radial gradients on non-square shapes are elliptical, which the format cannot express
without loss. Decoding the SVG in the app was ruled out because it loads asynchronously,
which does not suit loading and empty states.

## Motifs

| App state | Resource | Source |
|---|---|---|
| nothing to show | `state_kami_empty` | `states/state-kami-empty.svg` |
| loading | `state_kami_loading` | `states/state-kami-loading.svg` |
| instance not reachable | `state_kami_offline`, `error_503` | `states/state-kami-offline.svg`, `errors/error-503.svg` |
| access rejected | `error_401`, `error_403` | `errors/error-401.svg`, `errors/error-403.svg` |
| not connected yet | `state_kami_login`, `state_kami_invitation` | `states/state-kami-login.svg`, `states/state-kami-invitation.svg` |
| care / today | `feature_kami_care`, `feature_kami_tasks` | `features/feature-kami-care.svg`, `features/feature-kami-tasks.svg` |
| plants | `feature_kami_plants` | `features/feature-kami-plants.svg` |
| diary | `feature_kami_diary` | `features/feature-kami-diary.svg` |
| pest identification | `feature_kami_ipm`, `feature_kami_ki_recognition` | `features/feature-kami-ipm.svg`, `features/feature-kami-ki-recognition.svg` |

## Use in the app

1. Copy the `drawable-<density>` folders into `app/src/main/res/`.
2. Show a motif with `painterResource(R.drawable.state_kami_empty)`.

The motifs are transparent and have a dark-green outline, so one file serves the light and
the dark theme. On a dark surface the thin arms and the ground shadow have low contrast. Shown wider than 240 dp, they
are scaled up from the file of the device's density and lose sharpness.
