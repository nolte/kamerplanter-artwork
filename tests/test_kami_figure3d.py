import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/kami"))
import figure3d  # noqa: E402

TETRAHEDRON = """solid t
facet normal 0 0 -1
outer loop
vertex 0 0 0
vertex 0 1 0
vertex 1 0 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 0 0 0
vertex 1 0 0
vertex 0 0 1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 0 0 0
vertex 0 0 1
vertex 0 1 0
endloop
endfacet
facet normal 1 1 1
outer loop
vertex 1 0 0
vertex 0 1 0
vertex 0 0 1
endloop
endfacet
endsolid t
"""


def shipped_parts() -> list[figure3d.Part]:
    xml = zipfile.ZipFile(figure3d.OUT).read("3D/3dmodel.model").decode()
    colors = re.findall(r'<base name="(\w+)" displaycolor="(#\w{6})FF"/>', xml)
    meshes = re.findall(r'<object id="\d+" type="model" name="(\w+)" pid="1".*?</object>', xml, re.S)
    bodies = re.findall(r'<object id="\d+" type="model" name="\w+" pid="1".*?</object>', xml, re.S)
    assert [name for name, _ in colors] == meshes
    parts = []
    for (name, color), body in zip(colors, bodies):
        vertices = [tuple(map(float, v)) for v in re.findall(r'<vertex x="(\S+)" y="(\S+)" z="(\S+)"/>', body)]
        triangles = [tuple(map(int, t)) for t in re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"/>', body)]
        parts.append(figure3d.Part(name, color.lower(), vertices, triangles))
    return parts


def test_stl_corners_are_merged_and_scaled():
    vertices, triangles = figure3d.parse_stl(TETRAHEDRON, scale=2)
    assert len(vertices) == 4 and len(triangles) == 4
    assert max(max(v) for v in vertices) == 2


def test_closed_mesh_has_no_open_edges_and_a_hole_is_found():
    _, triangles = figure3d.parse_stl(TETRAHEDRON)
    assert figure3d.open_edges(triangles) == 0
    assert figure3d.open_edges(triangles[:3]) == 3


def test_written_3mf_holds_one_component_per_part(tmp_path):
    vertices, triangles = figure3d.parse_stl(TETRAHEDRON)
    parts = [figure3d.Part("pot", "#8d6e63", vertices, triangles), figure3d.Part("eyes", "#000000", vertices, triangles)]
    figure3d.write_3mf(parts, tmp_path / "t.3mf")
    archive = zipfile.ZipFile(tmp_path / "t.3mf")
    assert set(archive.namelist()) == {"[Content_Types].xml", "_rels/.rels", "3D/3dmodel.model"}
    xml = archive.read("3D/3dmodel.model").decode()
    assert xml.count("<component ") == 2
    assert 'displaycolor="#8D6E63FF"' in xml and '<item objectid="4"/>' in xml


def test_shipped_figure_matches_the_scad_palette():
    parts = shipped_parts()
    assert [(p.name, p.color) for p in parts] == figure3d.palette(figure3d.SCAD.read_text(encoding="utf-8"))


def test_every_shipped_part_is_a_closed_solid():
    for part in shipped_parts():
        assert figure3d.open_edges(part.triangles) == 0, part.name
        assert figure3d.volume(part) > 0, part.name


def test_shipped_figure_stands_on_the_bed_and_is_100_mm_tall():
    zs = [v[2] for part in shipped_parts() for v in part.vertices]
    assert min(zs) == 0
    assert 97 <= max(zs) <= 100


def test_eyes_and_mouth_stand_out_from_the_pot_wall():
    parts = {part.name: part for part in shipped_parts()}

    def rise(name):  # how far the part reaches beyond the conical pot wall (radius 18 mm at the bed, 24 mm at z = 32)
        return max((x * x + y * y) ** 0.5 - (18 + 6 * z / 32) for x, y, z in parts[name].vertices)

    assert 0.8 <= rise("eyes") <= 1.2
    assert 0.3 <= rise("mouth") <= 0.7
    assert rise("glints") <= rise("eyes") + 0.01


def test_hands_rest_in_the_support_cups():
    parts = {part.name: part for part in shipped_parts()}
    hand = min(v[2] for v in parts["arms"].vertices)
    cup = max(v[2] for v in parts["support"].vertices)
    assert cup > hand  # the cup reaches up around the ball hand
    assert min(v[2] for v in parts["support"].vertices) == 0
