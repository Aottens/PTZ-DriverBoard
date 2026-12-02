"""Builds the tilt stage (specs/modules/tilt.md) on the pan stage's flange, in the active, empty Fusion design.

Run inside Fusion: exec this file with HERE set to its folder, then call build(). It first builds the base and the
pan stage (mechanica/pan/build_pan.py) and then the tilt stage. The layout's numbers live in tilt_geom.py; what is
below are the details that hang on them. Sizes in mm.

Two frames. World: x east, y north, z up from the flange's face (W(z) is that height above the shell's rim).
Tilt: x, v (up from the tilt axis) and t (along the axis, from the outer bearing's outer face towards the camera).
Everything that is a profile along the tilt axis is drawn in the pan stage's own way, with t as its height, and then
moved onto the axis by one Move feature, so the pan stage's helpers (gt2, keyed_bore, shaft_grooves) are used as they
are and the shared user parameters stay live.

print_tilt_* are printed, koop_tilt_* are bought, ref_tilt_* are references. Loose copies stand at x = LOOSE_X.
"""
import math
import os
import sys
import types

import adsk.core
import adsk.fusion

sys.path.insert(0, HERE)  # noqa: F821 (set by the caller)
import importlib  # noqa: E402
import tilt_geom as tg  # noqa: E402

tg = importlib.reload(tg)   # Fusion keeps modules between runs: read the numbers as they are now


def _load(path, name):
    m = types.ModuleType(name)
    m.__dict__["HERE"] = os.path.dirname(path)
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), m.__dict__)
    return m


bp = _load(os.path.join(HERE, "..", "pan", "build_pan.py"), "build_pan")  # noqa: F821
Part, P, NEW, JOIN, CUT, VI, P3, cm, polar = bp.Part, bp.P, bp.NEW, bp.JOIN, bp.CUT, bp.VI, bp.P3, bp.cm, bp.polar
cyl, poly, polys, holes, box, arc, stadium, radial = bp.cyl, bp.poly, bp.polys, bp.holes, bp.box, bp.arc, bp.stadium, bp.radial

# name, mm, comment: added to the base's and the pan stage's user parameters (TLT-29). The comment's first word marks them as the tilt stage's
PARAMS = [
    ("yoke_spigot_d", 19.8, "Tilt: spigots of yoke and clamp mount in the 20 mm centring recesses"),
    ("collar_pocket_d", 38.4, "Tilt: pocket in the tilt pulleys for the shaft's 38 mm collar"),
    ("clamp_centre_hole_d", 10.0, "Tilt: hole in the clamp plate for the clamp's 3/8 inch-16 screw (TLT-38: try on the test piece)"),
    ("clamp_side_hole_d", 6.6, "Tilt: holes in the clamp plate for the clamp's two 1/4 inch-20 screws"),
    ("clamp_plate_d", 55.6, "Tilt: the clamp plate's boss, in the mount's pocket of 56 mm: a ring of 3 mm is left to the boss of 62"),
    ("magnet_pocket_d", 6.1, "Tilt: pocket in the cap for the 6 mm magnet"),
    ("key_hole_d", 4.0, "Tilt: holes for a 2 or 2.5 mm hex key"),
]
F, H = tg.RIM_TO_FLANGE, tg.H
LOOSE_X = 200.0
# --- the foot and the bay block ---
BOSS_D, FOOT_R = 62.8, 38.4                      # through the lid's hole of 66; the plate that covers that hole
UNDER = 3.6                                      # the underside outside the boss (TLT-01)
HEAD_TOP = tg.FOOT_HEAD
BLOCK_X, BLOCK_TOP = 45.0, 38.0                  # the bay block: wider than the foot, under the mount; its top is under the upper motor screws' key
BAY_X, BAY_Z = 42.6, (7.0, 35.6)                 # the bay's room: three pairs across, two high, above the ribs
RIB_X, RIB_TOP = (12.3, 18.7), 17.6              # two ribs through the bay: a key hole in each, to a lower motor screw
LID_SCREWS = [(s * 38.5, z) for s in (1, -1) for z in (11.5, 39.2)]   # the bay lid's four: two in the room's lower corners, two in ears above its roof
EAR = (33.0, 43.0)                               # those ears: from this x outwards, up to this height
FRONT_Y = tg.y_of(tg.COVER[1])                   # 33.9: the belt cover's outer face
Y_F = (tg.y_of(tg.WALL_I[1]), tg.y_of(tg.WALL_I[0]))   # the front wall at the bearing: 49.5 .. 57.5
Y_M = tg.y_of(tg.MOTOR_FACE)                     # 55.5: the motor's face
Y_CB = tg.ARM_BACK - tg.BOX_BACK                 # 94.3: the motor room's back
Y_WO = tg.y_of(tg.WALL_O[1])                     # 74: the outer wall's inner face
# --- the arm ---
BH, CHX = tg.BOX_HALF, tg.MOTOR_SQ / 2 + tg.MOTOR_LANE
OUT = [(-BH, Y_F[0]), (BH, Y_F[0]), (BH, tg.ARM_BACK - tg.BOX_CHAMFER), (BH - tg.BOX_CHAMFER, tg.ARM_BACK), (-BH + tg.BOX_CHAMFER, tg.ARM_BACK), (-BH, tg.ARM_BACK - tg.BOX_CHAMFER)]
ARM_TOP, WELL_Z = 148.0, 80.0                    # the bearing block's top; the outer wall is solid from here up, round the well
DUCT_X = (BH, BH + tg.DUCT[0], BH + tg.DUCT[0] + 2.4)   # the duct on the east wall: inner faces, outer face
DUCT_Z = (9.0, 23.0, 66.0)                       # its floor; the top of its run south to the bay; its top
DUCT_SLOT_Z = (56.0, 63.0)                       # the slot from the box into it
WIRE_X, WIRE_Z = (-13.0, 1.5), (84.0, 90.5)      # the sensor's wires: from the well's lower ear into the box
EAR_SCREWS = [(-8.0, 26.5), (8.0, -26.5)]        # sensor lid and seat: off the centre line, clear of the wires' way
SCREW_X = tg.MOTOR_SCREW_X
SLOT_V = (-tg.figures()["slot"][1], -tg.figures()["slot"][0])   # the motor's axis, from the tilt axis
C75, C625 = tg.centres(*tg.SETUPS["7.5:1"]), tg.centres(*tg.SETUPS["6.25:1"])
C_NOM = C75                                      # the motor is drawn here
# --- belt enclosure, in the tilt frame ---
ENC_BACK = 28.5                                  # its back plate outside the box: 4 mm
CAV_R, CAV_R2, ENC_R, ENC_R2 = 40.6, 8.6, tg.STOP_RIM_R[0], 11.0
RIM_ARC = (-36.0, 216.0)
POSTS = [-47.0, 227.0]                           # the cover's two upper screws, on the stop circle beyond the rim's ends
BUMP = [(11.0, SLOT_V[0] + SCREW_X - 5.6), (28.0, SLOT_V[0] + SCREW_X - 5.6), (28.0, SLOT_V[1] + SCREW_X + 7.6), (11.0, SLOT_V[1] + SCREW_X + 7.6)]   # round each upper motor screw's pocket
COVER_SCREWS = [polar(tg.STOP_PCD_R, a) for a in POSTS] + [(s * 24.5, 48.0 - H) for s in (1, -1)]   # and its two lower ones, in those bumps: four in all (TLT-31)
STOP_INSERTS = [90 - s * (tg.STOP_SETTINGS[0] + tg.STOP_TAB_HALF + tg.STOP_BLOCK_HALF - 7.5 + 15 * k) for s in (1, -1) for k in range(6)]
STOP_AT = [90 - s * (90 + tg.STOP_TAB_HALF + tg.STOP_BLOCK_HALF) for s in (1, -1)]   # the blocks, drawn at +-90 degrees
# --- mount, clamp plate, clamp ---
MOUNT_HALF = (46.0, 36.0)                        # the mount's plate, across the lens and up: symmetric, so it serves both hands
LOBE = (20.0, 53.0)                              # its lower lobe, for the cable clamp: half width, how far below the axis
CARRIER = [(s * 41.0, v) for s in (1, -1) for v in (-30.0, -10.0, 10.0, 30.0)]   # TLT-25: four M3 at 20 mm pitch on either side; the lens side is used
CLAMP_SCREWS = [(-16.0, -45.0), (16.0, -45.0)]
GROOVE_X, GROOVE = 7.0, (6.0, 2.0)               # two grooves in lobe and bar: a cable of 5 mm is pinched 1 mm, one of 8 lies on the edges
SIX = [polar(tg.YOKE_R, a) for a in tg.YOKE_ANGLES]
CORNERS = [(sx * tg.PLATE_SCREW, sv * tg.PLATE_SCREW) for sx in (1, -1) for sv in (1, -1)]
SIDE = [(-tg.CLAMP_SIDE[1], tg.CLAMP_SIDE[0]), (-tg.CLAMP_SIDE[1], -tg.CLAMP_SIDE[0])]   # the clamp's two 1/4" holes, as drawn: jaws upright,
#   the pair along the 68 mm side and on the lens side of the centre. ASSUMED: which way the pair lies in the real clamp shows on the test piece
PLATE_BACK = tg.MOUNT[1] - tg.PLATE_BOSS         # 50.6: the pocket's floor in the mount; the six screws' heads are flush in it

