"""Unit tests for the ``ref_images:`` pass-through in ``scripts/kami/render.py``.

Reference-sheet jobs hand approved KAMI reference images to flux-2-klein-4b via
``--ref-image``. ``subprocess.run`` is replaced so no network call is made.
"""

from __future__ import annotations

import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml

_RENDER_PY = Path(__file__).resolve().parents[1] / "scripts" / "kami" / "render.py"


def _load_render() -> ModuleType:
    spec = importlib.util.spec_from_file_location("kami_render_refs", _RENDER_PY)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["kami_render_refs"] = module
    spec.loader.exec_module(module)
    return module


render = _load_render()


def _write_manifest(tmp_path: Path, jobs: list[dict[str, Any]], **defaults: Any) -> Path:
    manifest = tmp_path / "manifest.yaml"
    manifest.write_text(
        yaml.safe_dump({"defaults": {"render_dir": str(tmp_path / "render"), **defaults}, "jobs": jobs}),
        encoding="utf-8",
    )
    return manifest


def _generate(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, manifest: Path) -> tuple[int, list[list[str]]]:
    captured: list[list[str]] = []

    def fake_run(cmd: list[str], **_kwargs: Any) -> subprocess.CompletedProcess[str]:
        captured.append(cmd)
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(render.subprocess, "run", fake_run)
    monkeypatch.setattr(render, "resolve_image_generate", lambda: tmp_path / "image_generate.py")
    args = argparse.Namespace(
        manifest=manifest, render_dir=None, only=None, provider=None, model=None,
        max_attempts=None, dry_run=False, force=False,
    )
    return render.cmd_generate(args), captured


def test_ref_images_are_passed_as_ref_image_flags(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    ref_a = tmp_path / "a.png"
    ref_b = tmp_path / "b.png"
    ref_a.write_bytes(b"png")
    ref_b.write_bytes(b"png")
    manifest = _write_manifest(
        tmp_path,
        [{"id": "ref-pose-x", "prompt": "p", "model": "flux-2-klein-4b", "ref_images": [str(ref_a), str(ref_b)]}],
    )

    rc, calls = _generate(monkeypatch, tmp_path, manifest)

    assert rc == 0
    argv = calls[0]
    refs = [argv[i + 1] for i, tok in enumerate(argv) if tok == "--ref-image"]
    assert refs == [str(ref_a), str(ref_b)]


def test_missing_reference_waits_instead_of_failing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    manifest = _write_manifest(
        tmp_path,
        [{"id": "ref-usecase-x", "prompt": "p", "model": "flux-2-klein-4b", "ref_images": [str(tmp_path / "nope.png")]}],
    )

    rc, calls = _generate(monkeypatch, tmp_path, manifest)

    assert rc == 0
    assert calls == []
    state = render.load_state(tmp_path / "render")
    assert state["ref-usecase-x"]["status"] == render.PENDING
    assert state["ref-usecase-x"]["attempts"] == 0


def test_ref_images_without_klein_model_fail(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    ref = tmp_path / "a.png"
    ref.write_bytes(b"png")
    manifest = _write_manifest(tmp_path, [{"id": "ref-x", "prompt": "p", "ref_images": [str(ref)]}])

    rc, calls = _generate(monkeypatch, tmp_path, manifest)

    assert rc == 1
    assert calls == []


@pytest.mark.parametrize("refs", [["a", "b", "c", "d", "e"], "brand/logo@2x.png", [""]])
def test_manifest_rejects_invalid_ref_images(tmp_path: Path, refs: Any) -> None:
    manifest = _write_manifest(tmp_path, [{"id": "ref-x", "prompt": "p", "ref_images": refs}])

    with pytest.raises(render.RenderError):
        render.load_manifest(manifest)


def test_job_can_opt_out_of_anatomy_anchor() -> None:
    job = {"id": "ref-base-armless", "prompt": "scene", "anatomy_anchor": False}

    assert render.resolve_prompt(job, "ANCHOR with two arms") == "scene"


def test_anchor_is_prepended_by_default() -> None:
    assert render.resolve_prompt({"id": "x", "prompt": "scene"}, "ANCHOR") == "ANCHOR\n\nscene"
