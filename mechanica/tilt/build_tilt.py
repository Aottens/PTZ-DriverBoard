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

# name, mm, comment: added to the base's and the pan stage's user parameters (TLT-29)
PARAMS = [
    ("yoke_spigot_d", 19.8, "Spigots of yoke and cradle in the 20 mm centring recesses"),
    ("collar_pocket_d", 38.4, "Pocket in the tilt pulleys for the shaft's 38 mm collar"),
]
F, H = tg.RIM_TO_FLANGE, tg.H
LOOSE_X = 200.0
# --- the foot ---
BOSS_D, FOOT_R, FOOT_HALF = 62.8, 38.4, 38.4     # through the lid's hole of 66; the plate that covers that hole; half width
UNDER = 3.6                                      # the underside outside the boss (TLT-01)
STEP_Y = 17.0                                    # north of this the foot is FOOT_TOP_N high: 3.6 mm from the camera's swing
FRONT_Y = tg.y_of(tg.COVER[1])                   # 31.9: the heel's front, flush with the belt cover's outer face
HEEL_TOP = 16.9                                  # just under the belt enclosure's floor
HEAD_TOP = 6.5                                   # the foot screws' heads, flush: M3 x 12 is then 5.5 mm in the flange
CH_W, CH_H = tg.CHANNEL
CH_FLOOR = UNDER + 0.8                           # the channel's floor in the heel
# --- the arm ---
WALL_X = tg.MOTOR_SQ / 2 + 2.4                   # the side walls' outer faces
Y_WI = (tg.y_of(tg.WALL_I[1]), tg.y_of(tg.WALL_I[0]))   # the inner wall: 47.5 .. 55.5
Y_WO = tg.y_of(tg.WALL_O[1])                     # the outer wall's inner face: 72
SIDE_Z0 = 8.2                                    # the side walls start above the foot's 8 mm (TLT-07)
FLOOR_Z = (51.6, 54.6)                           # between the motor and the bay
BLOCK_Z = (84.0, 98.5, 148.0)                    # the bearing block: its underside in the outer wall, between the walls, its top
DUCT_X, TOWER_X, TOWER_TOP = (29.0, 35.2), (27.4, 38.4), 74.0
DUCT_Y = (FRONT_Y + 0.8, FRONT_Y + 0.8 + tg.CHANNEL_SIDE_W)
PASS_Z = (55.0, 72.4)                            # the passage from the duct through the inner wall into the bay
SCREW_X = tg.MOTOR_SCREW_X
SLOT_V = (-tg.figures()["slot"][1], -tg.figures()["slot"][0])   # the motor's axis, from the tilt axis
C_NOM = tg.centres(*tg.SETUPS["7.5:1"])          # the motor is drawn here
# --- belt enclosure, in the tilt frame ---
CAV_R, CAV_R2, ENC_R, ENC_R2 = 40.6, 8.6, tg.STOP_RIM_R[0], 11.0
RIM_ARC = (-31.0, 211.0)
POSTS = [-42.0, 222.0]                           # the cover's two upper screws, on the stop circle beyond the rim's ends
COVER_TAB = (-9.5, 14.2 - H)                     # its third screw, in the heel's front, above the cable channel
CROSS_Y, CROSS_X1, DUCT_X0 = (28.8, 43.0), 23.5, 19.5   # the channel's leg east: south of the lower motor screw's key, then north again to the duct
KEY_Y = tg.y_of(tg.KEY_PIVOT_T)                  # 51.0: where the ball-end key turns in a lower motor screw's head
STOP_INSERTS = [90 - s * (tg.STOP_SETTINGS[0] + tg.STOP_TAB_HALF + tg.STOP_BLOCK_HALF - 7.5 + 15 * k) for s in (1, -1) for k in range(6)]
BAY_SCREWS = [(s * 17.0, z - H) for s in (1, -1) for z in (57.6, 87.5)]   # the bay lid's four corners
STOP_AT = [90 - s * (90 + tg.STOP_TAB_HALF + tg.STOP_BLOCK_HALF) for s in (1, -1)]   # the blocks, drawn at +-90 degrees
# --- cradle ---
SHELF_TOP = tg.PLATE_DEPTHS[-1] + tg.PLATE_T     # 69 below the axis: the deepest setting
SHELF_MID = sum(tg.SHELF_X) / 2
SHELF_T = (tg.UPRIGHT[1], tg.UPRIGHT[1] + tg.SHELF_Y_LEN)
PLATE_YC = tg.PLATE_YC
SLOTS_Y = (PLATE_YC - tg.SLOT_DY, PLATE_YC + tg.SLOT_DY)
PLATE_HOLES = [(SHELF_MID + o, PLATE_YC + s * 20.0) for o in (-28.0, 28.0) for s in (1, -1)]   # the plate's four screws, either side of the window
WINDOW = (12.75, 9.5, 10.0)                      # the shelf's window under the slots: half width in the top, in the bottom, depth of the top one
SIDE_WALL = 7.0                                  # the shelf's long sides: thick enough for the inserts of TLT-25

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
    y = Part(root, "print_tilt_yoke")
    t_wi, t_wo, enc = tg.WALL_I, tg.WALL_O, (tg.WALL_I[1], tg.COVER[0])
    # --- world frame: foot, heel, walls ---
    cyl(y, 0, 0, BOSS_D, W(0), UNDER, NEW)                                              # the boss on the flange, through the lid's hole
    cyl(y, 0, 0, "yoke_spigot_d", W(-1.0), 1.0, JOIN)                                   # into the flange's recess (TLT-01)
    plate = [(FOOT_R * math.cos(math.radians(a)), FOOT_R * math.sin(math.radians(a))) for a in range(180, 361, 6)] + [(FOOT_HALF, FRONT_Y), (-FOOT_HALF, FRONT_Y)]
    poly(y, plate, W(UNDER), tg.FOOT_TOP - UNDER, JOIN)
    poly(y, box(-FOOT_HALF, STEP_Y, FOOT_HALF, FRONT_Y), W(tg.FOOT_TOP), tg.FOOT_TOP_N - tg.FOOT_TOP, JOIN)
    poly(y, box(-FOOT_HALF, FRONT_Y, FOOT_HALF, Y_WI[1]), W(UNDER), HEEL_TOP - UNDER, JOIN)           # the heel, under the belt
    poly(y, box(-WALL_X, Y_WI[0], WALL_X, Y_WI[1]), W(UNDER), BLOCK_Z[2] - UNDER, JOIN)               # the inner wall
    # east of it: a wing of the inner wall, the duct's tower, and a 45 degree gusset under them for the print
    gusset = [(WALL_X, Y_WI[1]), (TOWER_X[1], Y_WI[1]), (WALL_X, Y_WI[1] + TOWER_X[1] - WALL_X)]
    polys(y, [box(WALL_X, Y_WI[0], TOWER_X[1], Y_WI[1]), box(TOWER_X[0], FRONT_Y, TOWER_X[1], Y_WI[0]), gusset], W(UNDER), TOWER_TOP - UNDER, JOIN)
    polys(y, [box(tg.MOTOR_SQ / 2, Y_WI[1], WALL_X, tg.Y_OUT), box(-WALL_X, Y_WI[1], -tg.MOTOR_SQ / 2, tg.Y_OUT)], W(SIDE_Z0), BLOCK_Z[1] + 1.5 - SIDE_Z0, JOIN)
    poly(y, box(-WALL_X, Y_WI[1], WALL_X, tg.Y_OUT), W(FLOOR_Z[0]), FLOOR_Z[1] - FLOOR_Z[0], JOIN)    # a floor over the motor
    polys(y, [box(13.0, 80.0, WALL_X, tg.Y_OUT), box(-WALL_X, 80.0, -13.0, tg.Y_OUT)], W(FLOOR_Z[1]), 7.0, JOIN)   # on it, a boss in each corner for the bay lid's lower screws
    poly(y, box(-WALL_X, Y_WO, WALL_X, tg.Y_OUT), W(BLOCK_Z[0]), BLOCK_Z[2] - BLOCK_Z[0], JOIN)       # the outer wall, round the well
    poly(y, box(-WALL_X, Y_WI[1], WALL_X, Y_WO), W(BLOCK_Z[1]), BLOCK_Z[2] - BLOCK_Z[1], JOIN)        # solid between the walls, round the shaft
    polys(y, [box(-36.0, 40.0, -33.6, 45.0), box(-28.4, 40.0, -26.0, 45.0)], W(HEEL_TOP), 7.1, JOIN)   # an arch on the heel, west: the camera's cables are tied here (TLT-36)
    poly(y, box(-36.0, 40.0, -26.0, 45.0), W(HEEL_TOP + 5.5), 1.6, JOIN)
    cyl(y, 0, 0, "cable_bore_d", W(-1.0), tg.FOOT_TOP + 1.0, CUT)
    bp.chamfer_bore(y, [W(-1.0), W(tg.FOOT_TOP)])                                       # the bore's mouth, both ends (TLT-04)
    main = y.body

    # --- tilt frame, added: the back of the belt enclosure, its walls, the stop rim ---
    y.body = None
    poly(y, hull((0, 0), ENC_R, (0, SLOT_V[0]), ENC_R2), t_wi[0], enc[1] - t_wi[0], NEW)
    rim = [(0.0, 0.0)] + [polar(tg.STOP_RIM_R[1], RIM_ARC[0] + (RIM_ARC[1] - RIM_ARC[0]) * i / 48) for i in range(49)]
    poly(y, rim, t_wi[0], tg.STOP_RIM_T[1] - t_wi[0], JOIN)
    # a bump round each upper motor screw's pocket, and a post for each of the cover's upper screws
    bump = box(11.0, SLOT_V[0] + SCREW_X - 5.6, 21.1, SLOT_V[1] + SCREW_X + 5.6)
    post = arc(44.0, tg.STOP_RIM_R[1], POSTS[0] - 4.5, RIM_ARC[0], 6)
    polys(y, both(bump) + both(post), t_wi[0], enc[1] - t_wi[0], JOIN)
    added = y.body
    y.body = main

    # --- tilt frame, cut away ---
    cut = []
    cut += tool(y, cyl, 0, 0, "42 mm + bearing_fit", t_wo[0], tg.BEARING_O[1] - t_wo[0])              # the well: outer bearing, cap, sensor, from outside
    cut += tool(y, cyl, 0, 0, 39.0, tg.BEARING_O[1], tg.BEARING_I[0] - tg.BEARING_O[1])               # a ledge of 1 mm behind each bearing
    cut += tool(y, cyl, 0, 0, "42 mm + bearing_fit", tg.BEARING_I[0], tg.BEARING_I[1] - tg.BEARING_I[0])   # the inner bearing, from the camera side
    cut += tool(y, poly, hull((0, 0), CAV_R, (0, SLOT_V[0]), CAV_R2), enc[0], enc[1] - enc[0])       # belt and pulleys, 1.5 mm clear
    cut += tool(y, poly, stadium(0.0, SLOT_V[0], SLOT_V[1], 23.0), t_wi[0], t_wi[1] - t_wi[0])       # the motor's boss, shaft and pulley hub
    cut += tool(y, polys, slots(P["m3_clear_d"]), t_wi[0], tg.MOTOR_WALL)
    pocket = box(SCREW_X - 3.2, SLOT_V[0] + SCREW_X - 3.2, SCREW_X + 3.2, SLOT_V[1] + SCREW_X + 3.2)   # the upper screws: head in the wall, key through the enclosure
    cut += tool(y, polys, both(pocket), t_wi[0] + tg.MOTOR_WALL, enc[1] - t_wi[0] - tg.MOTOR_WALL)
    cut += tool(y, poly, box(-13.2, -31.2, 13.2, 31.2), t_wo[0], 4.6)                                 # the sensor seat's ears and the lid, sunk
    cut += tool(y, discs, [(0, -26.5), (0, 26.5)], "insert_hole_d", t_wo[0] + 4.6, "insert_depth")
    half = tg.MOTOR_SQ / 2 + 0.05                                                                     # the bay's lid, between the side walls
    cut += tool(y, poly, box(-half, FLOOR_Z[1] - H, half, BLOCK_Z[0] + 8.0 - H), t_wo[0], tg.BAY_LID_T)
    cut += tool(y, discs, BAY_SCREWS, "insert_hole_d", t_wo[0] + tg.BAY_LID_T, "insert_depth")
    cut += tool(y, discs, [polar(tg.STOP_PCD_R, a) for a in STOP_INSERTS], "insert_hole_d", tg.STOP_RIM_T[1], "-insert_depth")
    cut += tool(y, discs, [polar(tg.STOP_PCD_R, a) for a in POSTS], "insert_hole_d", enc[1], "-insert_depth")
    cut += tool(y, discs, [COVER_TAB], "insert_hole_d", enc[1], "-insert_depth")
    move(y, [added] + cut)
    combine(y, main, [added], JOIN)
    combine(y, y.comp.bRepBodies.item(0), cut, CUT)
    y.body = y.comp.bRepBodies.item(0)

    # --- world frame, cut away: screws, cables, the lower motor screws ---
    screws = [polar(tg.YOKE_R, a) for a in tg.YOKE_ANGLES]
    holes(y, screws, "m3_clear_d", W(-1.0), tg.FOOT_TOP_N + 1.0)
    holes(y, screws, 6.5, W(tg.FOOT_TOP_N), -(tg.FOOT_TOP_N - HEAD_TOP))
    chamfer(y, 1.45, lambda r, cx, cy, cz: abs(r - P["m3_clear_d"] / 2) < 1e-3 and abs(cz - HEAD_TOP) < 1e-3, 6)   # DIN 7991 seats
    # the cable channel: open to the flange, under a roof of 0.8 mm where the camera swings; then climbing in steps of
    # 0.9 mm (they print as the layers of a ramp) to a floor of its own in the heel; then east, clear of the motor screws
    poly(y, box(-CH_W / 2, 0.0, CH_W / 2, STEP_Y), W(0), CH_H, CUT)
    n = 5
    for k in range(n):
        y0 = STEP_Y + (FRONT_Y - STEP_Y) * k / n
        poly(y, box(-CH_W / 2, y0 - 0.01, CH_W / 2, y0 + (FRONT_Y - STEP_Y) / n), W(CH_FLOOR * k / n), CH_H + 0.3 + CH_FLOOR / n, CUT)
    polys(y, [box(-CH_W / 2, FRONT_Y - 0.01, CH_W / 2, CROSS_Y[1]), box(0.0, CROSS_Y[0], CROSS_X1, CROSS_Y[1]), box(DUCT_X0, DUCT_Y[0], DUCT_X[1], DUCT_Y[1])], W(CH_FLOOR), CH_H, CUT)
    poly(y, box(DUCT_X[0], DUCT_Y[0], DUCT_X[1], DUCT_Y[1]), W(CH_FLOOR), PASS_Z[1] - CH_FLOOR, CUT)   # the duct, up the enclosure's east edge
    passage = [(DUCT_X[0], 44.0), (DUCT_X[1], 44.0), (DUCT_X[1], 49.0), (27.5, 63.5), (tg.MOTOR_SQ / 2 - 0.05, 63.5), (tg.MOTOR_SQ / 2 - 0.05, 57.0), (22.5, 57.0), (26.5, 49.5), (DUCT_X[0], 49.5)]
    poly(y, passage, W(PASS_Z[0]), PASS_Z[1] - PASS_Z[0], CUT)                          # through the inner wall and the side wall into the bay
    poly(y, box(-6.0, 85.0, 6.0, tg.Y_OUT), W(FLOOR_Z[0]), FLOOR_Z[1] - FLOOR_Z[0], CUT)   # the motor's wires, up into the bay
    # the lower motor screws: their heads in pockets in the wall, open underneath. A 2 mm ball-end key comes down to each at
    # KEY_ANGLE through a notch in the heel that leaves it 1 mm all round, at the lowest place of the motor (TLT-10)
    lo = SLOT_V[0] - SCREW_X + H
    polys(y, [box(s * SCREW_X - 3.2, Y_WI[0], s * SCREW_X + 3.2, Y_WI[1] - tg.MOTOR_WALL) for s in (1, -1)], W(UNDER), SLOT_V[1] - SCREW_X + H + 4.1 - UNDER, CUT)
    for y0, y1 in ((46.0, Y_WI[0]), (45.0, 46.0), (44.0, 45.0), (CROSS_Y[1], 44.0), (38.0, CROSS_Y[1]), (33.0, 38.0), (FRONT_Y, 33.0)):
        floor = lo + (KEY_Y - y1) * math.tan(math.radians(tg.KEY_ANGLE)) - 2.3      # under a tool of 4 mm: the key and 1 mm round it
        if floor < HEEL_TOP:
            polys(y, [box(s * SCREW_X - 2.2, y0, s * SCREW_X + 2.2, y1 + 0.01) for s in (1, -1)], W(floor), HEEL_TOP - floor, CUT)
    poly(y, box(COVER_TAB[0] - 3.7, FRONT_Y, COVER_TAB[0] + 3.7, FRONT_Y + 1.6), W(11.3), HEEL_TOP - 11.3, CUT)   # the cover's tab, sunk in the heel's front
    poly(y, [(-3.0, -FOOT_R + 2.0), (3.0, -FOOT_R + 2.0), (0.0, -FOOT_R + 8.0)], W(tg.FOOT_TOP), -0.4, CUT)    # one arrow in the foot's south edge and two beside the arm: either lines up with the
    polys(y, [[(x - 3.0, 22.0), (x + 3.0, 22.0), (x, 28.0)] for x in (-33.0, -25.0)], W(tg.FOOT_TOP_N), -0.4, CUT)   # arrow in the pan cover, half a turn apart (TLT-05)
    return y


