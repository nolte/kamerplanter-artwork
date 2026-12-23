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