def W(z):
    """A height above the flange's face, as bp's helpers take it: above the shell's rim."""
    return F + z


def discs(part, pts, d, z, h, op):
    sk = part.sketch(bp.Z(z))
    for x, y in pts:
        part.circle(sk, x, y, d)
    return part.extrude(sk, h, op)


def tool(part, fn, *a):
    """A cutting body of its own in the part's component; the part's body stays what it was."""
    keep = part.body
    f = fn(part, *a, NEW)
    part.body = keep
    return [f.bodies.item(i) for i in range(f.bodies.count)]


def m_tilt():
    """Tilt frame (x, v, rim_z + t) to world: a quarter turn about x, then onto the axis."""
    m = adsk.core.Matrix3D.create()
    m.setToRotation(math.pi / 2, adsk.core.Vector3D.create(1, 0, 0), P3.create(0, 0, 0))
    m.translation = adsk.core.Vector3D.create(0, cm(tg.Y_T0 + P["rim_z"]), cm(P["rim_z"] + F + H))
    return m


def move(part, bodies, m=None):
    col = adsk.core.ObjectCollection.create()
    for b in bodies:
        col.add(b)
    mf = part.comp.features.moveFeatures
    inp = mf.createInput2(col)
    inp.defineAsFreeMove(m or m_tilt())
    mf.add(inp)


def combine(part, target, tools, op):
    col = adsk.core.ObjectCollection.create()
    for b in tools:
        col.add(b)
    cf = part.comp.features.combineFeatures
    inp = cf.createInput(target, col)
    inp.operation = op
    cf.add(inp)


def chamfer(part, size, want, count=None):
    """Chamfers the circular edges for which want(radius, x, y, z) holds; world mm, z above the flange's face."""
    edges = adsk.core.ObjectCollection.create()
    for e in part.body.edges:
        g = e.geometry
        if g.curveType == adsk.core.Curve3DTypes.Circle3DCurveType and want(g.radius * 10, g.center.x * 10, g.center.y * 10, g.center.z * 10 - P["rim_z"] - F):
            edges.add(e)
    assert edges.count and (count is None or edges.count == count), f"{part.comp.name}: {edges.count} edges to chamfer"
    ch = part.comp.features.chamferFeatures.createInput2()
    ch.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, VI.createByString(f"{size} mm"), False)
    part.comp.features.chamferFeatures.add(ch)


def countersink(part, y, n):
    """Turns the M3 holes that end in the face at world y into seats for DIN 7991 heads."""
    chamfer(part, 1.3, lambda r, cx, cy, cz: abs(r - P["m3_clear_d"] / 2) < 1e-3 and abs(cy - y) < 1e-3, n)


def x_holes(part, pts, d, x0, length):
    """Round holes along x from the plane x = x0, `length` deep (signed); pts are world (y, z above the flange)."""
    pi = part.comp.constructionPlanes.createInput()
    pi.setByOffset(part.comp.yZConstructionPlane, VI.createByString(f"{x0} mm"))
    plane = part.comp.constructionPlanes.add(pi)
    sk = part.comp.sketches.add(plane)
    for y, z in pts:
        c = sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(P3.create(cm(x0), cm(y), cm(P["rim_z"] + F + z))), cm(bp.bb.val(d) / 2))
        c.centerSketchPoint.isFixed = True
        sk.sketchDimensions.addDiameterDimension(c, P3.create(0, 0, 0)).parameter.expression = bp.bb.ex(d)
    profs = adsk.core.ObjectCollection.create()
    for p in sk.profiles:
        profs.add(p)
    ext = part.comp.features.extrudeFeatures
    inp = ext.createInput(profs, CUT)
    inp.setDistanceExtent(False, VI.createByString(f"{length * (1 if plane.geometry.normal.x > 0 else -1)} mm"))
    inp.participantBodies = [part.body]
    ext.add(inp)


def hull(c1, r1, c2, r2, n=40):
    """The outline of a belt round two pulleys (as in bp.refs)."""
    d = math.hypot(c2[0] - c1[0], c2[1] - c1[1])
    base, t = math.atan2(c2[1] - c1[1], c2[0] - c1[0]), math.acos((r1 - r2) / d)
    return [(c1[0] + r1 * math.cos(base + t + (2 * math.pi - 2 * t) * i / n), c1[1] + r1 * math.sin(base + t + (2 * math.pi - 2 * t) * i / n)) for i in range(n + 1)] + \
           [(c2[0] + r2 * math.cos(base - t + 2 * t * i / n), c2[1] + r2 * math.sin(base - t + 2 * t * i / n)) for i in range(n + 1)]


def stadium_x(x0, x1, y, d, n=10):
    return [(py, px) for px, py in stadium(y, x0, x1, d, n)]


def both(shape):
    return [shape, [(-x, y) for x, y in reversed(shape)]]


def slots(d, grow=0.0):
    """The four motor screws over the motor's travel, in the tilt frame."""
    return [stadium(sx, SLOT_V[0] + sy - grow, SLOT_V[1] + sy + grow, d) for sx in (-SCREW_X, SCREW_X) for sy in (-SCREW_X, SCREW_X)]


