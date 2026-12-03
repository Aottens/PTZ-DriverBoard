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

How each printed part lies, written before the model was built (O6, TLT-42); check_print.py and the table in
tilt-build.md hold the result:
- sole: top face down. Support only in the motor's pocket (3.1 mm deep, 43 x 39 mm), picked out by hand from the open
  face; the six counterbores and the pin holes bridge 6.5 and 4.2 mm. The channel and the boss are on top.
- arm: standing on the joint's plane, 164 mm tall. No flat roof: the motor's room ends in a gable of 48 to 50 degrees,
  the hood's ceiling in two slopes with 21.7 mm between them, the stop rim's ends slope at 51 degrees, eyes, lugs and
  fins have pointed holes. The bores for the bearings and the well lie: round, 42 mm, no support. The belt's cavity is
  an arch of r 40.6, 14 mm deep and open to the camera's side: support under its crown comes out there. Longest
  bridge: the hood's ceiling, 21.7 mm.
- bay lid: front leg down, the upper leg standing; no support. Belt cover halves, lid, shims, stop blocks, spacer,
  pulleys, cap, seat, mount, clamp plate, cable clamp and bracket stop: flat on their widest face, as BED in
  check_tilt.py says; the shaft stands on its collar.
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
    ("clamp_plate_d", 56.6, "Tilt: the clamp plate's boss, in the mount's pocket of 57 mm: the six screws' seats stay clear of its wall, a ring of 2.5 mm is left to the boss of 62"),
    ("magnet_pocket_d", 6.1, "Tilt: pocket in the cap for the 6 mm magnet"),
    ("key_hole_d", 4.0, "Tilt: holes for a 2 or 2.5 mm hex key"),
]
F, H = tg.RIM_TO_FLANGE, tg.H
LOOSE_X = 200.0
# --- the sole and the bay block ---
BOSS_D, FOOT_R = 62.8, 38.4                      # through the lid's hole of 66; the plate that covers that hole all round
UNDER, Z0 = tg.SOLE_UNDER, tg.FOOT_TOP           # the sole's underside outside the boss (TLT-01); its top: the joint's plane
HEAD_TOP = tg.FOOT_HEAD
BLOCK_X, BLOCK_TOP = tg.BLOCK_HALF, tg.BLOCK_TOP
BAY_X = tg.BAY_X
PILLAR = (34.5, 26.5)                            # in the bay's lower corners: from this x outwards, up to this height: the lid's lower screws
LID_T = 2.4                                      # the bay lid: a front leg and an upper leg
LID_FRONT = [(s * 38.5, 22.5) for s in (1, -1)]  # its two screws from the camera's side (x, z)
LID_TOP = [(s * 38.5, 30.8) for s in (1, -1)]    # and its two from above, through ears over the block's top (x, y)
EAR_X, EAR_Y = 35.0, 5.6
FRONT_Y = tg.y_of(tg.COVER[1])                   # 33.9: the belt cover's outer face
Y_F = (tg.y_of(tg.WALL_I[1]), tg.y_of(tg.WALL_I[0]))   # the front wall at the bearing: 49.5 .. 57.5
Y_M = tg.y_of(tg.MOTOR_FACE)                     # 55.5: the motor's face
Y_CB = tg.ARM_BACK - tg.BOX_BACK                 # 94.3: the motor room's back
# --- the arm ---
BH, BE, CHX = tg.BOX_HALF, tg.BOX_EAST, tg.MOTOR_SQ / 2 + tg.MOTOR_LANE
CHE = tg.MOTOR_SQ / 2 + tg.WIRE_LANE             # the room's east side: the lane for the motor's leads
OUT = [(-BH, Y_F[0]), (BE, Y_F[0]), (BE, tg.ARM_BACK - tg.BOX_CHAMFER_E), (BE - tg.BOX_CHAMFER_E, tg.ARM_BACK), (-BH + tg.BOX_CHAMFER, tg.ARM_BACK), (-BH, tg.ARM_BACK - tg.BOX_CHAMFER)]
LUGS = [box(-33.95, 57.5, -BH + 0.01, 66.5), box(-33.95, 83.0, -BH + 0.01, 92.0), box(BE - 0.01, 72.0, 36.85, 92.0)]   # for the joint's four screws beside the box
PORCH = box(BE - 0.01, Y_F[0] - 0.01, 38.5, 67.0)   # over the groove for the motor's wires, beside the box
ARM_TOP = H + 33.0                               # the bearing block's top
EAR_SCREWS = [(-8.0, 26.5), (8.0, -26.5)]        # sensor lid and seat: off the centre line
GROOVE_S = [(20.5, -3.5), (20.5, 3.5), (28.2, -5.7), (28.2, -12.7)]   # the sensor's wires: from the well down to the arm's east side, 5 mm deep in the back face; 50 degrees, so it prints
SCREW_X = tg.MOTOR_SCREW_X
SLOT_V = (-tg.figures()["slot"][1], -tg.figures()["slot"][0])   # the motor's axis, from the tilt axis
C75, C625 = tg.centres(*tg.SETUPS["7.5:1"]), tg.centres(*tg.SETUPS["6.25:1"])
C_NOM = C75                                      # the motor is drawn here
# --- belt enclosure, in the tilt frame ---
ENC_BACK = 28.5                                  # its back plate outside the box: 4 mm
CAV_R, CAV_R2, ENC_R, ENC_R2 = 40.6, 8.6, tg.STOP_RIM_R[0], 11.0
RIM_ARC = (-51.5, 231.5)                         # the stop rim: its lower ends slope at 51 degrees, so the arm prints standing
POSTS = [-47.0, 227.0]                           # the cover's two upper screws, on the stop circle
BUMP = [(11.0, SLOT_V[0] + SCREW_X - 5.6), (28.0, SLOT_V[0] + SCREW_X - 5.6), (28.0, SLOT_V[1] + SCREW_X + 10.0), (11.0, SLOT_V[1] + SCREW_X + 10.0)]   # round each upper motor screw's pocket
COVER_SCREWS = [polar(tg.STOP_PCD_R, a) for a in POSTS] + [(s * 23.8, 61.0 - H) for s in (1, -1)]   # two per half of the cover: four in all (TLT-31)
STOP_INSERTS = [90 - s * (tg.STOP_SETTINGS[0] + tg.STOP_TAB_HALF + tg.STOP_BLOCK_HALF - 7.5 + 15 * k) for s in (1, -1) for k in range(6)]
STOP_AT = [90 - s * (90 + tg.STOP_TAB_HALF + tg.STOP_BLOCK_HALF) for s in (1, -1)]   # the blocks, drawn at +-90 degrees
EYES = [(38.7, 44.9, BLOCK_TOP - H, (40.0, 45.0)), (-44.9, -38.7, BLOCK_TOP - H, (40.0, 45.0)), (-3.1, 3.1, tg.HOOD_TOP - H, (48.5, 53.5))]   # tie eyes: x0, x1, standing on v, over t
RIM_LUG = [(53.0, -16.3), (64.5, -3.0), (64.5, 5.0), (53.0, 5.0)]   # a tie lug on either side of the stop rim, at the axis' height: where a loop starts
FINS = [84.0, 70.0]                              # two tie fins on the east wall for the sensor's wires: their lower ends
# --- mount, clamp plate, clamp ---
MOUNT_HALF, MOUNT_LO = (46.0, 36.0), 34.4        # the mount's plate, across the lens and up; its lower edge leaves the cover's upper screws to a key
LOBE = (20.0, 53.0)                              # its lower lobe, for the cable clamp: half width, how far below the axis
CARRIER = [(s * 41.0, v) for s in (1, -1) for v in (-30.0, -10.0, 10.0, 30.0)]   # TLT-25: four M3 at 20 mm pitch on either side; the lens side is used
CLAMP_SCREWS = [(-16.0, -45.0), (16.0, -45.0)]
GROOVE_X, GROOVE = 7.0, (6.0, 2.0)               # two grooves in lobe and bar: a cable of 5 mm is pinched 1 mm, one of 8 lies on the edges
SIX = [polar(tg.YOKE_R, a) for a in tg.YOKE_ANGLES]
CORNERS = [(sx * tg.PLATE_SCREW, sv * tg.PLATE_SCREW) for sx in (1, -1) for sv in (1, -1)]
SIDE = [(-tg.CLAMP_SIDE[1], tg.CLAMP_SIDE[0]), (-tg.CLAMP_SIDE[1], -tg.CLAMP_SIDE[0])]   # the clamp's two 1/4" holes, as drawn: jaws upright,
#   the pair along the 68 mm side and on the lens side of the centre. ASSUMED: which way the pair lies in the real clamp shows on the test piece
PLATE_BACK = tg.MOUNT[1] - tg.PLATE_BOSS         # 50.6: the pocket's floor in the mount; the six screws' heads are flush in it
HEAD38, HEAD14 = 5.2, 6.0                        # how deep the clamp's own screws' heads sit in the clamp plate's back: 3/8" and 1/4"
STOP_X, STOP_V, STOP_T = (35.5, 46.0), (-90.0, -80.0, -40.0, -11.0), (tg.MOUNT[1], 71.1, 76.1)   # the bracket's stop: its block, leg and foot
STOP_INS = [(s * 41.0, -20.0) for s in (1, -1)]  # it hangs on the lowest carrier insert and on this one, 10 mm above: two screws, so it cannot turn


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


