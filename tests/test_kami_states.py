import io
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import cairosvg
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/kami"))
import states  # noqa: E402

SVG = "{http://www.w3.org/2000/svg}"


def test_every_shipped_state_and_onboarding_image_has_a_scene():
    shipped = {
        f"{p.parent.name}/{p.stem}"
        for folder in ("states", "onboarding")
        for p in (ROOT / "exports/illustrations" / folder).glob("*.svg")
    }
    assert set(states.SCENES) == shipped


def test_scenes_are_valid_svg_without_lettering_or_gradients():
    for key, (_, (w, h)) in states.SCENES.items():
        root = ET.fromstring(states.render(key).split("\n", 2)[2])
        assert root.get("viewBox") == f"0 0 {w} {h}"
        for tag in ("text", "linearGradient", "radialGradient", "image"):
            assert not list(root.iter(f"{SVG}{tag}")), (key, tag)


def test_scenes_keep_padding_on_every_side():
    for key in states.SCENES:
        alpha = np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=states.render(key).encode()))))[..., 3]
        ys, xs = np.nonzero(alpha)
        h, w = alpha.shape
        margins = (xs.min() / w, (w - 1 - xs.max()) / w, ys.min() / h, (h - 1 - ys.max()) / h)
        assert min(margins) >= 0.05, (key, margins)
