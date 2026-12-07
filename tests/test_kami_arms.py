"""Unit tests for ``scripts/kami/arms.py`` and the ``compose:`` job in ``render.py``."""

from __future__ import annotations

import argparse
import importlib.util
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml
from PIL import Image, ImageDraw

_KAMI = Path(__file__).resolve().parents[1] / "scripts" / "kami"


def _load(name: str, file: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, _KAMI / file)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


arms = _load("kami_arms", "arms.py")
render = _load("kami_render_compose", "render.py")

ARM = arms.ARM_COLOR
SPEC = {"arms": {"left": [[0.1, -0.1], [0.12, -0.3]], "right": [[0.2, 0.0], [0.4, 0.0]]}}


def _armless_pot(path: Path) -> Path:
    img = Image.new("RGB", (400, 400), (250, 250, 250))
    ImageDraw.Draw(img).polygon([(120, 150), (280, 150), (260, 350), (140, 350)], fill=(190, 110, 90))
    img.save(path)
    return path


def _arm_pixels(img: Image.Image, box: tuple[int, int, int, int]) -> int:
    crop = img.crop(box).convert("RGB")
    return sum(1 for px in crop.get_flattened_data() if px == ARM)


def test_compose_draws_one_arm_on_each_side_of_the_pot(tmp_path: Path) -> None:
    out = tmp_path / "out.png"

    arms.compose(_armless_pot(tmp_path / "base.png"), SPEC, out)

    img = Image.open(out)
    assert _arm_pixels(img, (0, 150, 125, 400)) > 0  # left of the pot
    assert _arm_pixels(img, (280, 150, 400, 400)) > 0  # right of the pot
    assert _arm_pixels(img, (0, 0, 400, 140)) == 0  # nothing above the pot rim


def test_compose_requires_exactly_two_arms(tmp_path: Path) -> None:
    with pytest.raises(arms.ComposeError):
        arms.compose(_armless_pot(tmp_path / "base.png"), {"arms": {"left": [[0.1, 0.1]]}}, tmp_path / "o.png")


def test_compose_rejects_image_without_pot(tmp_path: Path) -> None:
    base = tmp_path / "blank.png"
    Image.new("RGB", (100, 100), "white").save(base)

    with pytest.raises(arms.ComposeError):
        arms.compose(base, SPEC, tmp_path / "o.png")


def _generate(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, jobs: list[dict[str, Any]]) -> int:
    manifest = tmp_path / "manifest.yaml"
    manifest.write_text(yaml.safe_dump({"defaults": {"render_dir": str(tmp_path / "render")}, "jobs": jobs}))
    monkeypatch.setattr(render, "resolve_image_generate", lambda: tmp_path / "image_generate.py")
    args = argparse.Namespace(
        manifest=manifest, render_dir=None, only=None, provider=None, model=None,
        max_attempts=None, dry_run=False, force=False,
    )
    return render.cmd_generate(args)


def test_compose_job_is_drawn_and_awaits_review(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    base = _armless_pot(tmp_path / "base.png")

    rc = _generate(monkeypatch, tmp_path, [{"id": "ref-pose-x", "compose": {"base": str(base), **SPEC}}])

    assert rc == 0
    js = render.load_state(tmp_path / "render")["ref-pose-x"]
    assert js["status"] == render.GENERATED
    assert Path(js["last_image"]).is_file()


def test_compose_job_waits_for_missing_base(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    rc = _generate(
        monkeypatch, tmp_path, [{"id": "ref-pose-x", "compose": {"base": str(tmp_path / "nope.png"), **SPEC}}]
    )

    assert rc == 0
    assert render.load_state(tmp_path / "render")["ref-pose-x"]["status"] == render.PENDING


def test_manifest_rejects_incomplete_compose(tmp_path: Path) -> None:
    manifest = tmp_path / "m.yaml"
    manifest.write_text(yaml.safe_dump({"jobs": [{"id": "x", "compose": {"base": "b.png"}}]}))

    with pytest.raises(render.RenderError):
        render.load_manifest(manifest)


def test_find_pot_ignores_terracotta_coloured_props_beside_the_pot(tmp_path: Path) -> None:
    base = _armless_pot(tmp_path / "base.png")
    img = Image.open(base)
    ImageDraw.Draw(img).ellipse((10, 200, 60, 250), fill=(255, 167, 38))  # orange fruit, left

    assert arms.find_pot(img)[0] >= 116  # left edge is still the pot, not the fruit


def test_reach_draws_the_hand_onto_the_prop(tmp_path: Path) -> None:
    base = _armless_pot(tmp_path / "base.png")
    img = Image.open(base)
    ImageDraw.Draw(img).rectangle((320, 180, 360, 260), fill=(79, 195, 247))  # can, right
    img.save(base)
    out = tmp_path / "out.png"

    arms.compose(base, {"arms": {"left": [[0.1, -0.1], [0.12, -0.3]], "right": "reach"}}, out)

    result = Image.open(out)
    assert _arm_pixels(result, (312, 170, 340, 270)) > 0  # ball hand on the prop's near edge
    assert _arm_pixels(result, (345, 170, 400, 270)) == 0  # arm stops at the prop


def test_reach_without_a_prop_fails(tmp_path: Path) -> None:
    with pytest.raises(arms.ComposeError):
        arms.compose(_armless_pot(tmp_path / "base.png"),
                     {"arms": {"left": "reach", "right": "reach"}}, tmp_path / "out.png")


def test_reach_finds_a_prop_that_touches_a_leaf(tmp_path: Path) -> None:
    base = _armless_pot(tmp_path / "base.png")
    img = Image.open(base)
    draw = ImageDraw.Draw(img)
    draw.polygon([(200, 150), (390, 60), (330, 140)], fill=(102, 187, 106))  # leaf reaching right
    draw.rectangle((320, 120, 360, 260), fill=(158, 158, 158))  # gray prop touching the leaf
    img.save(base)
    out = tmp_path / "out.png"

    arms.compose(base, {"arms": {"left": [[0.1, -0.1], [0.12, -0.3]], "right": "reach"}}, out)

    assert _arm_pixels(Image.open(out), (312, 110, 340, 270)) > 0