def x_cut(part, pts, x0, x1):
    """Cuts a prism along x: pts are world (y, z above the flange)."""
    body = part.body
    t = tool(part, poly, pts, x0, x1 - x0)
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(P3.create(cm(-P["rim_z"]), 0, cm(P["rim_z"] + F)), adsk.core.Vector3D.create(0, 1, 0), adsk.core.Vector3D.create(0, 0, 1), adsk.core.Vector3D.create(1, 0, 0))
    move(part, t, m)
    combine(part, body, t, CUT)
    part.body = part.comp.bRepBodies.item(0)


def build_sole(root):
    """The foot: a flat plate on the pan flange, solid under the camera's swing, the bay block and the whole box (TLT-40, O7).
    Printed top face down."""
    s = Part(root, "print_tilt_sole")
    by0, by1, by2 = tg.BAY_Y
    cyl(s, 0, 0, BOSS_D, W(0), UNDER, NEW)                                              # the boss on the flange, through the lid's hole
    cyl(s, 0, 0, "yoke_spigot_d", W(-1.0), 1.0, JOIN)                                   # into the flange's recess (TLT-01)
    disc = [(FOOT_R * math.cos(math.radians(a)), FOOT_R * math.sin(math.radians(a))) for a in range(0, 360, 6)]
    for shape in [disc, box(-BLOCK_X, by0, BLOCK_X, Y_F[0] + 0.01), OUT, PORCH] + LUGS:  # under the swing, the bay with its lid, the box, the porch and the lugs
        poly(s, shape, W(UNDER), Z0 - UNDER, JOIN)
    poly(s, box(-CHX, Y_M, CHX, Y_CB), W(Z0), tg.SOLE_BOX_TOP - Z0, CUT)                 # a pocket of 3.1 mm under the motor: 10.3 mm is left
    cyl(s, 0, 0, "cable_bore_d", W(-1.0), 1.0 + tg.CHANNEL[1], CUT)
    bp.chamfer_bore(s, [W(-1.0)])
    # the cables: wide and low from the bore to the bay, then between the two north screws up through the sole into the bay (TLT-39)
    poly(s, box(-tg.CHANNEL[0] / 2, 0.0, tg.CHANNEL[0] / 2, by1), W(0), tg.CHANNEL[1], CUT)
    poly(s, box(-tg.CHANNEL_N[0] / 2, by1 - 0.01, tg.CHANNEL_N[0] / 2, by2 - 2.0), W(0), Z0, CUT)
    r, ch = 2.5, tg.CHANNEL[1]                                                           # where they turn up, the roof's edge is rounded (second review S4)
    edge = [(by1 + 0.01, ch - 0.01), (by1 + 0.01, ch + r)] + [(by1 - r + r * math.cos(math.radians(a)), ch + r - r * math.sin(math.radians(a))) for a in range(15, 90, 15)] + [(by1 - r, ch - 0.01)]
    x_cut(s, edge, -tg.CHANNEL_N[0] / 2, tg.CHANNEL_N[0] / 2)
    holes(s, SIX, "m3_clear_d", W(-1.0), HEAD_TOP + 1.0)                                # six M3 x 12 DIN 912, their heads sunk from the top (TLT-02)
    holes(s, SIX, 6.5, W(Z0), HEAD_TOP - Z0)
    holes(s, tg.JOINT, "m3_clear_d", W(UNDER), Z0 - UNDER)                              # the joint: eight M3 x 20 DIN 7991 from below, none under the boss
    chamfer(s, 1.45, lambda r_, cx, cy, cz: abs(r_ - P["m3_clear_d"] / 2) < 1e-3 and abs(cz - UNDER) < 1e-3, 8)
    holes(s, tg.PINS, tg.PIN_D + 0.2, W(Z0), -(tg.PIN_L / 2 + 0.3))
    poly(s, [(-3.0, -FOOT_R + 2.0), (3.0, -FOOT_R + 2.0), (0.0, -FOOT_R + 8.0)], W(Z0), -0.4, CUT)   # an arrow in the south edge: lines up with the pan cover's (TLT-05)
    for i, pt in enumerate(tg.PINS):                                                     # two loose pins locate the joint
        pin = Part(root, f"print_tilt_joint_pin_{i + 1}")
        cyl(pin, *pt, tg.PIN_D, W(Z0 - tg.PIN_L / 2), tg.PIN_L, NEW)
    return s


