import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/kami"))
import compose  # noqa: E402
import leaf_shapes  # noqa: E402
import leaves  # noqa: E402

BASE = compose.BASE_3D.read_text(encoding="utf-8")
SHIPPED = leaf_shapes.OUT_DIR


def test_every_shape_is_shipped():
    assert {p.stem.removeprefix("kami-leafshape-") for p in SHIPPED.glob("*.svg")} == {s.name for s in leaf_shapes.SHAPES}


def test_shapes_swap_the_leaf_and_keep_references_valid():
    for shape in leaf_shapes.SHAPES:
        svg = leaf_shapes.render(BASE, shape)
        assert svg != BASE and f'd="{shape.outline}"' in svg
        ids = {el.get("id") for el in ET.fromstring(svg.split("\n", 1)[1] if svg.startswith("<?xml") else svg).iter() if el.get("id")}
        assert set(re.findall(r'url\(#([\w-]+)\)|href="#([\w-]+)"', svg)) and all(
            ref in ids for pair in re.findall(r'url\(#([\w-]+)\)|href="#([\w-]+)"', svg) for ref in pair if ref
        ), shape.name


def test_leaf_poses_work_on_every_shape():
    for shape in leaf_shapes.SHAPES:
        posed = leaves.render(leaf_shapes.render(BASE, shape), compose.pose("haengend"))
        assert posed.count('<use href="#leaf" transform=') == 2, shape.name


def test_shipped_files_are_current():
    for shape in leaf_shapes.SHAPES:
        assert (SHIPPED / f"kami-leafshape-{shape.name}.svg").read_text(encoding="utf-8") == leaf_shapes.render(BASE, shape)
