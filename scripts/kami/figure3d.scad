// Kami as a printable figure. Units: millimetres. The figure stands 100 mm tall at scale 1.
//
// Built by scripts/kami/figure3d.py, which renders every colour part on its own
// (`-D part="<name>"`) and packs the parts into exports/3d/kami-figure.3mf.
// `part = "all"` shows the coloured assembly for a preview.
//
// Print rules the shapes follow (FDM, 0.4 mm nozzle, no slicer supports needed):
//   - the pot stands flat on the bed and is solid;
//   - no surface leans more than about 45 degrees past vertical, except the two
//     hands, which sit in the break-away cups of the `support` part;
//   - nothing is thinner than 1.6 mm; arms are 5 mm tubes, the stem is 6 mm;
//   - the stripe is an inlay flush with the pot wall, 1.2 mm deep; eyes and mouth
//     reach as deep and rise from the wall as a shallow dome and a rounded ridge.

part = "all";

// Facet count: full in an export, coarse in the interactive preview so the editor stays responsive.
function fn(n) = $preview ? max(12, round(n * 0.3)) : n;

// --- pot ---------------------------------------------------------------------
R_BOT = 18;      // body radius at the bed
R_TOP = 24;      // body radius where the rim starts
Z_BODY = 32;     // height the body taper is measured over
Z_CHAMFER = 27;  // the rim's 45 degree underside starts here
R_RIM = 28;
Z_RIM = 40;      // top of the rim
Z_SOIL = 38;     // soil surface, 2 mm below the rim
INLAY = 1.2;

function r_body(z) = R_BOT + (R_TOP - R_BOT) * z / Z_BODY;

// --- face (front is -Y) ------------------------------------------------------
EYE_X = 8; EYE_Z = 20; EYE_R = 4.5;
EYE_RISE = 1.0;    // height of the eye dome above the wall
EYE_DOME_R = (EYE_R * EYE_R + EYE_RISE * EYE_RISE) / (2 * EYE_RISE);
GLINT_R = 1.3;
GLINT_AT = [-1.5, 1.6];  // offset from the eye centre, up and to the viewer's left
MOUTH_Z = 17.5; MOUTH_R = 4;
// The mouth is a round bead sunk into the wall so that it meets the wall at 45 degrees.
MOUTH_BEAD_R = 1.6;
MOUTH_SINK = MOUTH_BEAD_R * cos(45);
MOUTH_W = 2 * MOUTH_SINK;
WALL_LEAN = atan((R_TOP - R_BOT) / Z_BODY);  // the wall leans outwards by this angle
STRIPE = [4, 11];  // z range of the lighter band

// --- arms --------------------------------------------------------------------
ARM_R = 2.5;
HAND_R = 4.5;
ARM_Z = 20;      // attachment, at eye height
HAND_Z = 11;     // centre of the ball hand
ARC_R = 5;
ARM_ROOT = [r_body(ARM_Z) - 2, ARM_Z + 2];             // inside the pot wall
ARC_END_Z = HAND_Z + 1 + ARC_R * sin(45);
HAND_X = ARM_ROOT[0] + (ARM_ROOT[1] - ARC_END_Z) + ARC_R * (1 - cos(45));

// --- plant -------------------------------------------------------------------
STEM_R = 3;
STEM_SPLIT_Z = 44;
LEAF_T = 4;      // thickness
// Right leaf in the X/Z plane, as two cubic Bezier curves from the base to the tip.
// The outer edge leaves the base at 45 degrees and only gets steeper, so the lowest
// point of the leaf is the base on the stem and no part of it starts in mid-air.
LEAF_BASE = [8, 52];
LEAF_TIP = [26, 100];
LEAF_OUTER = [LEAF_BASE, [20, 64], [31, 76], LEAF_TIP];
LEAF_INNER = [LEAF_BASE, [2, 66], [8, 92], LEAF_TIP];
LEAF_RIB = [LEAF_BASE, [10, 68], [18, 86], LEAF_TIP];
LEAF_NODE = [9.2, 54.6];  // where the stem branch ends, inside the leaf base

