# Kami as a printable figure

`kami-figure.3mf` is Kami as a solid figure for an FDM printer: 100 mm tall, 65 mm wide,
56 mm deep. It is built from [`scripts/kami/figure3d.scad`](../../scripts/kami/figure3d.scad)
by `task kami:figure3d`; do not edit the file by hand.

## Parts and colors

The file holds one object with ten parts. Each part carries its palette color from
`KAMI-CHARACTER-REFERENCE.md` §3.1 as a 3MF base material. Slicers read the parts; most of
them do not turn the colors into filament assignments, so assign a filament to each part.

| Part | Color | Hex |
|---|---|---|
| `pot` | terracotta | `#8d6e63` |
| `stripe` | light terracotta | `#a1887f` |
| `soil` | brown | `#795548` |
| `leaves` | leaf green | `#66bb6a` |
| `stem` | stem green | `#43a047` |
| `arms`, `mouth` | dark green | `#1b5e20` |
| `eyes` | black | `#000000` |
| `glints` | white | `#ffffff` |
| `support` | any, breaks away | – |

With four filaments: terracotta for `pot` and `soil`, a light tone for `stripe` and `glints`,
green for `leaves` and `stem`, and a dark tone for `arms`, `mouth` and `eyes`. Print `support`
in whichever of them is loaded.

## Printing

- Orientation as in the file: the pot stands flat on the bed.
- Layer height 0.2 mm, 0.4 mm nozzle. Nothing is thinner than 1.6 mm; the arms are 5 mm
  tubes with 9 mm ball hands, the stem is 6 mm thick, the leaves 4 mm.
- Slicer supports: off. The only overhang beyond 45 degrees is the underside of the two
  hands. Each hand sits in a cup of the `support` part, 0.25 mm below it. Break the two cups
  off after the print.
- To use slicer supports instead, delete the `support` part and enable supports touching the
  bed only.
- The face stands out from the pot wall: each eye is a dome 1 mm high, the mouth a rounded
  ridge 0.5 mm high. Both meet the wall at a shallow angle and need no support. The glints
  lie flush in the eye domes. A single-color print therefore still shows eyes and mouth.
- Eyes, mouth and stripe reach 1.2 mm into the wall, so the colors stay solid when sanded.

## Other sizes

`uv run python scripts/kami/figure3d.py --scale 1.5 --out kami-150.3mf` writes a figure
150 mm tall. Below scale 0.8 the mouth gets thinner than three nozzle widths.
