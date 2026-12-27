"""Checks for style/icon-registry.yaml, the shared concept-to-icon map of all Kamerplanter apps."""

import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = yaml.safe_load((ROOT / "style" / "icon-registry.yaml").read_text(encoding="utf-8"))
GROUPS = [group for group in REGISTRY if group != "version"]
ENTRIES = [(f"{group}.{key}", entry) for group in GROUPS for key, entry in REGISTRY[group].items()]
IDS = [name for name, _ in ENTRIES]
ALLOWED = {"mdi", "emoji", "illustration", "color"}
HEX = re.compile(r"#[0-9A-Fa-f]{6}")


@pytest.mark.parametrize(("name", "entry"), ENTRIES, ids=IDS)
def test_entry_is_well_formed(name, entry):
    assert set(entry) <= ALLOWED
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", entry["mdi"])
    if "illustration" in entry:
        assert (ROOT / entry["illustration"]).is_file()
    if "color" in entry:
        assert set(entry["color"]) == {"light", "dark"}
        assert all(HEX.fullmatch(value) for value in entry["color"].values())


def test_keys_are_backend_identifiers():
    for name in IDS:
        assert re.fullmatch(r"[a-z_]+\.[a-z0-9]+(_[a-z0-9]+)*", name)


def test_every_phase_has_illustration_colour_and_emoji():
    for key, entry in REGISTRY["phases"].items():
        assert {"illustration", "color", "emoji"} <= set(entry), key


def test_every_phase_illustration_is_registered():
    registered = {Path(entry["illustration"]).name for entry in REGISTRY["phases"].values()}
    shipped = {path.name for path in (ROOT / "exports/illustrations/phases").glob("*.svg")}
    assert registered == shipped


@pytest.mark.parametrize("group", GROUPS)
def test_glyphs_are_distinct_within_a_group(group):
    glyphs = [entry["mdi"] for entry in REGISTRY[group].values()]
    assert len(glyphs) == len(set(glyphs))


@pytest.mark.parametrize("lang", ["de", "en"])
def test_docs_page_describes_every_entry(lang):
    page = (ROOT / "docs" / lang / "references" / "icon-set.md").read_text(encoding="utf-8")
    rows = sum(line.startswith("| `") for line in page.splitlines())
    for name, entry in ENTRIES:
        key = name.split(".")[1]
        assert f"| `{key}` | :material-{entry['mdi']}:" in page, name
    assert rows == len(ENTRIES)


def test_a_key_has_the_same_glyph_in_every_group():
    glyphs = {}
    for name, entry in ENTRIES:
        glyphs.setdefault(name.split(".")[1], set()).add(entry["mdi"])
    assert {key: found for key, found in glyphs.items() if len(found) > 1} == {}


@pytest.mark.parametrize(("name", "entry"), ENTRIES, ids=IDS)
def test_mdi_name_exists(name, entry):
    """Against the Material Design Icons bundled with mkdocs-material (docs dependency group)."""
    material = pytest.importorskip("material")
    icons = Path(material.__file__).parent / "templates" / ".icons" / "material"
    assert (icons / f"{entry['mdi']}.svg").is_file()