def build_yoke(root):
    """Foot, bay block and arm in one piece. The arm is a box round the motor, closed all round and open only at its
    lower end (TLT-37). Printed back face down."""
    y = Part(root, "print_tilt_yoke")
    t_wi, t_wo, enc = tg.WALL_I, tg.WALL_O, (tg.WALL_I[1], tg.COVER[0])
    by0, by1, by2 = tg.BAY_Y
    # --- world frame, added ---
    cyl(y, 0, 0, BOSS_D, W(0), UNDER, NEW)                                              # the boss on the flange, through the lid's hole
    cyl(y, 0, 0, "yoke_spigot_d", W(-1.0), 1.0, JOIN)                                   # into the flange's recess (TLT-01)
    plate = [(FOOT_R * math.cos(math.radians(a)), FOOT_R * math.sin(math.radians(a))) for a in range(180, 361, 6)] + [(FOOT_R, by1), (-FOOT_R, by1)]
    poly(y, plate, W(UNDER), tg.FOOT_TOP - UNDER, JOIN)                                 # the foot under the camera's swing
    poly(y, box(-BLOCK_X, by1, BLOCK_X, Y_F[0]), W(UNDER), BLOCK_TOP - UNDER, JOIN)     # the bay block: from 3 mm beyond the swing to the arm
    polys(y, [box(EAR[0], by1, BLOCK_X, by1 + 10.0), box(-BLOCK_X, by1, -EAR[0], by1 + 10.0)], W(BLOCK_TOP), EAR[1] - BLOCK_TOP, JOIN)   # an ear for each upper lid screw
    hx = tg.HOOD_HALF + tg.HOOD_WALL
    poly(y, box(-hx, tg.y_of(tg.HOOD_T[1]), hx, FRONT_Y + 1.6), W(BLOCK_TOP), tg.HOOD_TOP - BLOCK_TOP, JOIN)   # the hood's roof, over the motor pulley's hub
    poly(y, OUT, W(UNDER), ARM_TOP - UNDER, JOIN)                                       # the arm, solid for now
    dy = (tg.DUCT_Y[0] - 2.4, tg.DUCT_Y[1] + 2.4)
    poly(y, box(DUCT_X[0], Y_F[0], DUCT_X[2], dy[1]), W(tg.BOX_Z[0]), DUCT_Z[1] + 2.4 - tg.BOX_Z[0], JOIN)    # the duct's run south, along the arm's east wall
    polys(y, [box(DUCT_X[0], dy[0], DUCT_X[2], dy[1]), [(DUCT_X[0], dy[1]), (DUCT_X[2], dy[1]), (DUCT_X[0], dy[1] + DUCT_X[2] - DUCT_X[0])]],
          W(tg.BOX_Z[0]), DUCT_Z[2] + 2.4 - tg.BOX_Z[0], JOIN)                          # the duct up the east wall, on a 45 degree wedge for the print
    for x0 in (-8.0, 18.0):                                                            # two arches on the block: the 16 wires west, the camera's cables east
        polys(y, [box(x0, by1 + 1.0, x0 + 2.4, by1 + 6.0), box(x0 + 7.6, by1 + 1.0, x0 + 10.0, by1 + 6.0)], W(BLOCK_TOP), 7.1, JOIN)
        poly(y, box(x0, by1 + 1.0, x0 + 10.0, by1 + 6.0), W(BLOCK_TOP + 5.5), 1.6, JOIN)
    main = y.body

    # --- tilt frame, added: the back of the belt enclosure outside the box, its walls, the stop rim ---
    y.body = None
    poly(y, hull((0, 0), ENC_R, (0, SLOT_V[0]), ENC_R2), ENC_BACK, enc[1] - ENC_BACK, NEW)
    rim = [(0.0, 0.0)] + [polar(tg.STOP_RIM_R[1], RIM_ARC[0] + (RIM_ARC[1] - RIM_ARC[0]) * i / 48) for i in range(49)]
    poly(y, rim, ENC_BACK, tg.STOP_RIM_T[1] - ENC_BACK, JOIN)
    post = arc(44.0, tg.STOP_RIM_R[1], POSTS[0] - 4.5, RIM_ARC[0], 6)                   # for each of the cover's upper screws
    polys(y, both(BUMP) + both(post), ENC_BACK, enc[1] - ENC_BACK, JOIN)
    added = y.body
    y.body = main

    # --- tilt frame, cut away ---
    cut = []
    cut += tool(y, cyl, 0, 0, "42 mm + bearing_fit", t_wo[0], tg.BEARING_O[1] - t_wo[0])              # the well: outer bearing, cap, sensor, from outside
    cut += tool(y, cyl, 0, 0, 39.0, tg.BEARING_O[1], tg.BEARING_I[0] - tg.BEARING_O[1])               # a ledge of 1 mm behind each bearing; closed all round (review K6)
    cut += tool(y, cyl, 0, 0, "42 mm + bearing_fit", tg.BEARING_I[0], tg.BEARING_I[1] - tg.BEARING_I[0])   # the inner bearing, from the camera side
    cut += tool(y, poly, hull((0, 0), CAV_R, (0, SLOT_V[0]), CAV_R2), enc[0], enc[1] - enc[0])       # belt and pulleys, 1.5 mm clear
    wall = tg.MOTOR_FACE + tg.MOTOR_WALL                                                              # 29.5: where the motor screws' heads sit
    up = [stadium(sx, SLOT_V[0] + SCREW_X, SLOT_V[1] + SCREW_X, P["m3_clear_d"]) for sx in (-SCREW_X, SCREW_X)]
    cut += tool(y, polys, up, tg.MOTOR_FACE, tg.MOTOR_WALL)                                           # the upper motor screws: slots in the wall
    pocket = box(SCREW_X - 3.2, SLOT_V[0] + SCREW_X - 3.2, SCREW_X + 3.2, SLOT_V[1] + SCREW_X + 3.2)   # their heads, and the key through the enclosure
    cut += tool(y, polys, both(pocket), wall, enc[1] - wall)
    low = SLOT_V[1] - SCREW_X                                                                          # the lower screws ride up T-slots that are open below:
    cut += tool(y, polys, both(box(SCREW_X - 1.7, UNDER - H, SCREW_X + 1.7, low + 1.7)), tg.MOTOR_FACE, tg.MOTOR_WALL)   # they are in the motor before it goes in
    cut += tool(y, polys, both(box(SCREW_X - 3.2, UNDER - H, SCREW_X + 3.2, low + 3.2)), wall, t_wi[1] - wall)
    key = both(box(SCREW_X - 2.0, SLOT_V[0] - SCREW_X - 2.1, SCREW_X + 2.0, low + 2.1))               # and a key reaches each from the camera's side,
    cut += tool(y, polys, key, t_wi[1], tg.y_of(by1) - t_wi[1])                                       # through the block and a rib in the bay
    v0, v1 = BAY_Z[0] - H, BAY_Z[1] - H                                                               # the bay's room, round the two ribs and the lower lid screws' corners
    room = [(-34.5, v0), (-RIB_X[1], v0), (-RIB_X[1], RIB_TOP - H), (-RIB_X[0], RIB_TOP - H), (-RIB_X[0], v0), (RIB_X[0], v0), (RIB_X[0], RIB_TOP - H), (RIB_X[1], RIB_TOP - H),
            (RIB_X[1], v0), (34.5, v0), (34.5, 16.0 - H), (BAY_X, 16.0 - H), (BAY_X, v1), (-BAY_X, v1), (-BAY_X, 16.0 - H), (-34.5, 16.0 - H)]
    cut += tool(y, poly, room, tg.y_of(by2), by2 - by1)
    cut += tool(y, discs, [(x, z - H) for x, z in LID_SCREWS], "insert_hole_d", tg.y_of(by1), "-insert_depth")
    cut += tool(y, poly, box(-13.2, -31.2, 13.2, 31.2), t_wo[0], tg.LID[0] + 4.6 - t_wo[0])           # the sensor seat's ears and the lid, sunk
    cut += tool(y, discs, EAR_SCREWS, "insert_hole_d", tg.LID[0] + 4.6, "insert_depth")
    cut += tool(y, discs, [polar(tg.STOP_PCD_R, a) for a in STOP_INSERTS], "insert_hole_d", tg.STOP_RIM_T[1], "-insert_depth")
    cut += tool(y, discs, COVER_SCREWS, "insert_hole_d", enc[1], "-insert_depth")
    move(y, [added] + cut)
    combine(y, main, [added], JOIN)
    combine(y, y.comp.bRepBodies.item(0), cut, CUT)
    y.body = y.comp.bRepBodies.item(0)

    # --- world frame, cut away ---
    cyl(y, 0, 0, "cable_bore_d", W(-1.0), tg.FOOT_TOP + 1.0, CUT)
    bp.chamfer_bore(y, [W(-1.0), W(tg.FOOT_TOP)])                                       # the bore's mouth, both ends (TLT-04)
    poly(y, box(-CHX, Y_M, CHX, Y_CB), W(UNDER), tg.MOTOR_ROOF - UNDER, CUT)            # the motor's room, open below: the motor goes in from there
    poly(y, box(-CHX, Y_F[1], CHX, Y_CB), W(tg.MOTOR_ROOF), WELL_Z - tg.MOTOR_ROOF, CUT)   # above it the box is empty
    poly(y, box(-CHX, Y_F[1], CHX, Y_WO), W(WELL_Z), tg.BOX_Z[1] - WELL_Z, CUT)
    poly(y, box(-BLOCK_X, 78.0, BLOCK_X, tg.ARM_BACK + 0.1), W(UNDER), tg.BOX_Z[0] - UNDER, CUT)   # outside Ø165 nothing below 8 mm (TLT-07)
    top = SLOT_V[1] + H                                                                 # the motor's axis at its highest
    poly(y, box(-tg.SLIT_W / 2, Y_F[0], tg.SLIT_W / 2, Y_M), W(UNDER), top + tg.SLIT_W / 2 - UNDER, CUT)   # the slit for its shaft
    poly(y, box(-11.5, Y_M - 2.2, 11.5, Y_M), W(UNDER), top + 11.5 - UNDER, CUT)        # and a recess for the boss on its face
    poly(y, box(-tg.HOOD_HALF, tg.y_of(tg.HOOD_T[0]), tg.HOOD_HALF, Y_F[0]), W(UNDER), tg.HOOD_TOP - 2.6 - UNDER, CUT)   # the hood's inside: pulley, hub and shaft tip
    screws = SIX
    holes(y, screws, "m3_clear_d", W(-1.0), HEAD_TOP + 1.0)
    holes(y, screws, 6.5, W(tg.FOOT_TOP), -(tg.FOOT_TOP - HEAD_TOP))
    chamfer(y, 1.45, lambda r, cx, cy, cz: abs(r - P["m3_clear_d"] / 2) < 1e-3 and abs(cz - HEAD_TOP) < 1e-3, 6)   # DIN 7991 seats
    holes(y, [p for p in screws if p[1] > by1], 6.5, W(tg.FOOT_TOP), EAR[1] - tg.FOOT_TOP)   # the two under the bay: a key comes down through roof and rib
    # the cables: wide and low from the bore to the bay block, then between the two north screws up into the bay (TLT-39)
    poly(y, box(-tg.CHANNEL[0] / 2, 0.0, tg.CHANNEL[0] / 2, by1), W(0), tg.CHANNEL[1], CUT)
    poly(y, box(-tg.CHANNEL_N[0] / 2, by1 - 0.01, tg.CHANNEL_N[0] / 2, by2 - 2.0), W(0), BAY_Z[0] + 0.01, CUT)
    poly(y, box(-32.0, by1 + 1.7, -18.0, by1 + 8.2), W(BAY_Z[1] - 0.01), BLOCK_TOP - BAY_Z[1] + 0.02, CUT)   # the 16 wires leave through the bay's roof, west (TLT-25)
    # the motor's and the sensor's cables: out of the box through a slot, down the duct, south to the bay
    poly(y, box(DUCT_X[0], tg.DUCT_Y[0], DUCT_X[1], tg.DUCT_Y[1]), W(DUCT_Z[0]), DUCT_Z[2] - DUCT_Z[0], CUT)
    poly(y, box(DUCT_X[0], by2 - 0.01, DUCT_X[1], tg.DUCT_Y[1]), W(DUCT_Z[0]), DUCT_Z[1] - DUCT_Z[0], CUT)
    poly(y, box(CHX - 0.01, tg.DUCT_Y[0], DUCT_X[0] + 0.01, tg.DUCT_Y[1]), W(DUCT_SLOT_Z[0]), DUCT_SLOT_Z[1] - DUCT_SLOT_Z[0], CUT)
    poly(y, box(WIRE_X[0], Y_WO - 0.01, WIRE_X[1], tg.y_of(tg.LID[0] + 4.6) + 0.01), W(WIRE_Z[0]), WIRE_Z[1] - WIRE_Z[0], CUT)   # the sensor's wires, from the well into the box (review K3)
    poly(y, [(-3.0, -FOOT_R + 2.0), (3.0, -FOOT_R + 2.0), (0.0, -FOOT_R + 8.0)], W(tg.FOOT_TOP), -0.4, CUT)   # an arrow in the foot's south edge and one on the block: either lines
    poly(y, [(27.0, by1 + 12.0), (33.0, by1 + 12.0), (30.0, by1 + 18.0)], W(BLOCK_TOP), -0.4, CUT)              # up with the arrow in the pan cover (TLT-05)
    return y


