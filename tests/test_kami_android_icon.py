"""The Android adaptive icon derived from the brand mark."""
import importlib.util
import re
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SHIPPED = ROOT / "exports" / "icons" / "android"

spec = importlib.util.spec_from_file_location("android_icon", ROOT / "scripts/kami/android_icon.py")
android_icon = importlib.util.module_from_spec(spec)
spec.loader.exec_module(android_icon)

LAYERS = ("ic_launcher_foreground", "ic_launcher_monochrome")


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    out = tmp_path_factory.mktemp("android")
    android_icon.build(out)
    return out


def pixels(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGBA")).astype(int)


def test_enclosing_circle_of_a_square():
    square = np.array([[0, 0], [10, 0], [10, 10], [0, 10]], dtype=float)
    centre, radius = android_icon.enclosing_circle(square)
    assert centre == pytest.approx([5, 5], abs=0.05)
    assert radius == pytest.approx(50**0.5, abs=0.05)


@pytest.mark.parametrize("density,factor", android_icon.DENSITIES.items())
@pytest.mark.parametrize("name", LAYERS)
def test_layer_fills_the_safe_zone_without_leaving_it(built, density, factor, name):
    image = pixels(built / f"mipmap-{density}" / f"{name}.png")
    size = round(108 * factor)
    assert image.shape == (size, size, 4)
    ys, xs = np.nonzero(image[..., 3] > 8)
    # Outermost corner of every visible pixel, not its centre.
    reach = np.hypot(abs(xs + 0.5 - size / 2) + 0.5, abs(ys + 0.5 - size / 2) + 0.5).max()
    safe = android_icon.SAFE_DP / 2 * factor
    assert reach <= safe
    if name == "ic_launcher_foreground":
        assert reach >= 0.88 * safe


def test_monochrome_is_a_white_stencil_of_the_figure(built):
    mono = pixels(built / "mipmap-xxxhdpi" / "ic_launcher_monochrome.png")
    figure = pixels(built / "mipmap-xxxhdpi" / "ic_launcher_foreground.png")
    assert (mono[..., :3][mono[..., 3] > 0] == 255).all()
    assert (mono[..., 3] <= figure[..., 3] + 8).all()
    solid, cut = (mono[..., 3] > 128).sum(), ((figure[..., 3] > 128) & (mono[..., 3] < 64)).sum()
    assert solid > 2 * cut > 0  # mostly fill; outline, eyes and arms are cut out


def test_adaptive_icon_references_resolve(built):
    xml = (built / "mipmap-anydpi-v26" / "ic_launcher.xml").read_text()
    assert xml == (built / "mipmap-anydpi-v26" / "ic_launcher_round.xml").read_text()
    assert set(re.findall(r"@mipmap/(\w+)", xml)) == set(LAYERS)
    colors = (built / "values" / "ic_launcher_background.xml").read_text()
    background = re.search(r"@color/(\w+)", xml).group(1)
    assert f'name="{background}"' in colors
    assert android_icon.BACKGROUND in colors


def test_shipped_icon_is_current(built):
    fresh = sorted(p.relative_to(built) for p in built.rglob("*") if p.is_file())
    shipped = (p.relative_to(SHIPPED) for p in SHIPPED.rglob("*") if p.is_file() and p.name != "README.md")
    # drawable/ holds the registry glyphs, see test_android_glyphs.py
    assert fresh == sorted(rel for rel in shipped if rel.parts[0] != "drawable")
    for rel in fresh:
        if rel.suffix == ".png":
            assert np.abs(pixels(built / rel) - pixels(SHIPPED / rel)).max() <= 2, rel
        else:
            assert (built / rel).read_text() == (SHIPPED / rel).read_text(), rel