def teardrop(x0, x1, v, flat):
    """A hole that prints lying: flat floor, upright sides, a roof of 50 degrees."""
    return [(x0, v), (x1, v), (x1, v + flat), ((x0 + x1) / 2, v + flat + 1.2 * (x1 - x0) / 2), (x0, v + flat)]


def build_arm(root):
    """Bay block and box in one piece (O7). The box is closed all round; its lower end stands on the sole (TLT-37).
    Printed standing on the joint's plane: every roof is a gable or a round."""
    a = Part(root, "print_tilt_arm")
    t_wi, t_wo, enc = tg.WALL_I, tg.WALL_O, (tg.WALL_I[1], tg.COVER[0])
    by0, by1, by2 = tg.BAY_Y
    hx = tg.HOOD_HALF + tg.HOOD_WALL
    # --- world frame, added ---
    poly(a, OUT, W(Z0), ARM_TOP - Z0, NEW)                                              # the arm, solid for now
    poly(a, box(-BLOCK_X, by1, BLOCK_X, Y_F[0] + 0.01), W(Z0), BLOCK_TOP - Z0, JOIN)    # the bay block: from 3 mm beyond the swing to the arm
    poly(a, box(-hx, tg.y_of(tg.HOOD_T[1]), hx, FRONT_Y + 1.6), W(BLOCK_TOP - 0.01), tg.HOOD_TOP - BLOCK_TOP + 0.01, JOIN)   # the hood's roof, over the motor pulley's hub
    for lug in LUGS:
        poly(a, lug, W(Z0), 10.0, JOIN)
    poly(a, PORCH, W(Z0), 8.0, JOIN)
    main = a.body

    # --- tilt frame, added: the back of the belt enclosure outside the box, the stop rim, tie eyes, lugs and fins ---
    add = tool(a, poly, hull((0, 0), ENC_R, (0, SLOT_V[0]), ENC_R2), ENC_BACK, enc[1] - ENC_BACK)
    rim = [(0.0, 0.0)] + [polar(tg.STOP_RIM_R[1], RIM_ARC[0] + (RIM_ARC[1] - RIM_ARC[0]) * i / 56) for i in range(57)]
    add += tool(a, poly, rim, ENC_BACK, tg.STOP_RIM_T[1] - ENC_BACK)
    post = arc(44.0, tg.STOP_RIM_R[1], RIM_ARC[0], RIM_ARC[0] + 3 * (RIM_ARC[1] - RIM_ARC[0]) / 56, 3)   # on the rim's own first three chords: no sliver between the two                        # for each of the cover's upper screws
    for shape in both(BUMP) + both(post):
        add += tool(a, poly, shape, ENC_BACK, enc[1] - ENC_BACK)
    for shape in both(RIM_LUG):
        add += tool(a, poly, shape, 32.6, tg.STOP_RIM_T[1] - 32.6)
    for x0, x1, v, (t0, t1) in EYES:
        add += tool(a, poly, box(x0, v - 0.2, x1, v + 4.5 + 1.2 * (x1 - x0 - 3.2) / 2), t0, t1 - t0)
    for zb in FINS:
        add += tool(a, poly, [(BE - 0.2, zb - H), (BE + 5.5, zb + 6.5 - H), (BE + 5.5, zb + 16.0 - H), (BE - 0.2, zb + 16.0 - H)], -4.0, 3.0)

    # --- tilt frame, cut away ---
    cut = []
    cut += tool(a, cyl, 0, 0, "42 mm + bearing_fit", t_wo[0], tg.BEARING_O[1] - t_wo[0])              # the well: outer bearing, cap, sensor, from outside
    cut += tool(a, cyl, 0, 0, 39.0, tg.BEARING_O[1], tg.BEARING_I[0] - tg.BEARING_O[1])               # a ledge of 1 mm behind each bearing; closed all round
    cut += tool(a, cyl, 0, 0, "42 mm + bearing_fit", tg.BEARING_I[0], tg.BEARING_I[1] - tg.BEARING_I[0])   # the inner bearing, from the camera side
    cut += tool(a, poly, hull((0, 0), CAV_R, (0, SLOT_V[0]), CAV_R2), enc[0], enc[1] - enc[0])       # belt and pulleys, 1.5 mm clear
    wall = tg.MOTOR_FACE + tg.MOTOR_WALL                                                              # 29.5: where the motor screws' heads sit
    v0 = Z0 - H - 0.01
    up = [stadium(sx, SLOT_V[0] + SCREW_X, SLOT_V[1] + SCREW_X, P["m3_clear_d"]) for sx in (-SCREW_X, SCREW_X)]
    cut += tool(a, polys, up, tg.MOTOR_FACE, tg.MOTOR_WALL)                                           # the upper motor screws: slots in the wall
    pocket = box(SCREW_X - 3.2, SLOT_V[0] + SCREW_X - 3.2, SCREW_X + 3.2, SLOT_V[1] + SCREW_X + 4.7)   # their heads, and the key through the enclosure
    cut += tool(a, polys, both(pocket), wall, enc[1] - wall)                                           # 1.5 mm higher than the head needs: its roof ends inside the belt's room, no wedge
    cut += tool(a, polys, both(box(SCREW_X - 3.2, 45.5 - H, SCREW_X - 1.8, SLOT_V[0] + SCREW_X - 3.19)), enc[0] - 0.01, enc[1] - enc[0] + 0.01)   # where the hood's roof under that pocket would end in a knife edge
    low = SLOT_V[1] - SCREW_X                                                                          # the lower screws ride up T-slots that are open below:
    cut += tool(a, polys, both(box(SCREW_X - 1.7, v0, SCREW_X + 1.7, low + 1.7)), tg.MOTOR_FACE, tg.MOTOR_WALL)   # they are in the motor before it goes in
    cut += tool(a, polys, both(box(SCREW_X - 3.2, v0, SCREW_X + 3.2, low + 3.2)), wall, t_wi[1] - wall)   # their heads stand in the hood (second review S3)
    hh, top = tg.HOOD_HALF, tg.HOOD_TOP - 2.6 - H                                                     # the hood's inside: pulley, hub, shaft tip and the lower screws' heads
    cut += tool(a, poly, [(-hh, v0), (hh, v0), (hh, top - 10.4), (hh - 8.66, top), (-hh + 8.66, top), (-hh, top - 10.4)], t_wi[1] - 0.01, tg.HOOD_T[0] - t_wi[1] + 0.01)
    cut += tool(a, polys, both(box(SCREW_X - 2.2, 49.0 - H, SCREW_X + 2.2, tg.HOOD_TOP - H + 0.01)), tg.COVER[0], 7.6)   # grooves in the hood's roof: the key to the upper screws at the low end
    notch = box(SCREW_X - tg.KEY_NOTCH[0] / 2, v0, SCREW_X + tg.KEY_NOTCH[0] / 2, tg.KEY_NOTCH[1] - H)   # a key to each lower screw: through the hood's front wall,
    cut += tool(a, polys, both(notch), tg.HOOD_T[0] - 0.01, tg.HOOD_T[1] - tg.HOOD_T[0] + 0.02)        # from the bay
    ridge = ((CHE - CHX) / 2, tg.BOX_Z[1] - H)                                                         # the motor room's gable
    cut += tool(a, poly, [(-CHX, tg.MOTOR_ROOF - 0.01 - H), (CHE, tg.MOTOR_ROOF - 0.01 - H), ridge], tg.y_of(Y_CB), Y_CB - Y_M)
    pl = PILLAR[1] - H                                                                                 # the bay's room: three walls, open in front and above, a pillar in each lower corner
    room = [(-PILLAR[0], v0), (PILLAR[0], v0), (PILLAR[0], pl), (BAY_X, pl), (BAY_X, BLOCK_TOP - H + 0.01), (-BAY_X, BLOCK_TOP - H + 0.01), (-BAY_X, pl), (-PILLAR[0], pl)]
    cut += tool(a, poly, room, tg.y_of(by2), by2 - by1 + 0.01)
    cut += tool(a, discs, [(x, z - H) for x, z in LID_FRONT], "insert_hole_d", tg.y_of(by1), "-insert_depth")
    cut += tool(a, poly, box(-13.2, -31.2, 13.2, 31.2), t_wo[0], tg.LID[0] + 4.6 - t_wo[0])           # the sensor seat's ears and the lid, sunk
    cut += tool(a, poly, GROOVE_S, t_wo[0], 5.0)                                                      # the sensor's wires, out to the arm's east side: no opening in the box (K1)
    cut += tool(a, discs, EAR_SCREWS, "insert_hole_d", tg.LID[0] + 4.6, "insert_depth")
    cut += tool(a, discs, [polar(tg.STOP_PCD_R, s) for s in STOP_INSERTS], "insert_hole_d", tg.STOP_RIM_T[1], "-insert_depth")
    cut += tool(a, discs, COVER_SCREWS, "insert_hole_d", enc[1], "-insert_depth")
    for shape in both(teardrop(58.5, 62.5, -1.5, 2.0)):                                               # the tie holes: lugs, eyes, fins
        cut += tool(a, poly, shape, 32.5, 6.0)
    for x0, x1, v, (t0, t1) in EYES:
        cut += tool(a, poly, teardrop(x0 + 1.6, x1 - 1.6, v + 0.01, 2.5), t0 - 0.1, t1 - t0 + 0.2)
    for zb in FINS:
        cut += tool(a, poly, teardrop(BE + 0.9, BE + 3.9, zb + 8.5 - H, 2.5), -4.1, 3.2)
    move(a, add + cut)
    combine(a, main, add, JOIN)
    combine(a, a.comp.bRepBodies.item(0), cut, CUT)
    a.body = a.comp.bRepBodies.item(0)

    # --- world frame, cut away ---
    poly(a, box(-CHX, Y_M, CHE, Y_CB), W(Z0), tg.MOTOR_ROOF - Z0, CUT)                  # the motor's room, open below: the motor goes in from there, then the sole closes it
    top = SLOT_V[1] + H                                                                 # the motor's axis at its highest
    poly(a, box(-tg.SLIT_W / 2, Y_F[0], tg.SLIT_W / 2, Y_M), W(Z0), top + tg.SLIT_W / 2 - Z0, CUT)   # the slit for its shaft, behind the hood
    poly(a, box(-11.5, Y_M - 2.2, 11.5, Y_M), W(Z0), top + 11.5 - Z0, CUT)              # and a recess for the boss on its face
    wy = tg.WIRE_NOTCH[2]                                                               # the motor's wires: through a notch under the east wall into a groove under porch and block,
    poly(a, box(CHE - 0.01, wy[0], tg.DUCT_X + tg.DUCT[0], wy[1]), W(Z0), tg.WIRE_NOTCH[1] - Z0, CUT)   # open below until the sole is on
    poly(a, box(tg.DUCT_X, by2 - 0.01, tg.DUCT_X + tg.DUCT[0], wy[1]), W(Z0), tg.DUCT[1], CUT)
    holes(a, tg.JOINT, "insert_hole_d", W(Z0), "insert_depth")                         # the joint's inserts, pressed in from below
    holes(a, tg.PINS, tg.PIN_D + 0.2, W(Z0), tg.PIN_L / 2 + 0.3)
    c = 3.0                                                                             # the room's north-east corner, filled: 2.7 mm of wall behind the back corner's chamfer
    poly(a, [(CHE + 0.01, Y_CB - c), (CHE + 0.01, Y_CB + 0.01), (CHE - c, Y_CB + 0.01)], W(Z0), 66.4 - Z0, JOIN)
    for s in (1, -1):                                                                   # 1.8 mm of wall between each of the lid's upper inserts and the bay, on the pillar
        poly(a, box(min(s * 36.0, s * 41.0), by2 - 1.0, max(s * 36.0, s * 41.0), by2 + 0.01), W(PILLAR[1] - 0.01), BLOCK_TOP - PILLAR[1] + 0.01, JOIN)
    holes(a, LID_TOP, "insert_hole_d", W(BLOCK_TOP), "-insert_depth")                  # the bay lid's upper screws
    return a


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
    poly(seat, box(11.69, -2.5, 21.0, 2.5), lid_t[1], 3.0, CUT)                # the wires' way out: east, into the groove in the arm's back face (second review K1)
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
    bay = Part(root, "print_tilt_bay_lid")                                    # an L: closes the bay in front and above; four screws; printed front leg down
    t0, th, zt = tg.y_of(by1), by1 - by0, BLOCK_TOP + LID_T - H
    poly(bay, box(-BLOCK_X, Z0 + 0.2 - H, BLOCK_X, zt), t0, th, NEW)
    poly(bay, box(-BLOCK_X, BLOCK_TOP - H, BLOCK_X, zt), tg.y_of(by2), by2 - by1 + 0.01, JOIN)
    polys(bay, both(box(EAR_X, BLOCK_TOP - H, BLOCK_X, zt)), tg.y_of(by2 + EAR_Y), EAR_Y + 0.01, JOIN)   # an ear over the block's top for each upper screw
    polys(bay, both(box(tg.NOTCH_X[0], BLOCK_TOP - H - 0.01, tg.NOTCH_X[1], zt + 0.01)), tg.y_of(by2) - 0.01, 6.41, CUT)   # the wires leave through notches open to the rear (S7)
    polys(bay, both(box(SCREW_X - tg.KEY_NOTCH[0] / 2, Z0 - H, SCREW_X + tg.KEY_NOTCH[0] / 2, tg.KEY_NOTCH[1] - H)), t0, th, CUT)   # the key to the lower motor screws goes through it
    polys(bay, both(box(SCREW_X - 2.2, 49.0 - H, SCREW_X + 2.2, zt + 0.01)), tg.y_of(by2) - 0.01, by2 - by0 + 0.02, CUT)   # and the one to the upper screws, at the travel's low end, over it
    holes(bay, [(x, z - H) for x, z in LID_FRONT], "m3_clear_d", t0, th)
    move(bay, [bay.body])
    countersink(bay, by0, 2)
    holes(bay, LID_TOP, "m3_clear_d", W(BLOCK_TOP), LID_T)
    chamfer(bay, 1.3, lambda r, cx, cy, cz: abs(r - P["m3_clear_d"] / 2) < 1e-3 and abs(cz - BLOCK_TOP - LID_T) < 1e-3, 2)

    t0, th = tg.COVER[0], tg.COVER[1] - tg.COVER[0]
    ear = arc(44.0, tg.STOP_RIM_R[1] - 0.2, POSTS[0] - 4.0, -37.0, 6)
    hx = tg.HOOD_HALF + tg.HOOD_WALL + 0.3                                    # it ends on the block's top and stands over the hood
    for i, away in enumerate((box(-80.0, -100.0, 0.15, 60.0), box(-0.15, -100.0, 80.0, 60.0))):   # flat, in two halves that slide out sideways under the mount: two countersunk screws each (TLT-31, B7)
        cov = Part(root, f"print_tilt_belt_cover_{i + 1}")
        polys(cov, [hull((0, 0), ENC_R - 0.2, (0, SLOT_V[0]), ENC_R2 - 0.2)] + both(BUMP) + both(ear), t0, th, NEW)
        cyl(cov, 0, 0, bp.COVER_HOLE_D, t0, th, CUT)                          # round the mount's boss
        polys(cov, [box(-60.0, -H, 60.0, BLOCK_TOP + 0.3 - H), box(-hx, -H, hx, tg.HOOD_TOP + 0.3 - H)], t0, th, CUT)
        polys(cov, [box(sx - 2.2, BLOCK_TOP - H, sx + 2.2, SLOT_V[1] + SCREW_X + 2.2) for sx in (-SCREW_X, SCREW_X)], t0, th, CUT)   # the key to the upper motor screws: the cover stays on
        poly(cov, away, t0, th, CUT)
        holes(cov, [pt for pt in COVER_SCREWS if (pt[0] > 0) == (i == 0)], "m3_clear_d", t0, th)
        move(cov, [cov.body])
        countersink(cov, FRONT_Y, 2)

    for i, a in enumerate(STOP_AT):                                           # two blocks on the rim's face, each on two screws (TLT-08)
        b = Part(root, f"print_tilt_stop_block_{i + 1}")
        t0, th = tg.STOP_BLOCK_T[0], tg.STOP_BLOCK_T[1] - tg.STOP_BLOCK_T[0]
        poly(b, arc(tg.STOP_RIM_R[0] + 1.2, tg.STOP_RIM_R[1], a - tg.STOP_BLOCK_HALF, a + tg.STOP_BLOCK_HALF, 8), t0, th, NEW)
        pts = [polar(tg.STOP_PCD_R, a - 7.5), polar(tg.STOP_PCD_R, a + 7.5)]
        holes(b, pts, "m3_clear_d", t0, th)
        holes(b, pts, 6.2, t0 + th, -3.6)                                     # M3 x 10: 4.6 mm of block under the head, 5.4 in the insert
        move(b, [b.body])