def build_axis(root):
    """What sits on the tilt axis: shaft, cap, spacer, pulleys, the sensor's seat, shim and lid, the covers, the stop blocks."""
    s = Part(root, "print_tilt_shaft")                                        # the pan shaft without flange and teeth
    j0, j1, face = tg.BEARING_O[0] + 1.0, tg.FACE - tg.COLLAR_T, tg.FACE     # 1 mm short of the cap, as on the pan stage
    cyl(s, 0, 0, "shaft_d", j0, j1 - j0, NEW)
    cyl(s, 0, 0, tg.COLLAR_D, j1, tg.COLLAR_T, JOIN)                          # 0.1 mm proud of the pulley's face: the mount seats on it, the pulley is clamped under it
    bp.shaft_grooves(s, 0, 0, j0, j1 - j0)
    cyl(s, 0, 0, "cable_bore_d", j0, face - j0, CUT)
    cyl(s, 0, 0, tg.CENTRE_D, face, -tg.CENTRE_H, CUT)                        # the mount's centring, as the pan flange's (TLT-17)
    ties = [polar(tg.TIE_R, a) for a in tg.TIES]
    holes(s, ties, "m3_clear_d", j0, face - j0)
    holes(s, ties, 5.8, face, -tg.TIE_SINK)                                   # the heads' seats: inside the collar, not in the journal's wall
    move(s, [s.body])
    chamfer(s, (tg.CENTRE_D - P["cable_bore_d"]) / 2 - 0.1, lambda r, x, y, z: abs(r - P["cable_bore_d"] / 2) < 1e-3 and abs(y - tg.y_of(face - tg.CENTRE_H)) < 1e-3, 1)   # a 45 degree roof: prints collar down

    c = Part(root, "print_tilt_cap")                                          # the pan cap, closed, with the magnet in its middle (TLT-18)
    cyl(c, 0, 0, 34.0, tg.CAP[0], tg.CAP[1] - tg.CAP[0], NEW)
    cyl(c, 0, 0, tg.RING_D, tg.CAP[1], -tg.CAP[1], JOIN)                      # a lip on the inner ring only
    cyl(c, 0, 0, "cable_bore_d - 0.2 mm", 0.0, 3.0, JOIN)                     # a spigot in the shaft's bore: centres the magnet (TLT-19)
    holes(c, ties, "m3_clear_d", tg.CAP[0], -tg.CAP[0])
    r = (5.5 + 2 * P["fit_clr"]) / math.sqrt(3)
    polys(c, [[(x + r * math.cos(math.radians(a + 30 + 60 * k)), y + r * math.sin(math.radians(a + 30 + 60 * k))) for k in range(6)] for a, (x, y) in zip(tg.TIES, ties)], tg.CAP[0], 2.6, CUT)
    cyl(c, 0, 0, "magnet_pocket_d", tg.MAGNET[0], tg.MAGNET[1] - tg.MAGNET[0] + 0.1, CUT)
    move(c, [c.body])

    sp = Part(root, "print_tilt_spacer")
    cyl(sp, 0, 0, tg.RING_D, tg.SPACER[0], tg.SPACER[1] - tg.SPACER[0], NEW)
    bp.keyed_bore(sp, 0, 0, tg.SPACER[0], tg.SPACER[1] - tg.SPACER[0])
    move(sp, [sp.body])

    for teeth, cx in ((120, 0.0), (100, LOOSE_X)):                            # the pan pulleys, plus the collar's pocket and the mount's inserts
        p = Part(root, f"print_tilt_pulley_{teeth}T")
        poly(p, bp.gt2(teeth, cx), tg.PULLEY[0], tg.PULLEY[1] - tg.PULLEY[0], NEW)
        bp.keyed_bore(p, cx, 0, tg.PULLEY[0], j1 - tg.PULLEY[0])
        cyl(p, cx, 0, "collar_pocket_d", j1, tg.PULLEY[1] - j1, CUT)
        holes(p, [(cx + x, y) for x, y in SIX], "insert_hole_d", tg.PULLEY[1], "-insert_depth")
        move(p, [p.body])

    lid_t = tg.LID
    floor = tg.BOARD_T[1] + tg.CHIP_H                                         # the seat ends 0.5 mm from the cap
    seat = Part(root, "print_tilt_sensor_seat")                               # a plug in the well, keyed by two ears; placeholder until the board is chosen
    cyl(seat, 0, 0, 41.8, lid_t[1], floor - lid_t[1], NEW)
    poly(seat, box(-13.0, -30.8, 13.0, 30.8), lid_t[1], 3.0, JOIN)
    cyl(seat, 0, 0, 41.8, floor, -0.2 - floor, JOIN)                          # a rim to the bearing's outer ring
    cyl(seat, 0, 0, 38.6, floor, -0.2 - floor, CUT)
    depth = tg.BOARD_T[1] - lid_t[1]                                          # board 1.6 and seven shims of 0.5, with 0.15 to spare
    poly(seat, box(-11.7, -11.7, 11.7, 11.7), lid_t[1], depth, CUT)           # the board, chip inwards; shims under it open the gap, the rest lie over it
    cyl(seat, 0, 0, 10.0, tg.BOARD_T[1], tg.CHIP_H, CUT)
    poly(seat, box(WIRE_X[0] + 0.2, -30.8, WIRE_X[1] - 0.2, -11.7), lid_t[1], 3.0, CUT)   # the wires' way out: through the lower ear to the tunnel in the arm (review K3)
    holes(seat, EAR_SCREWS, "m3_clear_d", lid_t[1], 3.0)
    move(seat, [seat.body])

    sh = Part(root, "print_tilt_sensor_shim")                                 # print seven: a frame round the chip, 0.5 mm (review K15)
    poly(sh, box(LOOSE_X - 11.5, -11.5, LOOSE_X + 11.5, 11.5), lid_t[1], tg.SHIM, NEW)
    poly(sh, box(LOOSE_X - 8.0, -8.0, LOOSE_X + 8.0, 8.0), lid_t[1], tg.SHIM, CUT)
    move(sh, [sh.body])

    lid = Part(root, "print_tilt_lid")
    poly(lid, box(-13.0, -30.8, 13.0, 30.8), lid_t[0], lid_t[1] - lid_t[0], NEW)
    holes(lid, EAR_SCREWS, "m3_clear_d", lid_t[0], lid_t[1] - lid_t[0])
    move(lid, [lid.body])
    countersink(lid, tg.y_of(lid_t[0]), 2)

    by0, by1, by2 = tg.BAY_Y
    bay = Part(root, "print_tilt_bay_lid")                                    # closes the bay towards the camera's side: four screws
    t0, th = tg.y_of(by1), by1 - by0
    out = [(-BLOCK_X, tg.FOOT_TOP + 0.2 - H), (BLOCK_X, tg.FOOT_TOP + 0.2 - H), (BLOCK_X, EAR[1] - H), (EAR[0], EAR[1] - H), (EAR[0], BLOCK_TOP - H), (-EAR[0], BLOCK_TOP - H), (-EAR[0], EAR[1] - H), (-BLOCK_X, EAR[1] - H)]
    poly(bay, out, t0, th, NEW)
    low = SLOT_V[1] - SCREW_X
    polys(bay, both(box(SCREW_X - 2.0, SLOT_V[0] - SCREW_X - 2.1, SCREW_X + 2.0, low + 2.1)), t0, th, CUT)   # the key to the lower motor screws goes through it
    holes(bay, [(x, z - H) for x, z in LID_SCREWS], "m3_clear_d", t0, th)
    move(bay, [bay.body])
    countersink(bay, by0, 4)

    cov = Part(root, "print_tilt_belt_cover")                                 # flat; four countersunk screws (TLT-31)
    t0, th = tg.COVER[0], tg.COVER[1] - tg.COVER[0]
    ear = arc(44.0, tg.STOP_RIM_R[1] - 0.2, POSTS[0] - 4.0, RIM_ARC[0] - 1.0, 6)
    polys(cov, [hull((0, 0), ENC_R - 0.2, (0, SLOT_V[0]), ENC_R2 - 0.2)] + both(BUMP) + both(ear), t0, th, NEW)
    cyl(cov, 0, 0, bp.COVER_HOLE_D, t0, th, CUT)                              # round the mount's boss
    hx = tg.HOOD_HALF + tg.HOOD_WALL + 0.3                                    # it ends on the block's top and stands over the hood
    polys(cov, [box(-60.0, -H, 60.0, BLOCK_TOP + 0.3 - H), box(-hx, -H, hx, tg.HOOD_TOP + 0.3 - H)], t0, th, CUT)
    polys(cov, [box(sx - 2.2, BLOCK_TOP - H, sx + 2.2, SLOT_V[1] + SCREW_X + 2.2) for sx in (-SCREW_X, SCREW_X)], t0, th, CUT)   # the key to the upper motor screws: the cover stays on
    holes(cov, COVER_SCREWS, "m3_clear_d", t0, th)
    move(cov, [cov.body])
    countersink(cov, FRONT_Y, 4)

    for i, a in enumerate(STOP_AT):                                           # two blocks on the rim's face, each on two screws (TLT-08)
        b = Part(root, f"print_tilt_stop_block_{i + 1}")
        t0, th = tg.STOP_BLOCK_T[0], tg.STOP_BLOCK_T[1] - tg.STOP_BLOCK_T[0]
        poly(b, arc(tg.STOP_RIM_R[0] + 1.2, tg.STOP_RIM_R[1], a - tg.STOP_BLOCK_HALF, a + tg.STOP_BLOCK_HALF, 8), t0, th, NEW)
        pts = [polar(tg.STOP_PCD_R, a - 7.5), polar(tg.STOP_PCD_R, a + 7.5)]
        holes(b, pts, "m3_clear_d", t0, th)
        holes(b, pts, 6.2, t0 + th, -3.6)                                     # M3 x 12: 6.5 mm of block under the head, 5.5 in the insert
        move(b, [b.body])


