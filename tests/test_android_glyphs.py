"""The registry glyphs exported as Android vector drawables."""
import importlib.util
import re
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SHIPPED = ROOT / "exports" / "icons" / "android" / "drawable"
REGISTRY = yaml.safe_load((ROOT / "style" / "icon-registry.yaml").read_text(encoding="utf-8"))
GLYPHS = sorted(
    {entry["mdi"] for key, group in REGISTRY.items() if key != "version" for entry in group.values()}
)
ANDROID = "{http://schemas.android.com/apk/res/android}"

spec = importlib.util.spec_from_file_location("android_glyphs", ROOT / "scripts/kami/android_glyphs.py")
android_glyphs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(android_glyphs)

# Strict form of the exported path data: single spaces, a digit before every
# decimal point, arc flags as tokens of their own, complete argument groups.
N = r"-?\d+(?:\.\d+)?"


def group(count: int) -> str:
    return " ".join([N] * count)


ARGUMENTS = {
    "MmLlTt": group(2), "HhVv": N, "Cc": group(6), "SsQq": group(4),
    "Aa": f"{group(3)} [01] [01] {group(2)}",
}
SEGMENT = "|".join([f"[{c}]{a}(?: {a})*" for c, a in ARGUMENTS.items()] + ["[Zz]"])
STRICT_PATH = re.compile(f"(?=[Mm])(?:{SEGMENT})+")


def resource_file(glyph: str) -> str:
    return "ic_mdi_" + glyph.replace("-", "_") + ".xml"


def exported_path(glyph: str) -> str:
    return ET.parse(SHIPPED / resource_file(glyph)).getroot().find("path").get(f"{ANDROID}pathData")


def geometry(path: str) -> list[tuple[str, list[Decimal]]]:
    """Command letters with their numbers, read by the SVG grammar (independent of the generator)."""
    n = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"
    sep = r"[\s,]*"
    arc = re.compile(sep.join([f"({n})"] * 3 + ["([01])"] * 2 + [f"({n})"] * 2))
    commands = []
    for letter, text in re.findall(r"([MmLlHhVvCcSsQqTtAaZz])([^MmLlHhVvCcSsQqTtAaZz]*)", path):
        pattern = arc if letter in "Aa" else re.compile(f"({n})")
        assert not re.sub(r"[\s,]", "", pattern.sub("", text)), f"unread path data in {letter}{text}"
        commands.append((letter, [Decimal(v) for m in pattern.finditer(text) for v in m.groups()]))
    return commands


@pytest.fixture
def icons():
    pytest.importorskip("material")
    return android_glyphs.source_dir()


def test_every_registry_glyph_has_an_export_and_vice_versa():
    assert {p.name for p in SHIPPED.glob("ic_mdi_*.xml")} == {resource_file(g) for g in GLYPHS}


def test_resource_names_are_valid_and_unique():
    names = [android_glyphs.resource_name(glyph) for glyph in GLYPHS]
    assert len(set(names)) == len(names)
    for name in names:
        assert re.fullmatch(r"[a-z][a-z0-9_]*", name), name


@pytest.mark.parametrize("glyph", GLYPHS)
def test_export_is_a_tintable_24dp_vector_with_licence(glyph):
    text = (SHIPPED / resource_file(glyph)).read_text(encoding="utf-8")
    root = ET.fromstring(text)
    assert root.tag == "vector"
    assert root.attrib == {
        f"{ANDROID}width": "24dp",
        f"{ANDROID}height": "24dp",
        f"{ANDROID}viewportWidth": "24",
        f"{ANDROID}viewportHeight": "24",
    }
    (path,) = root
    assert path.tag == "path"
    assert set(path.attrib) == {f"{ANDROID}fillColor", f"{ANDROID}pathData"}
    assert path.get(f"{ANDROID}fillColor") == "#FF000000"
    comment = re.search(r"<!--(.*?)-->", text[: text.index("<vector")], re.DOTALL).group(1)
    assert f'Material Design Icons "{glyph}" by Pictogrammers, Apache License 2.0.' in comment


@pytest.mark.parametrize("glyph", GLYPHS)
def test_path_data_is_strictly_tokenised(glyph):
    assert STRICT_PATH.fullmatch(exported_path(glyph))


@pytest.mark.parametrize("glyph", GLYPHS)
def test_geometry_equals_the_source(icons, glyph):
    source = ET.parse(icons / f"{glyph}.svg").getroot()[0].get("d")
    assert geometry(exported_path(glyph)) == geometry(source)


@pytest.mark.parametrize(
    "packed,separate",
    [
        ("M1 2a1 1 0 011 1z", "M1 2a1 1 0 0 1 1 1z"),
        ("M1 2a1 1 0 01.5-.5", "M1 2a1 1 0 0 1 0.5 -0.5"),
        ("M1 2A1 1 0 10-3 4 1 1 0 005 6", "M1 2A1 1 0 1 0 -3 4 1 1 0 0 0 5 6"),
        ("m1-2-.74.73H3Z", "m1 -2 -0.74 0.73H3Z"),
    ],
)
def test_normalise_separates_every_argument(packed, separate):
    assert android_glyphs.normalise(packed) == separate
    assert geometry(packed) == geometry(separate)


@pytest.mark.parametrize("path", ["L1 2", "M1", "M1 2h", "M1 2a1 1 0 2 1 1 1", "M1 2h1e3", "M1 2z3"])
def test_normalise_rejects_unexpected_path_data(path):
    with pytest.raises(ValueError):
        android_glyphs.normalise(path)


def test_shipped_glyphs_are_current(icons, tmp_path):
    written = android_glyphs.build(tmp_path)
    assert written == sorted(tmp_path.iterdir())
    fresh = {path.name: path.read_bytes() for path in written}
    assert fresh == {path.name: path.read_bytes() for path in SHIPPED.glob("ic_mdi_*.xml")}


def test_missing_glyph_fails_before_writing(icons, tmp_path, monkeypatch):
    monkeypatch.setattr(android_glyphs, "registry_glyphs", lambda: [GLYPHS[0], "no-such-glyph"])
    with pytest.raises(FileNotFoundError, match="no-such-glyph"):
        android_glyphs.build(tmp_path / "out")
    assert not (tmp_path / "out").exists()


@pytest.mark.parametrize(
    "svg",
    [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M1 2h3z"/></svg>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M1 2z"/><path d="M1 2z"/></svg>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M1 2h"/></svg>',
    ],
    ids=["viewbox", "two-paths", "path-data"],
)
def test_unexpected_source_fails_before_writing(tmp_path, monkeypatch, svg):
    icons = tmp_path / "icons"
    icons.mkdir()
    (icons / "good.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M1 2h3z"/></svg>'
    )
    (icons / "odd.svg").write_text(svg)
    monkeypatch.setattr(android_glyphs, "source_dir", lambda: icons)
    monkeypatch.setattr(android_glyphs, "registry_glyphs", lambda: ["good", "odd"])
    with pytest.raises(ValueError, match="odd.svg"):
        android_glyphs.build(tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_stale_export_is_removed_and_other_files_stay(icons, tmp_path):
    (tmp_path / "ic_mdi_no_longer_used.xml").write_text("<vector/>")
    (tmp_path / "ic_other.xml").write_text("<vector/>")
    android_glyphs.build(tmp_path)
    assert not (tmp_path / "ic_mdi_no_longer_used.xml").exists()
    assert (tmp_path / "ic_other.xml").exists()