COLORS = [
  ["pot", "#8d6e63"], ["stripe", "#a1887f"], ["soil", "#795548"],
  ["leaves", "#66bb6a"], ["stem", "#43a047"], ["arms", "#1b5e20"],
  ["mouth", "#1b5e20"], ["eyes", "#000000"], ["glints", "#ffffff"],
  ["support", "#bdbdbd"],
];

module pot_solid() {
  rotate_extrude($fn = fn(128))
    polygon([[0, 0], [R_BOT - 1, 0], [R_BOT, 1], [r_body(Z_CHAMFER), Z_CHAMFER],
             [R_RIM, Z_BODY], [R_RIM, Z_RIM - 1], [R_RIM - 1, Z_RIM], [0, Z_RIM]]);
}

// The outer INLAY millimetres of the body wall, where face and stripe sit.
module wall_skin() {
  difference() {
    pot_solid();
    inner_cone();
  }
}

module inner_cone() {
  rotate_extrude($fn = fn(128))
    polygon([[0, -1], [r_body(-1) - INLAY, -1],
             [r_body(Z_CHAMFER + 3) - INLAY, Z_CHAMFER + 3], [0, Z_CHAMFER + 3]]);
}

// Frame on the front wall at x = u, height z: origin on the surface, -Y along the outward normal.
module at_wall(u, z) {
  r = r_body(z);
  translate([u, -sqrt(r * r - u * u), z]) rotate([0, 0, asin(u / r)]) rotate([WALL_LEAN, 0, 0]) children();
}

// A disc along the wall normal, from behind the inlay depth to well outside the wall.
module wall_plug(r) { translate([0, 3, 0]) rotate([90, 0, 0]) cylinder(r = r, h = 8, $fn = fn(64)); }

module eye_dome() { translate([0, EYE_DOME_R - EYE_RISE, 0]) sphere(EYE_DOME_R, $fn = fn(128)); }

// The plug cut off by the dome on the outside and by the inlay depth on the inside.
module eye_solid(s) {
  difference() {
    at_wall(s * EYE_X, EYE_Z) intersection() { eye_dome(); wall_plug(EYE_R); }
    inner_cone();
  }
}

module glints() {
  for (s = [-1, 1]) difference() {
    at_wall(s * EYE_X, EYE_Z) intersection() {
      eye_dome();
      translate([GLINT_AT[0], 0, GLINT_AT[1]]) wall_plug(GLINT_R);
    }
    inner_cone();
  }
}

module eyes() {
  difference() {
    union() { eye_solid(-1); eye_solid(1); }
    glints();
  }
}

function mouth_at(a) = [MOUTH_R * cos(a), MOUTH_Z + MOUTH_R * sin(a)];

module mouth_2d() {
  for (a = [210 : 10 : 320])
    hull() for (b = [a, a + 10]) translate(mouth_at(b)) circle(MOUTH_W / 2, $fn = fn(16));
}

module mouth_bead() {
  for (a = [210 : 10 : 320])
    hull() for (b = [a, a + 10]) {
      q = mouth_at(b);
      at_wall(q[0], q[1]) translate([0, MOUTH_SINK, 0]) sphere(MOUTH_BEAD_R, $fn = fn(24));
    }
}

// The mouth outline pushed through the wall, kept where it is wall or bead, down to the inlay depth.
module mouth() {
  difference() {
    intersection() {
      rotate([90, 0, 0]) linear_extrude(R_RIM + 1) mouth_2d();
      union() { mouth_bead(); pot_solid(); }
    }
    inner_cone();
  }
}

module stripe() {
  intersection() {
    wall_skin();
    translate([0, 0, STRIPE[0]]) cylinder(r = R_RIM, h = STRIPE[1] - STRIPE[0]);
  }
}

module soil() {
  difference() {
    translate([0, 0, Z_SOIL - 2]) cylinder(r = R_RIM - 4, h = 2, $fn = fn(128));
    stem();
  }
}

