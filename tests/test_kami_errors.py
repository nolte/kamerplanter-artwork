import io
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import cairosvg
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/kami"))
import compose  # noqa: E402
import errors  # noqa: E402

SVG = "{http://www.w3.org/2000/svg}"


def test_every_status_code_has_a_scene():
    assert set(errors.SCENES) == {"400", "401", "403", "404", "408", "429", "500", "502", "503"}


def test_scenes_are_valid_svg_without_lettering():
    for code in errors.SCENES:
        root = ET.fromstring(errors.render(code).split("\n", 2)[2])
        assert root.get("viewBox") == "0 0 1024 768"
        assert not list(root.iter(f"{SVG}text"))
        assert not list(root.iter(f"{SVG}linearGradient")) and not list(root.iter(f"{SVG}radialGradient"))


def test_scenes_keep_padding_on_every_side():
    for code in errors.SCENES:
        alpha = np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=errors.render(code).encode()))))[..., 3]
        ys, xs = np.nonzero(alpha)
        h, w = alpha.shape
        margins = (xs.min() / w, (w - 1 - xs.max()) / w, ys.min() / h, (h - 1 - ys.max()) / h)
        assert min(margins) >= 0.05, (code, margins)


def test_placement_maps_pot_bottom_to_baseline():
    place = compose.Placement(300, tilt=-8)
    assert place.to_scene(compose.POT_BOTTOM) == (300, compose.BASELINE)
