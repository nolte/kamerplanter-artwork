# Icons in use

Icons that the consuming repositories ship today, taken from
[`kamerplanter`](https://github.com/nolte/kamerplanter) at commit `548cb76d5`. They are the
baseline that new Kami icons replace. The PNG icons are unchanged copies; `logo-kami.svg` is
cleaned with `scripts/kami/vectorize.py` (palette colours, `viewBox`, 188 KB → 147 KB).

| File | Size | Used in `kamerplanter` as |
|---|---|---|
| `icon-kami-192.png` | 192×192, RGB | `src/frontend/public/icons/icon-192.png` (PWA manifest, `apple-touch-icon`) |
| `icon-kami-512.png` | 512×512, RGB | `src/frontend/public/icons/icon-512.png` (PWA manifest) |
| `icon-kami-512-maskable.png` | 512×512, RGB | `src/frontend/public/icons/icon-maskable-512.png` (PWA manifest, `purpose: maskable`) |
| `logo-kami.svg` | 514×614, palette-cleaned | `docs/assets/images/logo.svg` (MkDocs logo) |

These files are not copied here, because they are byte-identical to the brand mark:

| `kamerplanter` path | Same file as |
|---|---|
| `brand/icon.png`, `brand/logo.png`, `docs/assets/images/favicon.png`, `docs/img/ha_integration/icon.png` | [`brand/icon.png`](../../brand/icon.png) (256×256) |
| `brand/icon@2x.png`, `brand/logo@2x.png`, `docs/img/ha_integration/icon@2x.png` | [`brand/icon@2x.png`](../../brand/icon@2x.png) (512×512) |
