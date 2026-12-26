---
title: Banners and social previews
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Banners and social previews

How to re-render the README banners, the square tiles, the ecosystem table, and the social previews of the Kamerplanter repositories.

## Render banners and tiles

```bash
uv run python scripts/kami/banner.py
```

One run writes, per repository, the banner `exports/banner/<repository>-banner.svg` (1600×560) and the tile `<repository>-tile.svg` (560×560), plus the ecosystem table `exports/banner/ecosystem.md`.

To render a single repository:

```bash
uv run python scripts/kami/banner.py --only kamerplanter-ha
```

With `--only`, `ecosystem.md` is not rewritten.

## Render social previews

```bash
uv run python scripts/kami/banner.py --social
```

This additionally writes `exports/social/<repository>-social.png` (1280×640). GitHub offers no API for the social preview, so upload each file by hand under *Settings → Social preview* of its repository.

The PNG bytes can differ between cairo versions. Render the previews only when a scene, name, or description changed, and commit only the files you meant to change.

## Change a description or add a repository

1. Edit the repository entry in `scripts/kami/banner.py` (scene, card colours, name, description).
2. Run `banner.py` without `--only` so `ecosystem.md` is rebuilt.
3. Copy the block between the `kamerplanter-ecosystem` markers into the README of every Kamerplanter repository. Tiles are loaded from this repository's `develop` branch, so a re-rendered tile needs no copy; a changed text or a new row does.

## Reduced motion

The banners carry a gentle CSS animation inside the SVG. It is switched off for readers who set `prefers-reduced-motion`. Keep that rule when you add animation.

## Sources

- [`scripts/kami/README.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/scripts/kami/README.md), section on `banner.py`
