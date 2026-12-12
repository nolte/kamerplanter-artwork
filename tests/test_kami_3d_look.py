"""Every composed series (errors, features, phases, states, devops) renders in the 3D look."""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/kami"))
import devops  # noqa: E402
import errors  # noqa: E402
import features  # noqa: E402
import phases  # noqa: E402
import states  # noqa: E402


@pytest.mark.parametrize("series", [errors, features, phases, states, devops], ids=lambda m: m.__name__)
def test_scenes_use_the_3d_look(series):
    for key in series.SCENES:
        svg = series.render(key)
        ids = {el.get("id") for el in ET.fromstring(svg.split("\n", 2)[2]).iter() if el.get("id")}
        assert {"g-cylinder", "g-ball", "g-prop"} <= ids, key  # 3D base and prop light
        assert 'fill="url(#g-prop)"' in svg, key
        refs = set(re.findall(r"url\(#([\w-]+)\)", svg))
        assert refs <= ids, (key, refs - ids)  # every paint/clip reference resolves