def build_mount(root):
    """The clamp's mount on the pulley's face, the clamp plate on it and the cable clamp's bar, at tilt 0 (TLT-21, TLT-38)."""
    m = Part(root, "print_tilt_clamp_mount")                                  # symmetric in x: the same part for either hand
    t0, t1, face = tg.MOUNT[0], tg.MOUNT[1], tg.FACE
    mx, mv = MOUNT_HALF
    half = tg.STOP_TAB_HALF
    poly(m, box(-mx, -mv, mx, mv), t0, t1 - t0, NEW)
    polys(m, [arc(mv - 2.0, tg.STOP_RIM_R[1], 90 - half, 90 + half, 4), box(-LOBE[0], -LOBE[1], LOBE[0], -mv + 0.01)], t0, t1 - t0, JOIN)   # the finger's root above, the cable clamp's lobe below
    back = tg.STOP_RIM_T[1] + tg.STOP_TAB_GAP
    poly(m, arc(tg.STOP_TAB_R + 0.05, tg.STOP_RIM_R[1], 90 - half, 90 + half, 12), back, t0 - back, JOIN)   # the stop finger, back over the rim to the blocks (TLT-08)
    cyl(m, 0, 0, tg.MOUNT_BOSS_D, face, t0 - face, JOIN)                      # the boss, through the cover's hole onto the shaft's collar
    cyl(m, 0, 0, "yoke_spigot_d", face - 1.0, 1.0, JOIN)
    cyl(m, 0, 0, "clamp_plate_d + 0.4 mm", t1, -tg.PLATE_BOSS, CUT)           # the clamp plate's boss sits in here, centred
    holes(m, SIX, "m3_clear_d", face, PLATE_BACK - face)                      # M3 x 10 DIN 7991, flush in the pocket's floor: 5.6 mm of mount, 4.4 in the insert
    holes(m, [polar(tg.TIE_R, a) for a in tg.TIES], "key_hole_d", face - 1.0, PLATE_BACK - face + 1.0)   # a 2.5 mm key to the tie screws: preload with the mount on (TLT-16)
    holes(m, CORNERS + CARRIER + CLAMP_SCREWS, "insert_hole_d", t0, t1 - t0)   # inserts pressed in from the front, through the plate
    polys(m, [box(s * GROOVE_X - GROOVE[0] / 2, -LOBE[1], s * GROOVE_X + GROOVE[0] / 2, -mv - 1.0) for s in (1, -1)], t1, -GROOVE[1], CUT)   # the cable clamp's grooves (TLT-36)
    move(m, [m.body])
    countersink(m, tg.y_of(PLATE_BACK), 6)

    p = Part(root, "print_tilt_clamp_plate")                                  # takes the clamp's own threads from behind; goes on a quarter turn round as well (A10)
    hs = tg.PLATE_SQ / 2
    cyl(p, 0, 0, "clamp_plate_d", PLATE_BACK, tg.PLATE_BOSS, NEW)
    poly(p, box(-hs, -hs, hs, hs), t1, tg.PLATE_FLANGE, JOIN)
    th = tg.PLATE_BOSS + tg.PLATE_FLANGE
    holes(p, [(0.0, 0.0)], "clamp_centre_hole_d", PLATE_BACK, th)
    holes(p, [(0.0, 0.0)], 17.5, PLATE_BACK, 5.2)                             # the 3/8" screw's head, from behind
    holes(p, SIDE, "clamp_side_hole_d", PLATE_BACK, th)
    holes(p, SIDE, 11.6, PLATE_BACK, 3.6)                                     # the 1/4" screws' heads
    holes(p, CORNERS, "m3_clear_d", t1, tg.PLATE_FLANGE)
    move(p, [p.body])

    k = Part(root, "print_tilt_cable_clamp")                                  # a bar over the lobe's grooves, drawn over a cable of 6 mm
    k0 = t1 + 6.0 - 2 * GROOVE[1]
    poly(k, box(-LOBE[0], -LOBE[1] + 1.0, LOBE[0], -mv - 1.0), k0, 6.0, NEW)
    polys(k, [box(s * GROOVE_X - GROOVE[0] / 2, -LOBE[1], s * GROOVE_X + GROOVE[0] / 2, -mv) for s in (1, -1)], k0, GROOVE[1], CUT)
    holes(k, CLAMP_SCREWS, "m3_clear_d", k0, 6.0)
    move(k, [k.body])

    ft = Part(root, "print_tilt_fit_clamp")                                   # TLT-38: the clamp's hole pattern on a slip of 4 mm, to try on the real clamp first
    poly(ft, box(LOOSE_X - 25.0, -34.0, LOOSE_X + 25.0, 34.0), t1, 4.0, NEW)
    holes(ft, [(LOOSE_X, 0.0)], "clamp_centre_hole_d", t1, 4.0)
    holes(ft, [(LOOSE_X + x, v) for x, v in SIDE], "clamp_side_hole_d", t1, 4.0)
    move(ft, [ft.body])


