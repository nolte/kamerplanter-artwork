import io
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import cairosvg
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/kami"))
import phases  # noqa: E402

SVG = "{http://www.w3.org/2000/svg}"


def test_every_shipped_phase_has_a_scene():
    shipped = {p.stem.removeprefix("timeline-kami-phase-") for p in (ROOT / "exports/illustrations/phases").glob("*.svg")}
    assert set(phases.SCENES) == shipped


def test_scenes_are_square_svg_without_lettering_or_gradients():
    for name in phases.SCENES:
        root = ET.fromstring(phases.render(name).split("\n", 2)[2])
        assert root.get("viewBox") == "0 0 1024 1024"
        for tag in ("text", "linearGradient", "radialGradient", "image"):
            assert not list(root.iter(f"{SVG}{tag}")), (name, tag)


def test_phase_plant_replaces_the_base_leaves():
    for name in ("germination", "mature", "dormancy"):
        svg = phases.render(name)
        assert "<!-- FOLIAGE -->" in svg and 'href="#leaf"' not in svg


def test_scenes_keep_padding_on_every_side():
    for name in phases.SCENES:
        alpha = np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=phases.render(name).encode()))))[..., 3]
        ys, xs = np.nonzero(alpha)
        h, w = alpha.shape
        margins = (xs.min() / w, (w - 1 - xs.max()) / w, ys.min() / h, (h - 1 - ys.max()) / h)
        assert min(margins) >= 0.05, (name, margins)
