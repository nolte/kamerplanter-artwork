"""Build the printable KAMI figure: one multi-part 3MF from scripts/kami/figure3d.scad.

OpenSCAD renders every colour part on its own; this script checks that each part is a
closed mesh and packs the parts into one 3MF object whose components carry the
palette colour (KAMI-CHARACTER-REFERENCE §3.1) as their base material.

    uv run python scripts/kami/figure3d.py [--scale 1.0] [--out FILE]

Needs the `openscad` command.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import tempfile
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import quoteattr

ROOT = Path(__file__).resolve().parents[2]
SCAD = Path(__file__).with_name("figure3d.scad")
OUT = ROOT / "exports/3d/kami-figure.3mf"

Vertex = tuple[float, float, float]
Triangle = tuple[int, int, int]

CONTENT_TYPES = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
    "</Types>\n"
)
RELS = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
    'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>'
    "</Relationships>\n"
)


@dataclass(frozen=True)
class Part:
    name: str
    color: str  # "#rrggbb"
    vertices: list[Vertex]
    triangles: list[Triangle]


def palette(scad: str) -> list[tuple[str, str]]:
    """Part names and colours, in order, from the COLORS list of the SCAD source."""
    block = re.search(r"COLORS = \[(.*?)\n\];", scad, re.S)
    return re.findall(r'\["(\w+)", "(#[0-9a-fA-F]{6})"\]', block.group(1))


def parse_stl(text: str, scale: float = 1.0) -> tuple[list[Vertex], list[Triangle]]:
    """Read an ASCII STL into an indexed mesh, merging identical corners."""
    index: dict[Vertex, int] = {}
    corners = []
    for x, y, z in re.findall(r"vertex\s+(\S+)\s+(\S+)\s+(\S+)", text):
        vertex = (round(float(x) * scale, 5), round(float(y) * scale, 5), round(float(z) * scale, 5))
        corners.append(index.setdefault(vertex, len(index)))
    triangles = [tuple(corners[i : i + 3]) for i in range(0, len(corners), 3)]
    return list(index), [t for t in triangles if len(set(t)) == 3]


def open_edges(triangles: list[Triangle]) -> int:
    """Edges that are not shared by exactly two triangles with opposite direction; 0 for a closed mesh."""
    edges = Counter()
    for a, b, c in triangles:
        edges.update(((a, b), (b, c), (c, a)))
    return sum(1 for (a, b), n in edges.items() if n != 1 or edges[(b, a)] != 1)


def volume(part: Part) -> float:
    total = 0.0
    for a, b, c in part.triangles:
        (ax, ay, az), (bx, by, bz), (cx, cy, cz) = (part.vertices[i] for i in (a, b, c))
        total += ax * (by * cz - bz * cy) - ay * (bx * cz - bz * cx) + az * (bx * cy - by * cx)
    return total / 6


def model_xml(parts: list[Part]) -> str:
    out = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
        '<metadata name="Title">Kami</metadata>',
        '<metadata name="Application">kamerplanter-artwork scripts/kami/figure3d.py</metadata>',
        "<resources>",
        '<basematerials id="1">',
        *(f"<base name={quoteattr(p.name)} displaycolor={quoteattr(p.color.upper() + 'FF')}/>" for p in parts),
        "</basematerials>",
    ]
    for number, part in enumerate(parts):
        out.append(f'<object id="{number + 2}" type="model" name={quoteattr(part.name)} pid="1" pindex="{number}">')
        out.append("<mesh><vertices>")
        out.extend(f'<vertex x="{x:g}" y="{y:g}" z="{z:g}"/>' for x, y, z in part.vertices)
        out.append("</vertices><triangles>")
        out.extend(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in part.triangles)
        out.append("</triangles></mesh></object>")
    assembly = len(parts) + 2
    out.append(f'<object id="{assembly}" type="model" name="kami"><components>')
    out.extend(f'<component objectid="{number + 2}"/>' for number in range(len(parts)))
    out.append("</components></object>")
    out.append(f'</resources><build><item objectid="{assembly}"/></build></model>')
    return "\n".join(out) + "\n"


def write_3mf(parts: list[Part], path: Path) -> None:
    """Write the parts as one object with one component per part; equal parts give equal bytes."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, text in (
            ("[Content_Types].xml", CONTENT_TYPES),
            ("_rels/.rels", RELS),
            ("3D/3dmodel.model", model_xml(parts)),
        ):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, text)


def render(name: str, color: str, scale: float, workdir: Path) -> Part:
    stl = workdir / f"{name}.stl"
    done = subprocess.run(
        ["openscad", "-o", str(stl), "-D", f'part="{name}"', "--export-format", "asciistl", str(SCAD)],
        capture_output=True,
        text=True,
    )
    if done.returncode != 0:
        raise SystemExit(f"openscad failed for part {name}:\n{done.stderr}")
    vertices, triangles = parse_stl(stl.read_text(), scale)
    return Part(name, color, vertices, triangles)


def build(scale: float) -> list[Part]:
    colors = palette(SCAD.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor() as pool:
        return list(pool.map(lambda entry: render(*entry, scale, Path(tmp)), colors))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--scale", type=float, default=1.0, help="1.0 gives a figure 100 mm tall")
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()

    parts = build(args.scale)
    broken = {part.name: open_edges(part.triangles) for part in parts if open_edges(part.triangles)}
    for part in parts:
        zs = [v[2] for v in part.vertices]
        print(f"{part.name:8} {part.color}  {len(part.triangles):6} triangles  "
              f"{volume(part) / 1000:7.2f} cm3  z {min(zs):6.2f} .. {max(zs):6.2f}")
    if broken:
        raise SystemExit(f"parts with open edges: {broken}")
    write_3mf(parts, args.out)
    print(f"wrote {args.out} ({args.out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