def refs(root):
    """Bought parts and references, as plain solids. Screws are drawn 0.4 mm thinner than their holes, inserts likewise."""
    tb = adsk.fusion.TemporaryBRepManager.get()
    UNION, DIFF = adsk.fusion.BooleanTypes.UnionBooleanType, adsk.fusion.BooleanTypes.DifferenceBooleanType
    V3 = adsk.core.Vector3D
    z0 = P["rim_z"] + F

    def wp(x, y, z):
        return P3.create(cm(x), cm(y), cm(z0 + z))

    def tp(x, v, t):
        return wp(x, tg.y_of(t), H + v)

    def rod(a, b, d, d2=None, bore=0.0):
        body = tb.createCylinderOrCone(a, cm(d / 2), b, cm((d if d2 is None else d2) / 2))
        if bore:
            tb.booleanOperation(body, tb.createCylinderOrCone(a, cm(bore / 2), b, cm(bore / 2)), DIFF)
        return body

    def brick(x0, y0, z0_, x1, y1, z1):
        c = wp((x0 + x1) / 2, (y0 + y1) / 2, (z0_ + z1) / 2)
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, V3.create(1, 0, 0), V3.create(0, 1, 0), cm(abs(x1 - x0)), cm(abs(y1 - y0)), cm(abs(z1 - z0_))))

    def slab(c, along, across, size):
        """A box about the point c: size[0] along `along`, size[1] along `across`, size[2] along their normal."""
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(wp(*c), V3.create(*along), V3.create(*across), cm(size[0]), cm(size[1]), cm(size[2])))

    def join(*bodies):
        for b in bodies[1:]:
            tb.booleanOperation(bodies[0], b, UNION)
        return bodies[0]

    def tube(pts, d):
        """A cable: cylinders from point to point with a ball at each."""
        return join(*[tb.createSphere(wp(*p), cm(d / 2)) for p in pts], *[rod(wp(*a), wp(*b), d) for a, b in zip(pts, pts[1:])])

    def t_screw(x, v, seat, length, head=3.0, head_d=5.4):
        """Along the tilt axis, head towards the camera, its seat at t = seat."""
        return join(rod(tp(x, v, seat - length), tp(x, v, seat), 3.0), rod(tp(x, v, seat), tp(x, v, seat + head), head_d))

    def t_flat(x, v, face, length):
        """A DIN 7991 screw along the tilt axis, its head flush in the face at t = face. face > 0 looks at the camera."""
        s = 1 if face > 0 else -1
        return join(rod(tp(x, v, face - s * length), tp(x, v, face - s * 1.25), 3.0), rod(tp(x, v, face - s * 1.25), tp(x, v, face), 3.0, 5.5))

    def t_insert(x, v, face, s):
        return rod(tp(x, v, face), tp(x, v, face + s * 5.7), P["insert_hole_d"] - 0.1, bore=3.1)

    def add(name, bodies, hide=()):
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = name
        bf = occ.component.features.baseFeatures.add()
        bf.startEdit()
        for label, b in bodies:
            occ.component.bRepBodies.add(b, bf).name = label
        bf.finishEdit()
        for i in hide:
            occ.component.bRepBodies.item(i).isLightBulbOn = False
        return occ

    add("koop_tilt_6806_2RS", [("outer", rod(tp(0, 0, tg.BEARING_O[0]), tp(0, 0, tg.BEARING_O[1]), 42.0, bore=30.0)), ("inner", rod(tp(0, 0, tg.BEARING_I[0]), tp(0, 0, tg.BEARING_I[1]), 42.0, bore=30.0))])
    add("koop_tilt_magnet", [("magnet D6 x 2.5, diametric", rod(tp(0, 0, tg.MAGNET[0]), tp(0, 0, tg.MAGNET[1]), 6.0))])
    add("koop_tilt_GT2_16T", [("pulley, hub towards the camera, flanges 14 mm (estimate), at 7.5:1", join(rod(tp(0, -C_NOM, 35.0), tp(0, -C_NOM, 44.0), 14.0, bore=5.0), rod(tp(0, -C_NOM, 44.0), tp(0, -C_NOM, 50.0), 13.0, bore=5.0)))])

    # --- what turns with the camera ---
    face, t0, t1 = tg.FACE, tg.MOUNT[0], tg.MOUNT[1]
    turning = []
    for a in tg.TIES:
        x, v = polar(tg.TIE_R, a)
        turning.append((f"tie M3x45 DIN 912 at {a}", t_screw(x, v, face - tg.TIE_SINK, tg.TIE_LEN)))
        turning.append((f"tie nut M3 at {a}", rod(tp(x, v, tg.CAP[0] + 0.1), tp(x, v, tg.CAP[0] + 2.5), 5.5, bore=3.1)))
    for a, (x, v) in zip(tg.YOKE_ANGLES, SIX):
        turning.append((f"mount M3x10 DIN 7991 at {a}", t_flat(x, v, PLATE_BACK, 10.0)))
        turning.append((f"insert pulley at {a}", t_insert(x, v, tg.PULLEY[1], -1)))
    for what, pts in (("clamp plate", CORNERS), ("carrier", CARRIER), ("cable clamp", CLAMP_SCREWS)):
        for x, v in pts:
            turning.append((f"insert {what} at {x:+.1f}, {v:+.1f}", t_insert(x, v, t1 - 0.15, -1)))
    kt = t1 + 12.0 - 2 * GROOVE[1]                                             # the bar's outer face, over a cable of 6 mm
    for x, v in CLAMP_SCREWS:
        turning.append((f"cable clamp M3x12 ISO 7380 at {x:+.0f}", join(rod(tp(x, v, kt - 12.0), tp(x, v, kt), 3.0), rod(tp(x, v, kt), tp(x, v, kt + 1.65), 5.7))))
    add("koop_tilt_turning_screws", turning)

    # the owner's clamp, jaws upright: its 68 mm upright, the knob on the rear side (the knob's size and side are ASSUMED)
    cw, cl, ch = tg.CLAMP[1] / 2, tg.CLAMP[0] / 2, tg.CLAMP[2]
    s0, mid = tg.CLAMP_SEAT, tg.CLAMP_SEAT + tg.CLAMP[2] / 2
    add("koop_tilt_turning_clamp", [("clamp SmallRig 2280, 68 x 50 x 14, jaws upright", brick(-cw, tg.y_of(s0 + ch), H - cl, cw, tg.y_of(s0), H + cl)),
                                    ("knob (assumed size and side)", rod(tp(cw, 0, mid), tp(cw + tg.CLAMP_KNOB[1], 0, mid), tg.CLAMP_KNOB[0]))])
    cs = [(f"clamp plate M3x8 ISO 7380 at {x:+.1f}, {v:+.1f}", join(rod(tp(x, v, s0 - 8.0), tp(x, v, s0), 3.0), rod(tp(x, v, s0), tp(x, v, s0 + 1.65), 5.7))) for x, v in CORNERS]
    cs += [(f"clamp 1/4-20 x 3/8 button head at {x:+.1f}, {v:+.1f}", join(rod(tp(x, v, PLATE_BACK + 0.2), tp(x, v, PLATE_BACK + 3.6), 11.1), rod(tp(x, v, PLATE_BACK + 3.6), tp(x, v, PLATE_BACK + 3.6 + 9.5), 6.2))) for x, v in SIDE]
    cs += [("clamp 3/8-16 x 1/2 button head, centre", join(rod(tp(0, 0, PLATE_BACK + 0.1), tp(0, 0, PLATE_BACK + 5.2), 16.7), rod(tp(0, 0, PLATE_BACK + 5.2), tp(0, 0, PLATE_BACK + 5.2 + 12.7), 9.4)))]
    add("koop_tilt_turning_clamp_screws", cs)

    # --- what does not ---
    fixed = []
    for a, (x, yy) in zip(tg.YOKE_ANGLES, SIX):
        fixed.append((f"foot M3x12 DIN 7991 at {a}", join(rod(wp(x, yy, HEAD_TOP - 12.0), wp(x, yy, HEAD_TOP - 1.35), 3.0), rod(wp(x, yy, HEAD_TOP - 1.35), wp(x, yy, HEAD_TOP), 3.0, 5.7))))
    wall = tg.MOTOR_FACE + tg.MOTOR_WALL
    for i, (sx, sy) in enumerate((x, v) for x in (-SCREW_X, SCREW_X) for v in (-SCREW_X, SCREW_X)):
        fixed.append((f"motor M3x6 ISO 7380 {i + 1}", t_screw(sx, -C_NOM + sy, wall, tg.MOTOR_SCREW, 1.65, 5.7)))
    for i, pt in enumerate(COVER_SCREWS):
        fixed.append((f"cover M3x6 DIN 7991 {i + 1}", t_flat(*pt, tg.COVER[1], 6.0)))
        fixed.append((f"insert cover {i + 1}", t_insert(*pt, tg.COVER[0], -1)))
    for a in STOP_INSERTS:
        fixed.append((f"insert stop at {a:.1f}", t_insert(*polar(tg.STOP_PCD_R, a), tg.STOP_RIM_T[1], -1)))
    for a in STOP_AT:
        for da in (-7.5, 7.5):
            fixed.append((f"stop M3x12 DIN 912 at {a + da:.1f}", t_screw(*polar(tg.STOP_PCD_R, a + da), tg.STOP_BLOCK_T[1] - 3.6, 12.0)))
    for x, v in EAR_SCREWS:
        fixed.append((f"lid M3x10 DIN 7991 at {x:+.0f}, {v:+.1f}", t_flat(x, v, tg.LID[0], 10.0)))
        fixed.append((f"insert lid at {x:+.0f}, {v:+.1f}", t_insert(x, v, tg.LID[0] + 4.6, 1)))
    lid_t = tg.y_of(tg.BAY_Y[0])
    for x, z in LID_SCREWS:
        fixed.append((f"bay lid M3x6 DIN 7991 at {x:+.1f}, {z:.1f}", t_flat(x, z - H, lid_t, 6.0)))
        fixed.append((f"insert bay lid at {x:+.1f}, {z:.1f}", t_insert(x, z - H, tg.y_of(tg.BAY_Y[1]), -1)))
    add("koop_tilt_fixed", fixed)

    # --- references ---
    slot = tg.figures()["slot"]
    motors = []
    for label, c in (("7.5:1", C75), ("6.25:1", C625), ("slot upper end", slot[0]), ("slot lower end", slot[1])):
        zm, a = H - c, tg.MOTOR_SQ / 2
        m = brick(-a, Y_M, zm - a, a, Y_M + tg.MOTOR_LEN, zm + a)
        k = 1 / math.sqrt(2)
        tb.booleanOperation(m, tb.createBox(adsk.core.OrientedBoundingBox3D.create(wp(0, Y_M + tg.MOTOR_LEN / 2, zm), V3.create(k, 0, k), V3.create(0, 1, 0), cm(bp.MOTOR_DIAG), cm(tg.MOTOR_LEN), cm(bp.MOTOR_DIAG))), adsk.fusion.BooleanTypes.IntersectionBooleanType)
        for sx in (-SCREW_X, SCREW_X):
            for sy in (-SCREW_X, SCREW_X):
                tb.booleanOperation(m, rod(wp(sx, Y_M - 0.1, zm + sy), wp(sx, Y_M + 4.5, zm + sy), 3.2), DIFF)   # its four tapped holes
        join(m, rod(tp(0, -c, tg.MOTOR_FACE), tp(0, -c, tg.MOTOR_FACE + 2.0), 22.0), rod(tp(0, -c, tg.MOTOR_FACE), tp(0, -c, tg.MOTOR_FACE + tg.MOTOR_SHAFT), 4.9))
        motors.append((f"tilt motor {label}", m))
    add("ref_tilt_motor", motors, hide=(1, 2, 3))
    lo, hi = tg.BOARD_T
    add("ref_tilt_sensor_board", [("board 23 x 23, gap 0.5 mm: no shim under it", brick(-11.5, tg.y_of(hi), H - 11.5, 11.5, tg.y_of(lo), H + 11.5)), ("chip", brick(-2.5, tg.y_of(hi + tg.CHIP_H), H - 2.0, 2.5, tg.y_of(hi), H + 2.0))])
    sy = tg.y_of(tg.SWING_T)
    add("ref_tilt_swing", [(f"camera's swing, r {tg.SWING_R:.0f}, from the clamp's face to the far side of a camera {tg.CAMERA_W[1]:.0f} wide (TLT-08)", rod(wp(0, sy, H), wp(0, tg.CAMERA_Y - tg.CAMERA_W[1], H), 2 * tg.SWING_R))])
    bw, bt, bu, bl = tg.BRACKET
    by = tg.y_of(tg.SWING_T - tg.BRACKET_SUNK)                                 # the bracket's face in the jaws
    base = -60.0                                                               # the camera's base at its lowest: 60 below the axis
    add("ref_tilt_bracket", [("upright leg 38 x 8 x 100 (ASSUMED size)", brick(-bw / 2, by - bt, H + base - bt, bw / 2, by, H + base - bt + bu)),
                             ("leg under the camera 38 x 8 x 150 (ASSUMED size)", brick(-bw / 2, by - bl, H + base - bt, bw / 2, by - bt, H + base))])
    port = tg.CAMERA_Y - tg.CAMERA_W[0]
    add("ref_tilt_hdmi_zone", [("free for a plug beside a camera of 125 mm (TLT-35)", brick(-60.0, port - 60.0, H + base, 90.0, port, H + base + 90.0))])

    b = Part(root, "ref_tilt_belt")                                           # as ref_pan_belt_drive: the hull, 0.8 mm outside the pitch line, from the tooth tips outwards
    kept = []
    for name, c in (("7.5:1", C75), ("6.25:1", C625)):
        teeth, length = tg.SETUPS[name]
        b.body = None
        poly(b, hull((0, 0), teeth / math.pi + 0.8, (0, -(c + tg.TRAVEL)), 16 / math.pi + 0.8), tg.PULLEY[0] + 2.15, 6.7, NEW)
        cyl(b, 0, 0, 2 * (teeth / math.pi - bp.rig.PLD + 0.05), tg.PULLEY[0] + 2.15, 6.7, CUT)
        b.body.name = f"belt {name}: {length} mm on the {teeth}T, motor at the end of its tension travel: the widest path"
        kept.append(b.body)
    move(b, kept)
    kept[1].isLightBulbOn = False

    # --- cables (TLT-04, TLT-25, TLT-36, TLT-39) ---
    pw, pt, pl = tg.PLUG
    ww, wt = tg.WIRES
    area = ww * wt
    flat = lambda yc, zc: join(slab((-ww / 2, yc, zc), (1, 0, 0), (0, 1, 0), (pw, pl, pt)), slab((pw / 2, yc, zc), (1, 0, 0), (0, 1, 0), (ww, pl, wt)))
    k = 1 / math.sqrt(2)
    stations = [
        ("1 in the pan bore, upright, the wires of five cables behind it", join(slab((0, -1.5, -3.0), (1, 0, 0), (0, 0, 1), (pw, pl, pt)), slab((0, pt / 2 - 1.5 + area / 18.0, -3.0), (1, 0, 0), (0, 0, 1), (9.0, pl, area / 9.0)))),
        ("2 turning from the bore into the channel, 45 degrees, the plug alone", slab((0, 0.6, 3.4), (1, 0, 0), (0, k, k), (pw, pl, pt))),
        ("3 flat in the channel under the swing, the wires beside it", flat(7.5, pt / 2 + 0.2)),
        ("4 between the north foot screws, the wires over it", join(slab((0, tg.BAY_Y[1] + 5.5, pt / 2 + 0.2), (1, 0, 0), (0, 1, 0), (pw, pl, pt)), slab((0, tg.BAY_Y[1] + 5.5, pt + 0.2 + area / 18.0), (1, 0, 0), (0, 1, 0), (9.0, pl, area / 9.0)))),
        ("5 in the bay, lifted to where the pairs lie", slab((0, (tg.BAY_Y[1] + tg.BAY_Y[2]) / 2, 22.0), (0, 1, 0), (1, 0, 0), (pw, pl, pt))),
    ]
    add("ref_tilt_plug", stations)
    px, py, pz = tg.PAIR
    yc = (tg.BAY_Y[1] + tg.BAY_Y[2]) / 2
    add("ref_tilt_pairs", [(f"pair {i + 1} of 6, {px:.0f} x {py:.0f} x {pz:.0f} (ASSUMED size)", slab((cx, yc, zc), (1, 0, 0), (0, 1, 0), (px, py, pz)))
                           for i, (cx, zc) in enumerate((cx, zc) for zc in (RIB_TOP + 0.2 + pz / 2, RIB_TOP + 0.6 + 1.5 * pz) for cx in (-px - 0.4, 0.0, px + 0.4))])
    # the loops as they lie with the mount at +90 (nose up) and -90 degrees. The 16 wires: from the bay's roof to the carrier on the lens side.
    # The camera's cables: from the mount's cable clamp to the east arch. Free shapes, drawn to show room and length, not a prediction.
    ex, ey = -25.0, tg.BAY_Y[1] + 5.0
    ay = tg.BAY_Y[1] + 2.0
    up = [("16 wires, Ø6, mount at +90", tube([(ex, ey, 36.0), (ex, ey + 1, 50.0), (-58.0, 23.0, 78.0), (-66.0, 23.0, 120.0), (-50.0, 23.0, 160.0), (-22.0, 23.0, 173.0), (-6.0, 23.0, 161.0)], 6.0)),
          ("camera cables, Ø8, mount at +90", tube([(-47.0, 22.0, 115.0), (-64.0, 19.0, 110.0), (-62.0, ay, 80.0), (-40.0, ay, 58.0), (0.0, ay, 51.0), (22.0, ay, 50.0)], 8.0))]
    down = [("16 wires, Ø6, mount at -90", tube([(ex, ey, 36.0), (-30.0, ey + 1, 48.0), (-58.0, 23.0, 64.0), (-52.0, 23.0, 84.0), (-36.0, 23.0, 75.0), (-6.0, 23.0, 70.0)], 6.0)),
            ("camera cables, Ø8, mount at -90", tube([(47.0, 22.0, 115.0), (64.0, 19.0, 110.0), (60.0, ay, 78.0), (40.0, ay, 56.0), (22.0, ay, 50.0)], 8.0))]
    add("ref_tilt_loop_up", up)
    add("ref_tilt_loop_down", down)


def build_tilt():
    """The tilt stage alone, on a pan stage that is already there."""
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent
    for name in ("rim_z", "bearing_fit", "shaft_d", "cable_bore_d"):          # shared with the pan stage: the same parameters (TLT-29)
        P[name] = design.userParameters.itemByName(name).value * 10
    for name, v, comment in PARAMS:
        design.userParameters.add(name, VI.createByString(f"{v} mm"), "mm", comment)
        P[name] = v
    build_yoke(root)
    build_axis(root)
    build_mount(root)
    refs(root)
    app.activeViewport.fit()


def build():
    bp.build()
    build_tilt()
