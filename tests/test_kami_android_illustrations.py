"""The Kami illustrations exported as WebP for the Android app."""
import importlib.util
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SHIPPED = ROOT / "exports" / "illustrations" / "android"

spec = importlib.util.spec_from_file_location(
    "android_illustrations", ROOT / "scripts/kami/android_illustrations.py"
)
android_illustrations = importlib.util.module_from_spec(spec)
spec.loader.exec_module(android_illustrations)

MOTIFS = android_illustrations.MOTIFS


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    out = tmp_path_factory.mktemp("android")
    android_illustrations.build(out)
    return out


def pixels(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGBA")).astype(int)


def test_resource_names_are_valid_and_unique():
    names = [android_illustrations.resource_name(m) for m in MOTIFS]
    assert len(names) == 14
    assert len(set(names)) == len(names)
    for name in names:
        assert re.fullmatch(r"[a-z][a-z0-9_]*", name), name
    assert {"state_kami_empty", "error_503", "feature_kami_ki_recognition"} <= set(names)


@pytest.mark.parametrize(
    "density,width", {"mdpi": 240, "hdpi": 360, "xhdpi": 480, "xxhdpi": 720, "xxxhdpi": 960}.items()
)
@pytest.mark.parametrize("motif", MOTIFS)
def test_motif_has_the_density_size_and_a_transparent_background(built, motif, density, width):
    _, _, view_w, view_h = map(float, ET.parse(android_illustrations.source_path(motif)).getroot().get("viewBox").split())
    with Image.open(built / f"drawable-{density}" / f"{android_illustrations.resource_name(motif)}.webp") as image:
        assert image.format == "WEBP"
        assert image.mode == "RGBA"
        assert image.size == (width, round(width * view_h / view_w))
        alpha = np.asarray(image)[..., 3]
    assert (alpha[[0, 0, -1, -1], [0, -1, 0, -1]] == 0).all()
    assert (alpha > 128).mean() > 0.1


def test_missing_source_fails_before_writing(tmp_path, monkeypatch):
    monkeypatch.setattr(android_illustrations, "MOTIFS", (MOTIFS[0], "states/no-such-motif"))
    with pytest.raises(FileNotFoundError, match="no-such-motif"):
        android_illustrations.build(tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_shipped_illustrations_are_current(built):
    fresh = sorted(p.relative_to(built) for p in built.rglob("*") if p.is_file())
    assert fresh == sorted(p.relative_to(SHIPPED) for p in SHIPPED.rglob("*") if p.is_file() and p.name != "README.md")
    for rel in fresh:
        new, old = pixels(built / rel), pixels(SHIPPED / rel)
        assert new.shape == old.shape, rel
        assert (np.abs(new - old).mean(axis=(0, 1)) <= 2).all(), rel  # per channel; the encoding is lossy
