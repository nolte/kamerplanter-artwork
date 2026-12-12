import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/kami"))
import banner  # noqa: E402

SVG = "{http://www.w3.org/2000/svg}"


def test_shipped_banner_matches_the_script():
    assert banner.OUT.read_text(encoding="utf-8") == banner.render()


def test_banner_is_wide_svg_without_lettering():
    root = ET.fromstring(banner.render().split("\n", 2)[2])
    assert root.get("viewBox") == "0 0 1600 560"
    for tag in ("text", "image"):
        assert not list(root.iter(f"{SVG}{tag}")), tag


def test_readme_shows_the_banner():
    assert "exports/banner/kamerplanter-artwork-banner.svg" in (ROOT / "README.md").read_text(encoding="utf-8")
