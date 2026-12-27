# Android launcher icon

Adaptive launcher icon for [`kamerplanter-android`](https://github.com/nolte/kamerplanter-android),
derived from the brand mark [`brand/icon@2x.png`](../../../brand/icon@2x.png) with
`task kami:android-icon`. The folder is laid out like an Android `res` directory.

| Path | Content |
|---|---|
| `mipmap-anydpi-v26/ic_launcher.xml`, `ic_launcher_round.xml` | `adaptive-icon` with background, foreground and monochrome layer |
| `mipmap-<density>/ic_launcher_foreground.png` | Kami on a transparent 108 dp canvas (108 to 432 px) |
| `mipmap-<density>/ic_launcher_monochrome.png` | white stencil of Kami for themed icons (Android 13+) |
| `values/ic_launcher_background.xml` | background colour `#f5f5f5`, the same as the PWA icons |

Kami fits a circle of 64 dp, inside the 66 dp every launcher mask keeps visible, and is
centred on the smallest circle around the figure. The PWA icon
`icon-kami-512-maskable.png` is not suitable as a foreground: its leaf tips reach beyond
that zone. In the monochrome layer the colour fills are solid and the dark outline is cut
out; the arms, which are outline only, drop out.

## Use in the app

1. Copy the folders into `app/src/main/res/`.
2. Set `android:icon="@mipmap/ic_launcher"` and `android:roundIcon="@mipmap/ic_launcher_round"`
   on `<application>` in `AndroidManifest.xml`.

There are no legacy PNG icons: the app has `minSdk` 26, where adaptive icons are always
available. For the Play Store listing use [`../icon-kami-512.png`](../icon-kami-512.png).