// Centre line of the right arm in the X/Z plane, from the hand up to the root in the wall.
function arm_path() = concat(
  [[HAND_X, HAND_Z]],
  [for (t = [0 : 9 : 45]) [HAND_X - ARC_R + ARC_R * cos(t), HAND_Z + 1 + ARC_R * sin(t)]],
  [ARM_ROOT]
);

module arm() {
  p = arm_path();
  for (i = [0 : len(p) - 2])
    hull() for (q = [p[i], p[i + 1]]) translate([q[0], 0, q[1]]) sphere(ARM_R, $fn = fn(32));
  translate([HAND_X, 0, HAND_Z]) sphere(HAND_R, $fn = fn(48));
}

module arms() { for (s = [0, 1]) mirror([s, 0, 0]) arm(); }

// A cup on a foot under each hand. It ends 0.25 mm below the hand and breaks away.
module support() {
  for (s = [0, 1]) mirror([s, 0, 0]) translate([HAND_X, 0, 0]) difference() {
    union() {
      cylinder(r = 5, h = 0.6, $fn = fn(48));
      cylinder(r = 3.3, h = HAND_Z - HAND_R * sin(45), $fn = fn(48));
    }
    translate([0, 0, HAND_Z]) sphere(HAND_R + 0.25, $fn = fn(48));
  }
}

function bezier(c, t) =
  pow(1 - t, 3) * c[0] + 3 * pow(1 - t, 2) * t * c[1] + 3 * (1 - t) * t * t * c[2] + pow(t, 3) * c[3];

module leaf_2d() {
  n = 40;
  polygon(concat(
    [for (i = [0 : n]) bezier(LEAF_OUTER, i / n)],
    [for (i = [n - 1 : -1 : 1]) bezier(LEAF_INNER, i / n)]
  ));
}

module leaf_rib_2d() {
  for (i = [3 : 19])
    hull() for (t = [i / 24, (i + 1) / 24]) translate(bezier(LEAF_RIB, t)) circle(0.6, $fn = fn(12));
}

module leaf() {
  rotate([90, 0, 0]) difference() {
    hull() for (s = [-1, 1]) {
      translate([0, 0, s * LEAF_T / 2 - 0.005]) linear_extrude(0.01) offset(delta = -1) leaf_2d();
      translate([0, 0, s * (LEAF_T / 2 - 1) - 0.005]) linear_extrude(0.01) leaf_2d();
    }
    // midrib, engraved 0.6 mm into both faces
    for (s = [-1, 1]) translate([0, 0, s * (LEAF_T / 2 + 0.4) - 1]) linear_extrude(2) leaf_rib_2d();
  }
}

module leaves() { for (s = [0, 1]) mirror([s, 0, 0]) leaf(); }

module stem() {
  node = LEAF_NODE;
  difference() {
    union() {
      translate([0, 0, 30]) cylinder(r = STEM_R, h = STEM_SPLIT_Z - 30, $fn = fn(48));
      for (s = [0, 1]) mirror([s, 0, 0]) hull() {
        translate([0, 0, STEM_SPLIT_Z]) sphere(STEM_R, $fn = fn(48));
        translate([node[0], 0, node[1]]) sphere(STEM_R, $fn = fn(48));
      }
    }
    leaves();
  }
}

module pot() {
  difference() {
    pot_solid();
    translate([0, 0, Z_SOIL - 2]) cylinder(r = R_RIM - 4, h = Z_RIM, $fn = fn(128));
    stem(); arms(); eyes(); glints(); mouth(); stripe();
  }
}

module select(name) {
  if (name == "pot") pot();
  if (name == "stripe") stripe();
  if (name == "soil") soil();
  if (name == "leaves") leaves();
  if (name == "stem") stem();
  if (name == "arms") difference() { arms(); stripe(); }
  if (name == "mouth") mouth();
  if (name == "eyes") eyes();
  if (name == "glints") glints();
  if (name == "support") support();
}

// render() turns each part into one mesh before it is drawn. Without it the preview has to
// resolve more than 12 000 CSG products on the graphics card, which stalls or crashes the editor.
if (part == "all") { for (c = COLORS) color(c[1]) render(convexity = 4) select(c[0]); }
else select(part);