def build_axis(root):
    """What sits on the tilt axis: shaft, cap, spacer, pulleys, the sensor's seat and lid, the covers, the stop blocks."""
    s = Part(root, "print_tilt_shaft")                                        # the pan shaft without flange and teeth
    j0, j1, face = tg.BEARING_O[0] + 1.0, tg.PULLEY[1] - tg.COLLAR_T, tg.PULLEY[1]   # 1 mm short of the cap, as on the pan stage
    cyl(s, 0, 0, "shaft_d", j0, j1 - j0, NEW)
    cyl(s, 0, 0, tg.COLLAR_D, j1, tg.COLLAR_T, JOIN)                          # flush in the pulley's face: the pulley is clamped between it and the spacer
    bp.shaft_grooves(s, 0, 0, j0, j1 - j0)
    cyl(s, 0, 0, "cable_bore_d", j0, face - j0, CUT)
    cyl(s, 0, 0, tg.CENTRE_D, face, -tg.CENTRE_H, CUT)                        # the cradle's centring, as the pan flange's (TLT-17)
    ties = [polar(tg.TIE_R, a) for a in tg.TIES]
    holes(s, ties, "m3_clear_d", j0, face - j0)
    holes(s, ties, 5.8, face, -tg.TIE_SINK)
    move(s, [s.body])
    chamfer(s, (tg.CENTRE_D - P["cable_bore_d"]) / 2 - 0.1, lambda r, x, y, z: abs(r - P["cable_bore_d"] / 2) < 1e-3 and abs(y - tg.y_of(face - tg.CENTRE_H)) < 1e-3, 1)   # a 45 degree roof: prints collar down

    c = Part(root, "print_tilt_cap")                                          # the pan cap, closed, with the magnet in its middle (TLT-18)
    cyl(c, 0, 0, 34.0, tg.CAP[0], tg.CAP[1] - tg.CAP[0], NEW)
    cyl(c, 0, 0, tg.RING_D, tg.CAP[1], -tg.CAP[1], JOIN)                      # a lip on the inner ring only
    cyl(c, 0, 0, "cable_bore_d - 0.2 mm", 0.0, 3.0, JOIN)                     # a spigot in the shaft's bore: centres the magnet (TLT-19)
    holes(c, ties, "m3_clear_d", tg.CAP[0], -tg.CAP[0])
    r = (5.5 + 2 * P["fit_clr"]) / math.sqrt(3)
    polys(c, [[(x + r * math.cos(math.radians(a + 30 + 60 * k)), y + r * math.sin(math.radians(a + 30 + 60 * k))) for k in range(6)] for a, (x, y) in zip(tg.TIES, ties)], tg.CAP[0], 2.6, CUT)
    cyl(c, 0, 0, 6.1, tg.MAGNET[0], tg.MAGNET[1] - tg.MAGNET[0] + 0.1, CUT)
    move(c, [c.body])

    sp = Part(root, "print_tilt_spacer")
    cyl(sp, 0, 0, tg.RING_D, tg.SPACER[0], tg.SPACER[1] - tg.SPACER[0], NEW)
    bp.keyed_bore(sp, 0, 0, tg.SPACER[0], tg.SPACER[1] - tg.SPACER[0])
    move(sp, [sp.body])

    for teeth, cx in ((120, 0.0), (100, LOOSE_X)):                            # the pan pulleys, plus the collar's pocket and the cradle's inserts
        p = Part(root, f"print_tilt_pulley_{teeth}T")
        poly(p, bp.gt2(teeth, cx), tg.PULLEY[0], tg.PULLEY[1] - tg.PULLEY[0], NEW)
        bp.keyed_bore(p, cx, 0, tg.PULLEY[0], j1 - tg.PULLEY[0])
        cyl(p, cx, 0, "collar_pocket_d", j1, tg.COLLAR_T, CUT)
        holes(p, [(cx + x, y) for x, y in (polar(tg.YOKE_R, a) for a in tg.YOKE_ANGLES)], "insert_hole_d", face, "-insert_depth")
        move(p, [p.body])

    lid_t = tg.LID
    seat = Part(root, "print_tilt_sensor_seat")                               # a plug in the well, keyed by two ears; placeholder until the board is chosen
    cyl(seat, 0, 0, 41.8, lid_t[1], 6.5, NEW)
    poly(seat, box(-13.0, -30.8, 13.0, 30.8), lid_t[1], 3.0, JOIN)
    cyl(seat, 0, 0, 41.8, lid_t[1] + 6.5, -0.2 - lid_t[1] - 6.5, JOIN)        # a rim to the bearing's outer ring
    cyl(seat, 0, 0, 38.6, lid_t[1] + 6.5, -0.2 - lid_t[1] - 6.5, CUT)
    poly(seat, box(-11.7, -11.7, 11.7, 11.7), lid_t[1], tg.BOARD_T[1] - lid_t[1], CUT)   # the board, chip inwards, shims outside it
    cyl(seat, 0, 0, 10.0, tg.BOARD_T[1], 1.75, CUT)
    holes(seat, [(0, -26.5), (0, 26.5)], "m3_clear_d", lid_t[1], 3.0)
    move(seat, [seat.body])

    lid = Part(root, "print_tilt_lid")
    poly(lid, box(-13.0, -30.8, 13.0, 30.8), lid_t[0], lid_t[1] - lid_t[0], NEW)
    holes(lid, [(0, -26.5), (0, 26.5)], "m3_clear_d", lid_t[0], lid_t[1] - lid_t[0])
    move(lid, [lid.body])
    countersink(lid, tg.Y_OUT, 2)

    bay = Part(root, "print_tilt_bay_lid")
    half = tg.MOTOR_SQ / 2 - 0.15
    poly(bay, box(-half, FLOOR_Z[1] + 0.2 - H, half, BLOCK_Z[0] + 7.8 - H), lid_t[0], tg.BAY_LID_T, NEW)   # closes the arm's box over the bay: a screw in each corner
    poly(bay, box(-13.6, -31.6, 13.6, 0.0), lid_t[0], tg.BAY_LID_T, CUT)                    # round the sensor's lid: a screw in each corner beside it
    holes(bay, BAY_SCREWS, "m3_clear_d", lid_t[0], tg.BAY_LID_T)
    move(bay, [bay.body])
    countersink(bay, tg.Y_OUT, 4)

    cov = Part(root, "print_tilt_belt_cover")                                 # flat; three countersunk screws (TLT-31)
    t0, th = tg.COVER[0], tg.COVER[1] - tg.COVER[0]
    bump = box(11.0, SLOT_V[0] + SCREW_X - 5.6, 21.1, SLOT_V[1] + SCREW_X + 5.6)
    ear = arc(44.0, tg.STOP_RIM_R[1] - 0.2, POSTS[0] - 4.0, RIM_ARC[0] - 1.0, 6)
    tab = box(COVER_TAB[0] - 3.5, 11.45 - H, COVER_TAB[0] + 3.5, SLOT_V[0] + 2.0)
    polys(cov, [hull((0, 0), ENC_R - 0.2, (0, SLOT_V[0]), ENC_R2 - 0.2)] + both(bump) + both(ear) + [tab], t0, th, NEW)
    cyl(cov, 0, 0, bp.COVER_HOLE_D, t0, th, CUT)                              # round the cradle's boss
    poly(cov, stadium(0.0, SLOT_V[0], SLOT_V[1], 7.0), t0, th, CUT)           # the motor shaft's tip
    poly(cov, box(TOWER_X[0] - 0.2, -H, 60.0, TOWER_TOP + 0.2 - H), t0, th, CUT)   # the duct's tower stands beside it
    low = HEEL_TOP + 0.3 - H                                                  # and the heel's front under it, but for the tab
    polys(cov, [box(COVER_TAB[0] + 3.5, -H, 60.0, low), box(-60.0, -H, COVER_TAB[0] - 3.5, low)], t0, th, CUT)
    screws = [polar(tg.STOP_PCD_R, a) for a in POSTS] + [COVER_TAB]
    holes(cov, screws, "m3_clear_d", t0, th)
    move(cov, [cov.body])
    countersink(cov, FRONT_Y, 3)

    for i, a in enumerate(STOP_AT):                                           # two blocks on the rim's face, each on two screws (TLT-08)
        b = Part(root, f"print_tilt_stop_block_{i + 1}")
        t0, th = tg.STOP_BLOCK_T[0], tg.STOP_BLOCK_T[1] - tg.STOP_BLOCK_T[0]
        poly(b, arc(tg.STOP_RIM_R[0] + 0.5, tg.STOP_RIM_R[1], a - tg.STOP_BLOCK_HALF, a + tg.STOP_BLOCK_HALF, 8), t0, th, NEW)
        pts = [polar(tg.STOP_PCD_R, a - 7.5), polar(tg.STOP_PCD_R, a + 7.5)]
        holes(b, pts, "m3_clear_d", t0, th)
        holes(b, pts, 6.2, t0 + th, -3.6)                                     # M3 x 12: 6.5 mm of block under the head, 5.5 in the insert
        move(b, [b.body])


