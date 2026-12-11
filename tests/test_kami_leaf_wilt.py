import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/kami"))
import compose  # noqa: E402
import leaf_shapes  # noqa: E402
import leaf_wilt  # noqa: E402
import leaves  # noqa: E402

BASE = compose.BASE_3D.read_text(encoding="utf-8")


def leaf_group(svg: str) -> str:
    return leaf_shapes.LEAF_GROUP.search(svg)[0]


def test_stages_recolour_only_leaves_and_stem():
    def outside_stem(svg: str) -> str:  # pot, face, arms and soil
        return svg[svg.index("  <!-- POT BODY") : svg.index("  <!-- STEM")] + svg[svg.index("  <!-- soil heaped") :]

    pot = outside_stem(BASE)
    for stage in leaf_wilt.STAGES:
        svg = leaf_wilt.render(BASE, stage)
        group = leaf_group(svg).lower()
        assert not set(leaf_wilt.ROLES) - {"#1b5e20"} & set(leaf_shapes_hex(group)), stage.name  # no leaf green left
        assert outside_stem(svg) == pot, stage.name  # pot, face, arms untouched
        assert ("#43a047" in svg[svg.index("  <!-- STEM") : svg.index("  <!-- soil heaped")]) == (not stage.stem)


def leaf_shapes_hex(text: str) -> list[str]:
    return leaf_wilt._HEX.findall(text)


def test_stages_work_on_shapes_and_poses():
    for stage in leaf_wilt.STAGES:
        for shape in leaf_shapes.SHAPES:
            posed = leaves.render(leaf_wilt.render(leaf_shapes.render(BASE, shape), stage), compose.SAGGING)
            assert posed.count('<use href="#leaf" transform=') == 2, (stage.name, shape.name)


def test_shipped_files_are_current():
    shipped = {p.stem.removeprefix("kami-leaves-") for p in leaf_wilt.OUT_DIR.glob("*.svg")}
    assert shipped == {s.name for s in leaf_wilt.STAGES}
    for stage in leaf_wilt.STAGES:
        assert (leaf_wilt.OUT_DIR / f"kami-leaves-{stage.name}.svg").read_text(encoding="utf-8") == leaf_wilt.render(BASE, stage)