def build_mount(root):
    """The clamp's mount on the pulley's face, the clamp plate on it and the cable clamp's bar, at tilt 0 (TLT-21, TLT-38)."""
    m = Part(root, "print_tilt_clamp_mount")                                  # symmetric in x: the same part for either hand
    t0, t1, face = tg.MOUNT[0], tg.MOUNT[1], tg.FACE
    mx, mv = MOUNT_HALF
    half = tg.STOP_TAB_HALF
    poly(m, box(-mx, -MOUNT_LO, mx, mv), t0, t1 - t0, NEW)
    polys(m, [arc(mv - 2.0, tg.STOP_RIM_R[1], 90 - half, 90 + half, 4), box(-LOBE[0], -LOBE[1], LOBE[0], -MOUNT_LO + 0.01)], t0, t1 - t0, JOIN)   # the finger's root above, the cable clamp's lobe below
    back = tg.STOP_RIM_T[1] + tg.STOP_TAB_GAP
    poly(m, arc(tg.STOP_TAB_R + 0.05, tg.STOP_RIM_R[1], 90 - half, 90 + half, 12), back, t0 - back, JOIN)   # the stop finger, back over the rim to the blocks (TLT-08)
    cyl(m, 0, 0, tg.MOUNT_BOSS_D, face, t0 - face, JOIN)                      # the boss, through the cover's hole onto the shaft's collar
    cyl(m, 0, 0, "yoke_spigot_d", face - 1.0, 1.0, JOIN)
    cyl(m, 0, 0, "clamp_plate_d + 0.4 mm", t1, -tg.PLATE_BOSS, CUT)           # the clamp plate's boss sits in here, centred
    holes(m, SIX, "m3_clear_d", face, PLATE_BACK - face)                      # M3 x 10 DIN 7991, flush in the pocket's floor: 5.6 mm of mount, 4.4 in the insert
    holes(m, [polar(tg.TIE_R, a) for a in tg.TIES], "key_hole_d", face - 1.0, PLATE_BACK - face + 1.0)   # a 2.5 mm key to the tie screws: preload with the mount on (TLT-16)
    holes(m, CORNERS + CARRIER + CLAMP_SCREWS + STOP_INS, "insert_hole_d", t0, t1 - t0)   # inserts pressed in from the front, through the plate
    polys(m, [box(s * GROOVE_X - GROOVE[0] / 2, -LOBE[1], s * GROOVE_X + GROOVE[0] / 2, -mv - 1.0) for s in (1, -1)], t1, -GROOVE[1], CUT)   # the cable clamp's grooves (TLT-36)
    move(m, [m.body])
    countersink(m, tg.y_of(PLATE_BACK), 6)

    p = Part(root, "print_tilt_clamp_plate")                                  # takes the clamp's own threads from behind; goes on a quarter turn round as well (A10)
    hs = tg.PLATE_SQ / 2
    cyl(p, 0, 0, "clamp_plate_d", PLATE_BACK, tg.PLATE_BOSS, NEW)
    poly(p, box(-hs, -hs, hs, hs), t1, tg.PLATE_FLANGE, JOIN)
    th = tg.PLATE_BOSS + tg.PLATE_FLANGE
    holes(p, [(0.0, 0.0)], "clamp_centre_hole_d", PLATE_BACK, th)
    holes(p, [(0.0, 0.0)], 17.5, PLATE_BACK, HEAD38)                          # the 3/8" screw's head, from behind: its tip ends 1.1 mm short of the bracket (B5)
    holes(p, SIDE, "clamp_side_hole_d", PLATE_BACK, th)
    holes(p, SIDE, 11.6, PLATE_BACK, HEAD14)                                  # the 1/4" screws' heads: 5.5 mm of thread in the clamp
    holes(p, CORNERS, "m3_clear_d", t1, tg.PLATE_FLANGE)
    move(p, [p.body])

    k = Part(root, "print_tilt_cable_clamp")                                  # a bar over the lobe's grooves, drawn over a cable of 6 mm
    k0 = t1 + 6.0 - 2 * GROOVE[1]
    poly(k, box(-LOBE[0], -LOBE[1] + 1.0, LOBE[0], -mv - 1.0), k0, 6.0, NEW)
    polys(k, [box(s * GROOVE_X - GROOVE[0] / 2, -LOBE[1], s * GROOVE_X + GROOVE[0] / 2, -mv) for s in (1, -1)], k0, GROOVE[1], CUT)
    holes(k, CLAMP_SCREWS, "m3_clear_d", k0, 6.0)
    move(k, [k.body])

    b = Part(root, "print_tilt_bracket_stop")                                 # TLT-23, jaws upright: a foot under the bracket's lower end, so it cannot drop out of a
    (x0, x1), (v0, v1, v2, v3), (s1, s2, s3) = STOP_X, STOP_V, STOP_T         # loosened clamp. Two M3 x 25 in one slot: it slides 10 mm up and down to meet the bracket
    polys(b, [box(x0, v0, x1, v3), box(0.0, v0, x0, v1), box(0.0, v1, 12.0, v1 + 10.0)], s2, s3 - s2, NEW)   # a leg down from the block, an arm under the keys' way to the motor screws, and the foot
    poly(b, box(x0, v2, x1, v3), s1, s2 - s1, JOIN)                           # the block on the mount's face
    poly(b, stadium(41.0, -35.0, -15.0, P["m3_clear_d"]), s1, s3 - s1, CUT)
    move(b, [b.body])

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
    for what, pts in (("clamp plate", CORNERS), ("carrier", CARRIER), ("cable clamp", CLAMP_SCREWS), ("bracket stop", STOP_INS)):
        for x, v in pts:
            turning.append((f"insert {what} at {x:+.1f}, {v:+.1f}", t_insert(x, v, t1 - 0.15, -1)))
    for v in (-30.0, -20.0):
        turning.append((f"bracket stop M3x25 ISO 7380 at {v:+.0f}", join(rod(tp(41.0, v, STOP_T[2] - 25.0), tp(41.0, v, STOP_T[2]), 3.0), rod(tp(41.0, v, STOP_T[2]), tp(41.0, v, STOP_T[2] + 1.65), 5.7))))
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
    cs += [(f"clamp 1/4-20 x 3/8 button head at {x:+.1f}, {v:+.1f}", join(rod(tp(x, v, PLATE_BACK + HEAD14 - 3.4), tp(x, v, PLATE_BACK + HEAD14), 11.1), rod(tp(x, v, PLATE_BACK + HEAD14), tp(x, v, PLATE_BACK + HEAD14 + 9.5), 6.2))) for x, v in SIDE]
    cs += [("clamp 3/8-16 x 1/2 button head, centre", join(rod(tp(0, 0, PLATE_BACK + 0.1), tp(0, 0, PLATE_BACK + HEAD38), 16.7), rod(tp(0, 0, PLATE_BACK + HEAD38), tp(0, 0, PLATE_BACK + HEAD38 + 12.7), 9.4)))]
    add("koop_tilt_turning_clamp_screws", cs)

    # --- what does not ---
    fixed = []
    for a, (x, yy) in zip(tg.YOKE_ANGLES, SIX):
        fixed.append((f"foot M3x12 DIN 912 at {a}", join(rod(wp(x, yy, HEAD_TOP - 12.0), wp(x, yy, HEAD_TOP), 3.0), rod(wp(x, yy, HEAD_TOP), wp(x, yy, HEAD_TOP + 3.0), 5.5))))
    for x, yy in tg.JOINT:
        fixed.append((f"joint M3x20 DIN 7991 at {x:+.1f}, {yy:.1f}", join(rod(wp(x, yy, UNDER + 1.35), wp(x, yy, UNDER + tg.JOINT_SCREW), 3.0), rod(wp(x, yy, UNDER), wp(x, yy, UNDER + 1.35), 5.7, 3.0))))
        fixed.append((f"insert joint at {x:+.1f}, {yy:.1f}", rod(wp(x, yy, Z0 + 0.05), wp(x, yy, Z0 + 5.75), P["insert_hole_d"] - 0.1, bore=3.1)))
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
            fixed.append((f"stop M3x10 DIN 912 at {a + da:.1f}", t_screw(*polar(tg.STOP_PCD_R, a + da), tg.STOP_BLOCK_T[1] - 3.6, 10.0)))
    for x, v in EAR_SCREWS:
        fixed.append((f"lid M3x10 DIN 7991 at {x:+.0f}, {v:+.1f}", t_flat(x, v, tg.LID[0], 10.0)))
        fixed.append((f"insert lid at {x:+.0f}, {v:+.1f}", t_insert(x, v, tg.LID[0] + 4.6, 1)))
    lid_t = tg.y_of(tg.BAY_Y[0])
    for x, z in LID_FRONT:
        fixed.append((f"bay lid M3x6 DIN 7991 front at {x:+.1f}", t_flat(x, z - H, lid_t, 6.0)))
        fixed.append((f"insert bay lid front at {x:+.1f}", t_insert(x, z - H, tg.y_of(tg.BAY_Y[1]), -1)))
    zl = BLOCK_TOP + LID_T
    for x, yy in LID_TOP:
        fixed.append((f"bay lid M3x6 DIN 7991 top at {x:+.1f}", join(rod(wp(x, yy, zl - 6.0), wp(x, yy, zl - 1.25), 3.0), rod(wp(x, yy, zl - 1.25), wp(x, yy, zl), 3.0, 5.5))))
        fixed.append((f"insert bay lid top at {x:+.1f}", rod(wp(x, yy, BLOCK_TOP - 5.75), wp(x, yy, BLOCK_TOP - 0.05), P["insert_hole_d"] - 0.1, bore=3.1)))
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
    cw_, cl_, cb_, ct_ = tg.CAMERA
    add("ref_tilt_camera", [(f"camera {cw_:.0f} wide, {cl_:.0f} long (ASSUMED size), on the bracket", brick(-cl_ / 2, port, H - cb_, cl_ / 2, tg.CAMERA_Y, H + ct_))])
    ld, l0, l1 = tg.LENS
    add("ref_tilt_lens", [(f"lens of {ld:.0f} mm, its side flush with the camera's near side (TLT-24)", rod(wp(-l0, tg.CAMERA_Y - ld / 2, H), wp(-l1, tg.CAMERA_Y - ld / 2, H), ld))])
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
    yb = (tg.BAY_Y[1] + tg.BAY_Y[2]) / 2
    stations = [
        ("1 in the pan bore, upright, the wires of five cables behind it", join(slab((0, -1.5, -3.0), (1, 0, 0), (0, 0, 1), (pw, pl, pt)), slab((0, pt / 2 - 1.5 + area / 18.0, -3.0), (1, 0, 0), (0, 0, 1), (9.0, pl, area / 9.0)))),
        ("2 turning from the bore into the channel under its roof, 45 degrees, the plug alone", slab((0, 0.6, 1.0), (1, 0, 0), (0, k, k), (pw, pl, pt))),
        ("3 flat in the channel under the swing, the wires beside it", flat(7.5, pt / 2 + 0.2)),
        ("4 between the north foot screws, the wires over it", join(slab((0, tg.BAY_Y[1] + 5.5, pt / 2 + 0.2), (1, 0, 0), (0, 1, 0), (pw, pl, pt)), slab((0, tg.BAY_Y[1] + 5.5, pt + 0.2 + area / 18.0), (1, 0, 0), (0, 1, 0), (9.0, pl, area / 9.0)))),
        ("5 in the bay, under where the pairs lie", slab((0, yb, 21.0), (0, 1, 0), (1, 0, 0), (pw, pl, pt))),
    ]
    add("ref_tilt_plug", stations)
    px, py, pz = tg.PAIR
    yc = (tg.BAY_Y[1] + tg.BAY_Y[2]) / 2
    add("ref_tilt_pairs", [(f"pair {i + 1} of 6, {px:.0f} x {py:.0f} x {pz:.0f} (ASSUMED size)", slab((cx, yc, zc), (1, 0, 0), (0, 1, 0), (px, py, pz))) for i, (cx, zc) in enumerate(tg.PAIRS_AT)])
    # the wires that lie still, each laid in its own step of the build notes (TLT-42)
    add("ref_tilt_wires", [(f"{name}: {dia:.1f} mm, laid at {step}", tube([legs[0][0]] + [leg[1] for leg in legs], dia)) for name, dia, step, _, legs in tg.WIRE_RUNS])
    # the loops as they lie with the mount at +90 (nose up) and -90 degrees: one cable each, from tilt_geom.loops(). The 16 wires: from the tie lug on
    # the stop rim to the carrier on the lens side. The camera's cables: from the mount's cable clamp to the eye on the hood. Drawn to show room and length
    for name, up in (("ref_tilt_loop_up", True), ("ref_tilt_loop_down", False)):
        w, c = tg.loops(up)
        add(name, [("16 wires, 6 mm, mount at %+d" % (90 if up else -90), tube(w, 6.0)), ("camera cables, 8 mm, mount at %+d" % (90 if up else -90), tube(c, tg.CABLE_D[1]))])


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
    build_sole(root)
    build_arm(root)
    build_axis(root)
    build_mount(root)
    refs(root)
    app.activeViewport.fit()


def build():
    bp.build()
    build_tilt()