def build_cradle(root):
    """Upright, shelf, plate and camera stop, at tilt 0 and at the deepest setting."""
    u = Part(root, "print_tilt_upright")
    t0, th, back = tg.UPRIGHT[0], tg.UPRIGHT[1] - tg.UPRIGHT[0], tg.PULLEY[1]
    rm, top_r = tg.UPRIGHT_R_MAX, tg.STOP_TAB_R - 2.5
    low = [(x, -min(93.0, math.sqrt(rm ** 2 - x ** 2))) for x in [-56.0 + 4.0 * k for k in range(29)]]
    outline = low + [(56.0, -30.0)] + [polar(top_r, a) for a in range(-10, 191, 8)] + [(-56.0, -30.0)]
    poly(u, outline, t0, th, NEW)
    half = tg.STOP_TAB_HALF
    poly(u, arc(top_r - 4.0, tg.STOP_RIM_R[1], 90 - half, 90 + half, 4), t0, th, JOIN)                # the tab's root
    poly(u, arc(tg.STOP_TAB_R, tg.STOP_RIM_R[1], 90 - half, 90 + half, 4), tg.STOP_RIM_T[1] + 0.6, t0 - tg.STOP_RIM_T[1] - 0.6, JOIN)   # its finger, back over the rim to the blocks
    cyl(u, 0, 0, tg.CRADLE_BOSS_D, back, t0 - back, JOIN)                     # the boss, through the cover's hole onto the pulley's face
    cyl(u, 0, 0, "yoke_spigot_d", back - 1.0, 1.0, JOIN)
    six = [polar(tg.YOKE_R, a) for a in tg.YOKE_ANGLES]
    holes(u, six, "m3_clear_d", back, t0 + th - back)
    holes(u, six, 6.2, t0 + th, -(t0 + th - back - 10.5))                     # M3 x 16: 10.5 mm under the head, 5.5 in the pulley's insert
    holes(u, [polar(tg.TIE_R, a) for a in tg.TIES], 4.0, back, t0 + th - back)   # a 2.5 mm key to the tie screws: preload with the cradle on (TLT-16)
    grid = sorted(set((s * x, -v) for s in (1, -1) for d in tg.PLATE_DEPTHS for x, v in tg.shelf_screws(d)))   # every setting, both hands
    holes(u, grid, "m3_clear_d", t0, th)
    holes(u, grid, 6.2, t0, 3.4)                                              # heads sunk in the back
    ticks = [box(s * 26.0, -(d + tg.PLATE_T) - 0.3, s * 34.0, -(d + tg.PLATE_T) + 0.3) if s > 0 else box(-34.0, -(d + tg.PLATE_T) - 0.3, -26.0, -(d + tg.PLATE_T) + 0.3) for s in (1, -1) for d in tg.PLATE_DEPTHS]
    polys(u, ticks, t0 + th, -0.4, CUT)                                       # the height scale: one line per setting, read at the shelf's top (TLT-22)
    move(u, [u.body])

    sh = Part(root, "print_tilt_shelf")                                       # a box, symmetric about its middle so it also mounts mirrored
    m, top = SHELF_MID, -SHELF_TOP
    w = (tg.SHELF_X[1] - tg.SHELF_X[0]) / 2

    def prof(pts):
        return [(m + o, top - d) for o, d in pts]

    poly(sh, prof([(-w, 0), (w, 0), (w, 16.0), (13.5, tg.SHELF_H), (-13.5, tg.SHELF_H), (-w, 16.0)]), SHELF_T[0], tg.SHELF_Y_LEN, NEW)
    wi = w - SIDE_WALL
    poly(sh, prof([(-wi, 8.0), (wi, 8.0), (wi, 14.5), (12.3, tg.SHELF_H - 3), (-12.3, tg.SHELF_H - 3), (-wi, 14.5)]), SHELF_T[0] + 8.0, tg.SHELF_Y_LEN - 16.0, CUT)
    ends = [(m + s * (x - m), top - r) for s in (1, -1) for rows in tg.SHELF_SETS.values() for x, r in rows]
    holes(sh, ends, "insert_hole_d", SHELF_T[0], "insert_depth")              # both sets, in the end against the upright
    clamp = [(m - 15.0, top - 15.0), (m + 15.0, top - 15.0)]
    holes(sh, clamp, "insert_hole_d", SHELF_T[1], "-insert_depth")
    move(sh, [sh.body])
    za = H + top
    holes(sh, PLATE_HOLES, 6.5, W(za - tg.SHELF_H - 1.0), 16.0)               # a key from below, through the bottom wall
    holes(sh, PLATE_HOLES, "m3_clear_d", W(za - 8.0), 8.0)                    # the plate's screws, up through the top wall
    holes(sh, PLATE_HOLES, 6.2, W(za - 8.0), 3.5)
    # a window under the plate's two slots, so the camera's screw is turned from below with the camera on (TLT-23): through
    # the top over the shelf's whole width, 10 mm deep, and through the bottom between the side walls
    poly(sh, box(tg.SHELF_X[0], PLATE_YC - WINDOW[0], tg.SHELF_X[1], PLATE_YC + WINDOW[0]), W(za), -WINDOW[2], CUT)
    poly(sh, box(m - wi, PLATE_YC - WINDOW[1], m + wi, PLATE_YC + WINDOW[1]), W(za - tg.SHELF_H), tg.SHELF_H - 8.0, CUT)
    y_free = tg.y_of(SHELF_T[1])
    grooves = [(m - 7.0, y_free), (m + 7.0, y_free)]
    holes(sh, grooves, 8.4, W(za - tg.SHELF_H), tg.SHELF_H)                   # two cables of 8 mm, clamped on the free end (TLT-36)
    holes(sh, [(m - 3.0, y_free + 16.0), (m + 3.0, y_free + 16.0)], 4.0, W(za - tg.SHELF_H), 3.5)   # a tie point: a strap through the bottom wall
    side = [(-1.6 - 20.0 * k, za - 12.5) for k in range(4)]                    # four inserts at 20 mm pitch in each long side (TLT-25)
    x_holes(sh, side, "insert_hole_d", tg.SHELF_X[0], P["insert_depth"])
    x_holes(sh, side, "insert_hole_d", tg.SHELF_X[1], -P["insert_depth"])

    k = Part(root, "print_tilt_shelf_clamp")
    poly(k, box(m - 20.0, top - 25.0, m + 20.0, top - 5.0), SHELF_T[1], 6.0, NEW)
    holes(k, clamp, "m3_clear_d", SHELF_T[1], 6.0)
    move(k, [k.body])
    holes(k, grooves, 8.4, W(za - tg.SHELF_H), tg.SHELF_H)

    pl = Part(root, "print_tilt_plate")
    d0, ch = -tg.PLATE_DEPTHS[-1], tg.PLATE_CHAMFER
    prof_pl = [(tg.PLATE_X[0], d0), (tg.PLATE_X[1], d0), (tg.PLATE_X[1], d0 - tg.PLATE_T + ch), (tg.PLATE_X[1] - ch, d0 - tg.PLATE_T), (tg.PLATE_X[0], d0 - tg.PLATE_T)]
    poly(pl, prof_pl, tg.Y_T0 - PLATE_YC - tg.PLATE_W / 2, tg.PLATE_W, NEW)
    move(pl, [pl.body])
    zb = H + d0 - tg.PLATE_T
    for ys in SLOTS_Y:                                                         # two slots for the 1/4" screw, anywhere along the lens (TLT-21)
        poly(pl, stadium_x(tg.SLOT_X[0], tg.SLOT_X[1], ys, 6.6), W(zb), tg.PLATE_T, CUT)
        poly(pl, stadium_x(tg.SLOT_X[0], tg.SLOT_X[1], ys, 11.6), W(zb), 3.5, CUT)                   # its button head, sunk in the underside
    holes(pl, PLATE_HOLES, "insert_hole_d", W(zb), "insert_depth")
    polys(pl, [box(x - 0.3, PLATE_YC + 13.0, x + 0.3, PLATE_YC + (18.0 if x % 10 == 0 else 16.0)) for x in range(int(tg.SLOT_X[0]), int(tg.SLOT_X[1]) + 1, 5)], W(zb + tg.PLATE_T), -0.4, CUT)   # a scale along the slots

    st = Part(root, "print_tilt_camera_stop")                                 # slides along the slots, against the camera's back or base (TLT-23)
    poly(st, box(59.0, PLATE_YC - 20.0, 69.0, PLATE_YC + 20.0), W(H + d0), 14.0, NEW)
    holes(st, [(64.0, ys) for ys in SLOTS_Y], 6.4, W(H + d0), 14.0)           # an M6 screw up through either slot
    r = (10.0 + 2 * P["fit_clr"]) / math.sqrt(3)
    polys(st, [[(64.0 + r * math.cos(math.radians(60 * k)), ys + r * math.sin(math.radians(60 * k))) for k in range(6)] for ys in SLOTS_Y], W(H + d0 + 14.0), -5.2, CUT)   # its nut, held


