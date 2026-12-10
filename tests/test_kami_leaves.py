import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/kami"))
import leaves  # noqa: E402

BASE_SVG = leaves.BASE.read_text(encoding="utf-8")
SVG = "{http://www.w3.org/2000/svg}"


def leaf_uses(svg: str) -> list[str]:
    root = ET.fromstring(svg)
    return [u.get("transform") for u in root.iter(f"{SVG}use") if u.get("href") == "#leaf"]


def test_every_pose_renders_two_turned_leaves():
    for pose in leaves.POSES:
        uses = leaf_uses(leaves.render(BASE_SVG, pose))
        assert len(uses) == 2
        assert f"rotate({pose.left:g} 468 388)" in uses[0]
        assert uses[1].startswith("translate(1030 0) scale(-1 1)")


def test_drooping_pose_rebuilds_both_stem_branches():
    pose = next(p for p in leaves.POSES if p.branch)
    svg = leaves.render(BASE_SVG, pose)
    assert all(b not in svg for b in leaves.BRANCHES)
    assert svg.count(pose.branch) == 2
    assert svg.count(leaves.mirror_path(pose.branch)) == 2


def test_mirror_path_mirrors_x_only():
    assert leaves.mirror_path("M500 10 C510 20 520 30 530 40") == "M530 10 C520 20 510 30 500 40"
