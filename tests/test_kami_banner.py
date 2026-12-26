import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/kami"))
import banner  # noqa: E402

SVG = "{http://www.w3.org/2000/svg}"


def test_every_shipped_banner_matches_the_script():
    shipped = {p.name.removesuffix("-banner.svg") for p in banner.OUT_DIR.glob("*-banner.svg")}
    assert shipped == set(banner.BANNERS)
    for name in banner.BANNERS:
        assert (banner.OUT_DIR / f"{name}-banner.svg").read_text(encoding="utf-8") == banner.render(name), name


def test_banners_are_wide_svg_without_lettering():
    for name in banner.BANNERS:
        root = ET.fromstring(banner.render(name).split("\n", 2)[2])
        assert root.get("viewBox") == "0 0 1600 560"
        for tag in ("text", "image"):
            assert not list(root.iter(f"{SVG}{tag}")), (name, tag)


def test_banner_animation_respects_reduced_motion():
    for name in banner.BANNERS:
        svg = banner.render(name)
        assert "@keyframes" in svg and "prefers-reduced-motion:reduce" in svg, name


def test_readme_shows_the_banner():
    assert "exports/banner/kamerplanter-artwork-banner.svg" in (ROOT / "README.md").read_text(encoding="utf-8")


def test_every_shipped_tile_matches_the_script():
    shipped = {p.name.removesuffix("-tile.svg") for p in banner.OUT_DIR.glob("*-tile.svg")}
    assert shipped == set(banner.BANNERS) == set(banner.TILE_SCENES)
    for name in banner.BANNERS:
        svg = banner.render_tile(name)
        assert (banner.OUT_DIR / f"{name}-tile.svg").read_text(encoding="utf-8") == svg, name
        root = ET.fromstring(svg.split("\n", 2)[2])
        assert root.get("viewBox") == "0 0 560 560"
        for tag in ("text", "image"):
            assert not list(root.iter(f"{SVG}{tag}")), (name, tag)


def test_ecosystem_table_lists_every_repository_and_is_embedded():
    table = banner.ecosystem_table()
    assert set(banner.ECOSYSTEM) == set(banner.BANNERS)
    assert (banner.OUT_DIR / "ecosystem.md").read_text(encoding="utf-8") == table
    assert banner.ecosystem_table("exports/banner") in (ROOT / "README.md").read_text(encoding="utf-8")


def test_every_repository_ships_a_social_preview():
    from PIL import Image

    shipped = {p.name.removesuffix("-social.png") for p in banner.SOCIAL_DIR.glob("*-social.png")}
    assert shipped == set(banner.BANNERS)
    for name in banner.BANNERS:
        path = banner.SOCIAL_DIR / f"{name}-social.png"
        assert path.stat().st_size < 1_000_000, name  # GitHub's limit for a social preview
        with Image.open(path) as img:
            assert img.size == (1280, 640), name
    assert banner.render_social("kamerplanter").size == (1280, 640)