def refs(root):
    """Bought parts and references, as plain solids. Screws are drawn 0.4 mm thinner than their holes, inserts likewise."""
    tb = adsk.fusion.TemporaryBRepManager.get()
    UNION, DIFF = adsk.fusion.BooleanTypes.UnionBooleanType, adsk.fusion.BooleanTypes.DifferenceBooleanType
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
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0), cm(abs(x1 - x0)), cm(abs(y1 - y0)), cm(abs(z1 - z0_))))

    def join(*bodies):
        for b in bodies[1:]:
            tb.booleanOperation(bodies[0], b, UNION)
        return bodies[0]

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
    add("koop_tilt_GT2_16T", [("pulley, hub towards the motor, flanges 14 mm (estimate)", rod(tp(0, -C_NOM, 30.0), tp(0, -C_NOM, 44.0), 14.0, bore=5.0))])

    # --- what turns with the camera ---
    face, back = tg.PULLEY[1], tg.UPRIGHT[1]
    turning = []
    for a in tg.TIES:
        x, v = polar(tg.TIE_R, a)
        turning.append((f"tie M3x45 DIN 912 at {a}", t_screw(x, v, face - tg.TIE_SINK, tg.TIE_LEN)))
        turning.append((f"tie nut M3 at {a}", rod(tp(x, v, tg.CAP[0] + 0.1), tp(x, v, tg.CAP[0] + 2.5), 5.5, bore=3.1)))
    for a in tg.YOKE_ANGLES:
        x, v = polar(tg.YOKE_R, a)
        turning.append((f"cradle M3x16 DIN 912 at {a}", t_screw(x, v, face + 10.5, 16.0)))
        turning.append((f"insert pulley at {a}", t_insert(x, v, face, -1)))
    top = -SHELF_TOP
    for x, v in tg.shelf_screws(tg.PLATE_DEPTHS[-1]):   # head in the upright's back, so drawn the other way round
        turning.append((f"shelf M3x16 DIN 912 at {x:.0f}, {v:.0f} below the axis", join(rod(tp(x, -v, tg.UPRIGHT[0] + 3.4), tp(x, -v, tg.UPRIGHT[0] + 19.4), 3.0), rod(tp(x, -v, tg.UPRIGHT[0] + 0.4), tp(x, -v, tg.UPRIGHT[0] + 3.4), 5.4))))
    for s in (1, -1):
        for rows in tg.SHELF_SETS.values():
            for x, r in rows:
                turning.append((f"insert shelf end {s * (x - SHELF_MID):+.0f}, row {r:.0f}", t_insert(SHELF_MID + s * (x - SHELF_MID), top - r, back, 1)))
    za, zp = H + top, H - tg.PLATE_DEPTHS[-1]
    for x, yy in PLATE_HOLES:
        turning.append((f"plate M3x10 DIN 912 at {x:.0f}, {yy:.1f}", join(rod(wp(x, yy, za - 4.5), wp(x, yy, za + 5.5), 3.0), rod(wp(x, yy, za - 7.5), wp(x, yy, za - 4.5), 5.4))))
        turning.append((f"insert plate at {x:.0f}, {yy:.1f}", rod(wp(x, yy, za), wp(x, yy, za + 5.7), P["insert_hole_d"] - 0.1, bore=3.1)))
    ys = SLOTS_Y[1]
    turning.append(("camera screw 1/4-20 x 3/8 button head, 5/32 key, in the slot for a 125 mm camera", join(rod(wp(30.0, ys, za + 3.4), wp(30.0, ys, za + 13.0), 6.3), rod(wp(30.0, ys, za + 0.1), wp(30.0, ys, za + 3.4), 11.0))))
    turning.append(("stop M6x20 ISO 7380, 4 mm key", join(rod(wp(64.0, ys, za + 3.4), wp(64.0, ys, za + 23.4), 5.9), rod(wp(64.0, ys, za + 0.1), wp(64.0, ys, za + 3.4), 10.4))))
    turning.append(("stop nut M6 DIN 934", rod(wp(64.0, ys, zp + 9.0), wp(64.0, ys, zp + 14.0), 9.9, bore=6.1)))
    for o in (-15.0, 15.0):
        x, v = SHELF_MID + o, top - 15.0
        turning.append((f"clamp M3x12 ISO 7380 at {o:+.0f}", join(rod(tp(x, v, SHELF_T[1] + 6.0 - 12.0), tp(x, v, SHELF_T[1] + 6.0), 3.0), rod(tp(x, v, SHELF_T[1] + 6.0), tp(x, v, SHELF_T[1] + 7.65), 5.7))))
        turning.append((f"insert clamp at {o:+.0f}", t_insert(x, v, SHELF_T[1], -1)))
    for xs, s in ((tg.SHELF_X[0], 1), (tg.SHELF_X[1], -1)):
        for k in range(4):
            yy = -1.6 - 20.0 * k
            turning.append((f"insert shelf side {xs:.0f}, {yy:.1f}", rod(wp(xs, yy, za - 12.5), wp(xs + s * 5.7, yy, za - 12.5), P["insert_hole_d"] - 0.1, bore=3.1)))
    add("koop_tilt_turning", turning)

    # --- what does not ---
    fixed = []
    for a in tg.YOKE_ANGLES:
        x, yy = polar(tg.YOKE_R, a)
        fixed.append((f"foot M3x12 DIN 7991 at {a}", join(rod(wp(x, yy, HEAD_TOP - 12.0), wp(x, yy, HEAD_TOP - 1.35), 3.0), rod(wp(x, yy, HEAD_TOP - 1.35), wp(x, yy, HEAD_TOP), 3.0, 5.7))))
    wall = tg.WALL_I[0] + tg.MOTOR_WALL
    for i, (sx, sy) in enumerate((x, v) for x in (-SCREW_X, SCREW_X) for v in (-SCREW_X, SCREW_X)):
        fixed.append((f"motor M3x6 ISO 7380 {i + 1}", t_screw(sx, -C_NOM + sy, wall, tg.MOTOR_SCREW, 1.65, 5.7)))
    for i, pt in enumerate([polar(tg.STOP_PCD_R, a) for a in POSTS] + [COVER_TAB]):
        fixed.append((f"cover M3x8 DIN 7991 {i + 1}", t_flat(*pt, tg.COVER[1], 8.0)))
        fixed.append((f"insert cover {i + 1}", t_insert(*pt, tg.COVER[0], -1)))
    for a in STOP_INSERTS:
        fixed.append((f"insert stop at {a:.1f}", t_insert(*polar(tg.STOP_PCD_R, a), tg.STOP_RIM_T[1], -1)))
    for a in STOP_AT:
        for da in (-7.5, 7.5):
            fixed.append((f"stop M3x12 DIN 912 at {a + da:.1f}", t_screw(*polar(tg.STOP_PCD_R, a + da), tg.STOP_BLOCK_T[1] - 3.6, 12.0)))
    for v in (-26.5, 26.5):
        fixed.append((f"lid M3x10 DIN 7991 at {v:+.1f}", t_flat(0, v, tg.LID[0], 10.0)))
        fixed.append((f"insert lid at {v:+.1f}", t_insert(0, v, tg.LID[0] + 4.6, 1)))
    for x, v in BAY_SCREWS:
        fixed.append((f"bay lid M3x8 DIN 7991 at {x:+.0f}, {v:+.1f}", t_flat(x, v, tg.LID[0], 8.0)))
        fixed.append((f"insert bay lid at {x:+.0f}, {v:+.1f}", t_insert(x, v, tg.LID[0] + tg.BAY_LID_T, 1)))
    add("koop_tilt_fixed", fixed)

    # --- references ---
    motors = []
    for label, c in (("nominal, 7.5:1", C_NOM), ("slot's upper end", -SLOT_V[1]), ("slot's lower end, 6.25:1 belt tight", -SLOT_V[0])):
        zm, a = H - c, tg.MOTOR_SQ / 2
        m = brick(-a, Y_WI[1], zm - a, a, Y_WI[1] + tg.MOTOR_LEN, zm + a)
        k = 1 / math.sqrt(2)
        tb.booleanOperation(m, tb.createBox(adsk.core.OrientedBoundingBox3D.create(wp(0, Y_WI[1] + tg.MOTOR_LEN / 2, zm), adsk.core.Vector3D.create(k, 0, k), adsk.core.Vector3D.create(0, 1, 0), cm(bp.MOTOR_DIAG), cm(tg.MOTOR_LEN), cm(bp.MOTOR_DIAG))), adsk.fusion.BooleanTypes.IntersectionBooleanType)
        for sx in (-SCREW_X, SCREW_X):
            for sy in (-SCREW_X, SCREW_X):
                tb.booleanOperation(m, rod(wp(sx, Y_WI[1], zm + sy), wp(sx, Y_WI[1] + 4.5, zm + sy), 3.2), DIFF)   # its four tapped holes
        join(m, rod(tp(0, -c, tg.MOTOR_FACE), tp(0, -c, tg.MOTOR_FACE + 2.0), 22.0), rod(tp(0, -c, tg.MOTOR_FACE), tp(0, -c, tg.MOTOR_FACE + tg.MOTOR_SHAFT), 4.9))
        motors.append((f"tilt motor {label}", m))
    add("ref_tilt_motor", motors, hide=(1, 2))
    lo, hi = tg.BOARD_T
    add("ref_tilt_sensor_board", [("board 23 x 23, gap 1.0 mm", brick(-11.5, tg.y_of(hi), H - 11.5, 11.5, tg.y_of(lo), H + 11.5)), ("chip", brick(-2.5, tg.y_of(hi + 1.55), H - 2.0, 2.5, tg.y_of(hi), H + 2.0))])
    add("ref_tilt_swing", [(f"camera's swing, r {tg.SWING_R:.0f}, {tg.CAMERA_W[1]:.0f} wide (TLT-08)", rod(wp(0, tg.CAMERA_Y, H), wp(0, tg.CAMERA_Y - tg.CAMERA_W[1], H), 2 * tg.SWING_R))])
    port = tg.CAMERA_Y - tg.CAMERA_W[0]
    add("ref_tilt_hdmi_zone", [("free for a plug beside a camera of 125 mm (TLT-35)", brick(-60.0, port - 60.0, zp, 90.0, port, zp + 90.0))])

    b = Part(root, "ref_tilt_belt")                                           # as ref_pan_belt_drive: the hull, 0.8 mm outside the pitch line
    c = C_NOM + tg.TRAVEL
    poly(b, hull((0, 0), 120 / math.pi + 0.8, (0, -c), 16 / math.pi + 0.8), tg.PULLEY[0] + 2.15, 6.7, NEW)
    cyl(b, 0, 0, 2 * (120 / math.pi - bp.rig.PLD + 0.05), tg.PULLEY[0] + 2.15, 6.7, CUT)   # from the tooth tips outwards: the pulley turns inside it in the check
    move(b, [b.body])
    b.body.name = "belt 320 mm on the 120T, motor at the end of its tension travel: the widest path"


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
    build_cradle(root)
    refs(root)
    app.activeViewport.fit()


def build():
    bp.build()
    build_tilt()
