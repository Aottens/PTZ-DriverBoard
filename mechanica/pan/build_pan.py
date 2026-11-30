"""Builds the pan stage (specs/modules/pan.md) on top of the base shell, in the active, empty Fusion design.

Run inside Fusion: exec this file with HERE set to its folder, then call build(). It first builds the base
(mechanica/base/build_base.py) and then the pan stage on its rim. Sizes in mm; x east, y north, and ZR below is
the height above the shell's rim.

The stack, from the rim up: the deck with the lower bearing and the motor hanging from it; a spacer, the drive
pulley and the stop disc on the shaft; a frame (top plate on two legs) with the upper bearing; and above the frame
the shaft's own 60T teeth, which drive the sensor pulley through a 1:1 belt, under the flange for the yoke.
Three M3 x 50 screws through the shaft's wall pull a cap against the lower bearing: they preload both bearings,
and they are the steel that carries bending in the printed shaft.

print_pan_* are printed, koop_pan_* are bought, ref_pan_* are references. Loose copies stand at x = LOOSE_X.
"""
import math
import os
import types

import adsk.core
import adsk.fusion


def _load(path, name):
    m = types.ModuleType(name)
    m.__dict__["HERE"] = os.path.dirname(path)
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), m.__dict__)
    return m


bb = _load(os.path.join(HERE, "..", "base", "build_base.py"), "build_base")  # noqa: F821 (HERE is set by the caller)
rig = _load(os.path.join(HERE, "..", "rig", "build_rig.py"), "build_rig")  # noqa: F821
Part, P, NEW, JOIN, CUT, VI, P3, cm, polar = bb.Part, bb.P, bb.NEW, bb.JOIN, bb.CUT, bb.VI, bb.P3, bb.cm, bb.polar

# name, mm, comment: added to the base's user parameters
PARAMS = [
    ("bearing_fit", 0.15, "Added to the 42 mm seats of the 6806 bearings"),
    ("shaft_d", 29.9, "Shaft journal: slides through a 30 mm bearing bore"),
    ("cable_bore_d", 16.0, "Free bore of the shaft, for the cables"),
    ("sensor_journal_d", 8.0, "Plain journal of the sensor pulley"),
    ("sensor_journal_fit", 0.15, "Added to the bore that journal runs in: more lets the magnet lean off-centre"),
]
KEY_FIT = 0.3          # per side, between the shaft's three grooves and the tabs in pulley, spacer and stop disc

# --- Heights above the rim ---
DECK = (0.0, 8.0)
MOTOR_FACE = 3.0       # the motor's face is this far inside the deck; the base shell was drawn for it
BEARING_L = (0.0, 7.0)
SPACER = (7.0, 9.5)
PULLEY = (9.5, 20.5)   # belt plane at 15
DISC = (20.5, 22.8)    # the stop disc, and its hub up to the upper bearing
HUB_TOP = 25.3         # 0.2 short of the bearing: the stack between the bearings is loose, the screws load the bearings
PLATE = (23.5, 32.5)
BEARING_U = (25.5, 32.5)
SHAFT_END = 1.0        # the shaft stops 1 mm short of the cap, so the cap presses on the bearing and not on the shaft
BOSS = (32.5, 33.3)
TEETH = (33.3, 41.0)   # the shaft's 60T ring, for the sensor belt: the plate guards it below, the flange above
FLANGE = (41.0, 49.8)
S_TEETH = (33.7, 40.0) # the sensor pulley: 1 mm under the flange it reaches under, on a flange of its own
RING_D = 33.0          # what touches a bearing's inner ring: inside its outer diameter of about 33.7
CAP = (-4.6, -0.6)
IDLER = (10.75, 19.25)  # two F623 with a 0.5 mm shim
# --- Plan ---
MOTOR_Y, TRAVEL_OUT, TRAVEL_IN = -55.7, 1.5, 0.5
MOTOR_SQ, MOTOR_DIAG = 42.3, 54.0
IDLERS = [(-12.2, -48.6), (12.2, -48.6)]   # mechanica/belts.py, the 7.5:1 set-up
LEG_R, LEGS = (43.0, 51.0), [(-40, 70), (110, 220)]   # as far north as the sensor carriage allows; the south is the belt's
LEG_SCREWS = [-30, 0, 30, 60, 120, 150, 180, 210]
LEG_SCREW_R = 47.0
PLATE_R = 55.0
GROOVES, TIES, YOKE = [90, 210, 330], [30, 150, 270], [0, 60, 120, 180, 240, 300]
GROOVE_W, GROOVE_R = 5.2, 12.95
TIE_R, YOKE_R, FLANGE_D = 12.0, 25.0, 62.0
CENTRE_D, CENTRE_H = 20.0, 1.2             # a recess at the bore's mouth that centres the yoke's spigot (PAN-19)
STOP_R, STOP_TOOTH, STOP_BLOCK = (36.0, 41.0), 6.0, 4.0   # half angles: together 20 degrees, so 340 of travel
STOP_BLOCK_Z = 21.1                        # the block ends 0.6 mm above the pulley
STOP_AT = 0.0                              # the block is on the east leg, joined to leg and plate; the tooth starts opposite
SENSOR_Y, SENSOR_TRAVEL = 45.0, 1.0        # 60T to 60T on a 210 mm belt
CARRIAGE_W = 13.0                          # half width
LOOSE_X = 330.0                            # beyond the base's own fit test
# --- Cover (PAN-27..30) ---
COVER = (8.5, 50.3, 51.9)                  # lower edge, 0.5 above the deck: the posts set the height; under the lid; top
COVER_WALL, COVER_INNER = 2.0, 1.6         # the round wall; the walls round the two recesses
COVER_POSTS, COVER_POST_R = [45, 135, 225, 315], 47.0   # on the frame's plate
COVER_HOLE_D = 66.0                        # round the flange, and the yoke's boss
COVER_POST_D = 9.6                         # 1.7 mm of wall round the screw head's seat
COVER_SKIN = 1.2                           # what is left of the wall outside the sensor carriage's foot
COVER_TUBE = (17.0, 9.4)                   # lower end and diameter of the guides over the rim screws: a head can rise 6 mm


def Z(zr):
    return "rim_z" if zr == 0 else (f"rim_z + {zr} mm" if zr > 0 else f"rim_z - {-zr} mm")


def poly(part, pts, z, h, op):
    sk = part.sketch(Z(z))
    part.poly(sk, pts)
    return part.extrude(sk, h, op)


def polys(part, shapes, z, h, op):
    sk = part.sketch(Z(z))
    for pts in shapes:
        part.poly(sk, pts)
    return part.extrude(sk, h, op)


def cyl(part, x, y, d, z, h, op):
    sk = part.sketch(Z(z))
    part.circle(sk, x, y, d)
    return part.extrude(sk, h, op)


def holes(part, pts, d, z, h):
    sk = part.sketch(Z(z))
    for x, y in pts:
        part.circle(sk, x, y, d)
    return part.extrude(sk, h, CUT)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def arc(r0, r1, a0, a1, n=24, cx=0.0, cy=0.0):
    out = [(cx + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return out + [(cx + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), cy + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]


def stadium(x, y0, y1, d, n=10):
    """A hole of diameter d that can move from y0 to y1."""
    r = d / 2
    return [(x + r * math.cos(math.radians(180 + 180 * i / n)), y0 + r * math.sin(math.radians(180 + 180 * i / n))) for i in range(n + 1)] + \
           [(x + r * math.cos(math.radians(180 * i / n)), y1 + r * math.sin(math.radians(180 * i / n))) for i in range(n + 1)]


def radial(angle, r0, r1, w, cx=0.0, cy=0.0):
    t = math.radians(angle)
    u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    return [(cx + r * u[0] + k * w / 2 * v[0], cy + r * u[1] + k * w / 2 * v[1]) for r, k in ((r0, -1), (r1, -1), (r1, 1), (r0, 1))]


def gt2(teeth, cx=0.0, cy=0.0):
    """The rig's simplified GT2 tooth form (mechanica/rig/build_rig.py), as points."""
    outer = teeth / math.pi - rig.PLD
    pts = []
    for k in range(teeth):
        centre = 2 * math.pi * k / teeth
        for t in (-1.0, -0.7, -0.35, 0.0, 0.35, 0.7, 1.0):
            r, a = outer - rig.GROOVE_D * math.sqrt(max(0.0, 1 - t * t)), centre + rig.GROOVE_W * t / outer
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def keyed_bore(part, cx, cy, z, h):
    """A bore that slides on the shaft, with three tabs for the shaft's grooves."""
    cyl(part, cx, cy, "shaft_d + 0.4 mm", z, h, CUT)
    polys(part, [radial(a, GROOVE_R + KEY_FIT, P["shaft_d"] / 2 + 1.5, GROOVE_W - 2 * KEY_FIT, cx, cy) for a in GROOVES], z, h, JOIN)


def shaft_grooves(part, cx, cy, z, h):
    polys(part, [radial(a, GROOVE_R, 17.0, GROOVE_W, cx, cy) for a in GROOVES], z, h, CUT)


def motor_outline(grow, y_out, y_in):
    """The motor's square with its chamfered corners, grown, over its travel."""
    a, c = MOTOR_SQ / 2 + grow, MOTOR_DIAG / math.sqrt(2) + grow * math.sqrt(2)
    k = c - a   # where the chamfer meets a side
    return [(-k, y_out - a), (k, y_out - a), (a, y_out - k), (a, y_in + k), (k, y_in + a), (-k, y_in + a), (-a, y_in + k), (-a, y_out - k)]


def recesses(D):
    """What is cut away above the shell's two recesses, east then west: (side, |x| it starts at, y0, y1)."""
    bx = {b["ref"]: b for b in D["boxes"]}
    jy, uy = [(bx[r]["xy"][1] + bx[r]["xy"][3]) / 2 for r in ("A202", "A201")]
    edge = P["board_half_w"] + P["pcb_gap"] + P["recess_wall_t"]
    return [(1, edge, jy + bb.RECESS["east"][0], jy + bb.RECESS["east"][1]), (-1, edge, uy + bb.RECESS["west"][0], uy + bb.RECESS["west"][1])]


def recess_box(side, x, y0, y1, far=95.0):
    return box(min(side * x, side * far), y0, max(side * x, side * far), y1)


def build_deck(root, D):
    d = Part(root, "print_pan_deck")
    y_out, y_in = MOTOR_Y - TRAVEL_OUT, MOTOR_Y + TRAVEL_IN
    cyl(d, 0, 0, "base_od", 0, DECK[1], NEW)
    # open above the two recesses, closed above the USB slot in the west recess's wall (PAN-04)
    polys(d, [recess_box(*r) for r in recesses(D)], 0, DECK[1], CUT)
    cyl(d, 0, 0, "42 mm + bearing_fit", 0, BEARING_L[1], CUT)          # lower bearing, from below, under a 1 mm lip
    cyl(d, 0, 0, 39.0, 0, DECK[1], CUT)
    poly(d, motor_outline(0.5, y_out, y_in), 0, MOTOR_FACE, CUT)
    shapes = [stadium(0.0, y_out, y_in, 23.0)] + [stadium(sx, y_out + sy, y_in + sy, P["m3_clear_d"]) for sx in (-15.5, 15.5) for sy in (-15.5, 15.5)]
    polys(d, shapes, 0, DECK[1], CUT)
    r_rim = P["base_od"] / 2 - P["wall_t"] - bb.BOSS_R_IN
    holes(d, [polar(r_rim, a) for a in bb.BOSS_ANGLES], "m3_clear_d", 0, DECK[1])
    holes(d, [polar(LEG_SCREW_R, a) for a in LEG_SCREWS], "m3_clear_d", 0, DECK[1])
    holes(d, [polar(LEG_SCREW_R, a) for a in LEG_SCREWS], 6.2, 0, 3.2)                      # heads flush underneath
    holes(d, IDLERS, 9.3, DECK[1], -1.0)                                                    # seats for the idlers' lower spacers
    holes(d, IDLERS, 3.6, 0, DECK[1])                                                       # and room for their bolts' tips
    holes(d, [(-8.0, 77.0), (8.0, 77.0)], "insert_hole_d", DECK[1], "-insert_depth")        # the sensor carriage
    # underneath: a tab that holds the fan down, and three arches to tie the cables to
    fy = recesses(D)[1][3] + P["recess_wall_t"] + P["fit_clr"]
    poly(d, box(bb.FAN_X - 3.0, fy + 10.0, bb.FAN_X + 3.0, fy + 20.0), 0, -(P["interior_h"] - bb.FAN_LIFT - bb.FAN[0] - 0.3), JOIN)
    for cx, cy in ((-28.0, 6.0), (32.0, 10.0), (49.5, 31.0)):   # west over the MCU module; east between the fuses and up the east edge
        polys(d, [box(cx - 2.5, cy - 5.4, cx + 2.5, cy - 3.0), box(cx - 2.5, cy + 3.0, cx + 2.5, cy + 5.4)], 0, -4.0, JOIN)
        poly(d, box(cx - 2.5, cy - 5.4, cx + 2.5, cy + 5.4), -4.0, 1.6, JOIN)
    return d


def chamfer_bore(part, z_list, size=0.6):
    """Breaks the cable bore's edge at the given heights above the rim (PAN-11)."""
    edges = adsk.core.ObjectCollection.create()
    for e in part.body.edges:
        g = e.geometry
        if g.curveType == adsk.core.Curve3DTypes.Circle3DCurveType and abs(g.radius - cm(P["cable_bore_d"] / 2)) < 1e-4 and any(abs(g.center.z - cm(P["rim_z"] + z)) < 1e-4 for z in z_list):
            edges.add(e)
    assert edges.count == len(z_list), f"{part.comp.name}: {edges.count} bore edges found"
    ch = part.comp.features.chamferFeatures.createInput2()
    ch.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, VI.createByString(f"{size} mm"), False)
    part.comp.features.chamferFeatures.add(ch)


def build_cover(root, D):
    """A cup over the stage, printed lid down. It follows the deck round the two recesses and hangs on four posts."""
    c = Part(root, "print_pan_cover")
    zb, zl, zt = COVER
    ro, t = P["base_od"] / 2, COVER_INNER
    ri = ro - COVER_WALL
    cyl(c, 0, 0, "base_od", zb, zt - zb, NEW)
    cyl(c, 0, 0, f"base_od - {2 * COVER_WALL} mm", zb, zl - zb, CUT)
    cyl(c, 0, 0, COVER_HOLE_D, zl, zt - zl, CUT)
    polys(c, [recess_box(*r) for r in recesses(D)], zb, zt - zb, CUT)

    def tip(ya, yb):   # where a wall along x ends inside the round wall
        return (math.sqrt(ri ** 2 - min(abs(ya), abs(yb)) ** 2) + math.sqrt(ro ** 2 - max(abs(ya), abs(yb)) ** 2)) / 2

    for s, x, y0, y1 in recesses(D):   # a wall round each recess: back, south side, north side
        a, b = tip(y0 - t, y0), tip(y1, y1 + t)
        poly(c, [(s * (x - t), y0 - t), (s * a, y0 - t), (s * a, y0), (s * x, y0), (s * x, y1), (s * b, y1), (s * b, y1 + t), (s * (x - t), y1 + t)], zb, zl - zb, JOIN)
    posts = [polar(COVER_POST_R, a) for a in COVER_POSTS]
    for x, y in posts:
        cyl(c, x, y, COVER_POST_D, PLATE[1], zl - PLATE[1], JOIN)
    holes(c, posts, "m3_clear_d", PLATE[1], zt - 3.4 - 0.2 - PLATE[1])      # a 0.2 mm skin under each seat, so the seat prints as a bridge: drilled out after printing
    holes(c, posts, 6.2, zt, -3.4)                                          # heads under the lid's face: the yoke turns above it
    r_rim = P["base_od"] / 2 - P["wall_t"] - bb.BOSS_R_IN
    rim = [polar(r_rim, a) for a in bb.BOSS_ANGLES]
    for x, y in rim:   # a guide over each rim screw, joined to the wall: it steers the key and keeps the loosened screw in its hole (PAN-28)
        cyl(c, x, y, COVER_TUBE[1], COVER_TUBE[0], zl - COVER_TUBE[0], JOIN)
    holes(c, rim, 4.0, COVER_TUBE[0], zt - COVER_TUBE[0])                   # the key passes, the Ø5.5 head does not
    poly(c, [(-3.0, 60.0), (3.0, 60.0), (0.0, 67.0)], zt, -0.4, CUT)       # an arrow in the lid: north, over the sensor carriage
    # the sensor carriage's foot and its screw heads reach beyond the wall's inner face: a skin is left outside them
    poly(c, arc(ri - 0.1, ro - COVER_SKIN, 79.5, 100.5, 8), zb, 15.6 - zb, CUT)
    return c


def build_frame(root, D):
    f = Part(root, "print_pan_frame")
    y_out, y_in = MOTOR_Y - TRAVEL_OUT, MOTOR_Y + TRAVEL_IN
    cyl(f, 0, 0, 2 * PLATE_R, PLATE[0], PLATE[1] - PLATE[0], NEW)
    cyl(f, 0, 0, "42 mm + bearing_fit", BEARING_U[0], BEARING_U[1] - BEARING_U[0], CUT)   # upper bearing, from above, on a 2 mm ledge
    cyl(f, 0, 0, 39.0, PLATE[0], PLATE[1] - PLATE[0], CUT)
    # the motor shaft; slots for a ball-end key at an angle to the motor's inner screws, which sit under the belt; the carriage's arm
    cuts = [stadium(0.0, y_out, y_in, 22.0)] + [box(min(sx * 12.0, sx * 24.0), y_out + 13.7, max(sx * 12.0, sx * 24.0), y_in + 18.7) for sx in (-1, 1)]
    cuts.append(box(-CARRIAGE_W - 1.5, 35.0, CARRIAGE_W + 1.5, 60.0))
    g = COVER_INNER + 0.9   # flats on the plate: 0.9 mm to the cover's walls round the recesses
    cuts += [recess_box(s, x - g, y0 - g, y1 + g, 60.0) for s, x, y0, y1 in recesses(D)]
    polys(f, cuts, PLATE[0], PLATE[1] - PLATE[0], CUT)
    holes(f, [polar(COVER_POST_R, a) for a in COVER_POSTS], "insert_hole_d", PLATE[1], "-insert_depth")   # the cover's posts
    holes(f, IDLERS, "m3_clear_d", PLATE[0], PLATE[1] - PLATE[0])
    holes(f, IDLERS, 6.2, PLATE[1], -3.2)
    polys(f, [arc(LEG_R[0], LEG_R[1], a0, a1) for a0, a1 in LEGS], DECK[1], PLATE[0] - DECK[1], JOIN)
    holes(f, [polar(LEG_SCREW_R, a) for a in LEG_SCREWS], "insert_hole_d", DECK[1], "insert_depth")
    poly(f, arc(STOP_R[0] + 0.6, LEG_R[0] + 0.5, STOP_AT - STOP_BLOCK, STOP_AT + STOP_BLOCK, 6), PLATE[0], -(PLATE[0] - STOP_BLOCK_Z), JOIN)   # the stop
    return f


def build_shaft(root, cx=0.0, name="print_pan_shaft"):
    s = Part(root, name)
    cyl(s, cx, 0, FLANGE_D, FLANGE[0], FLANGE[1] - FLANGE[0], NEW)
    poly(s, gt2(60, cx), TEETH[0], TEETH[1] - TEETH[0], JOIN)
    cyl(s, cx, 0, RING_D, BOSS[0], BOSS[1] - BOSS[0], JOIN)
    cyl(s, cx, 0, "shaft_d", SHAFT_END, BOSS[0] - SHAFT_END, JOIN)
    shaft_grooves(s, cx, 0, SHAFT_END, HUB_TOP + 0.2 - SHAFT_END)
    cyl(s, cx, 0, "cable_bore_d", SHAFT_END, FLANGE[1] - SHAFT_END, CUT)
    # the yoke's centring: a short wall of Ø20 at the bore's mouth, under a 45 degree roof, so it prints flange down without support
    cyl(s, cx, 0, CENTRE_D, FLANGE[1], -CENTRE_H, CUT)
    chamfer_bore(s, [SHAFT_END])
    chamfer_bore(s, [FLANGE[1] - CENTRE_H], (CENTRE_D - P["cable_bore_d"]) / 2 - 0.1)
    ties = [(cx + x, y) for x, y in (polar(TIE_R, a) for a in TIES)]
    holes(s, ties, "m3_clear_d", SHAFT_END, FLANGE[1] - SHAFT_END)
    holes(s, ties, 5.8, FLANGE[1], -5.2)                                   # heads 2 mm under the flange's face
    yoke = [(cx + x, y) for x, y in (polar(YOKE_R, a) for a in YOKE)]
    holes(s, yoke, "insert_hole_d", FLANGE[1], "-insert_depth")            # pressed from the top face, where the yoke's screws enter: blind, 2.1 mm left under them
    return s


def build_small(root):
    cap = Part(root, "print_pan_cap")
    cyl(cap, 0, 0, 34.0, CAP[0], CAP[1] - CAP[0], NEW)   # 2 mm sideways from the nearest driver's heat sink
    cyl(cap, 0, 0, RING_D, CAP[1], -CAP[1], JOIN)        # a lip that touches the inner ring only
    cyl(cap, 0, 0, "cable_bore_d", CAP[0], -CAP[0], CUT)
    holes(cap, [polar(TIE_R, a) for a in TIES], "m3_clear_d", CAP[0], -CAP[0])
    r = (5.5 + 2 * P["fit_clr"]) / math.sqrt(3)
    # nut pockets, a flat towards the bore so the wall there is as thick as it can be
    polys(cap, [[(x + r * math.cos(math.radians(a + 30 + 60 * k)), y + r * math.sin(math.radians(a + 30 + 60 * k))) for k in range(6)] for a, (x, y) in ((a, polar(TIE_R, a)) for a in TIES)], CAP[0], 2.6, CUT)
    chamfer_bore(cap, [CAP[0]])

    sp = Part(root, "print_pan_spacer")
    cyl(sp, 0, 0, RING_D, SPACER[0], SPACER[1] - SPACER[0], NEW)
    keyed_bore(sp, 0, 0, SPACER[0], SPACER[1] - SPACER[0])

    disc = Part(root, "print_pan_stop_disc")
    cyl(disc, 0, 0, 2 * STOP_R[0], DISC[0], DISC[1] - DISC[0], NEW)
    poly(disc, arc(STOP_R[0] - 2.0, STOP_R[1], STOP_AT + 180 - STOP_TOOTH, STOP_AT + 180 + STOP_TOOTH, 6), DISC[0], DISC[1] - DISC[0], JOIN)
    cyl(disc, 0, 0, RING_D, DISC[0], HUB_TOP - DISC[0], JOIN)
    keyed_bore(disc, 0, 0, DISC[0], HUB_TOP - DISC[0])

    for i, (x, y) in enumerate(IDLERS):   # each spacer touches the bearing's inner ring only, on a 5 mm step
        lo = Part(root, f"print_pan_idler_spacer_low_{i + 1}")
        cyl(lo, x, y, 9.0, DECK[1] - 1.0, IDLER[0] - 0.4 - DECK[1] + 1.0, NEW)
        cyl(lo, x, y, 5.0, IDLER[0] - 0.4, 0.4, JOIN)
        cyl(lo, x, y, "m3_clear_d", DECK[1] - 1.0, IDLER[0] - DECK[1] + 1.0, CUT)
        poly(lo, [(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], DECK[1] - 1.0, 1.9, CUT)   # a thin nut, DIN 439
        hi = Part(root, f"print_pan_idler_spacer_top_{i + 1}")
        cyl(hi, x, y, 8.0, IDLER[1] + 0.4, PLATE[0] - IDLER[1] - 0.4, NEW)
        cyl(hi, x, y, 5.0, IDLER[1], 0.4, JOIN)
        cyl(hi, x, y, "m3_clear_d", IDLER[1], PLATE[0] - IDLER[1], CUT)


def build_pulley(root, teeth, cx, name):
    p = Part(root, name)
    poly(p, gt2(teeth, cx), PULLEY[0], PULLEY[1] - PULLEY[0], NEW)
    keyed_bore(p, cx, 0, PULLEY[0], PULLEY[1] - PULLEY[0])
    return p


def build_sensor(root):
    y, w = SENSOR_Y, CARRIAGE_W
    arm = (24.2, 32.3)
    seat = (40.8, 45.9)
    p = Part(root, "print_pan_sensor_pulley")
    poly(p, gt2(60, 0.0, y), S_TEETH[0], S_TEETH[1] - S_TEETH[0], NEW)
    cyl(p, 0, y, 39.6, S_TEETH[0] - 0.6, 0.6, JOIN)                           # a flange under the belt, 0.6 mm above the plate
    cyl(p, 0, y, 12.0, arm[1], S_TEETH[0] - 0.6 - arm[1], JOIN)               # runs on this ring
    cyl(p, 0, y, "sensor_journal_d", arm[0] + 0.4, arm[1] - arm[0] - 0.4, JOIN)
    cyl(p, 0, y, 6.1, S_TEETH[1], -2.6, CUT)                                  # the magnet, on the axis, no steel near

    c = Part(root, "print_pan_sensor_carriage")                               # one profile, 26 mm wide: prints on its side
    poly(c, [(-w, 66.0), (w, 66.0), (w, 78.0), (5.0, 79.0), (-5.0, 79.0), (-w, 78.0)], DECK[1], 4.0, NEW)   # corners off: inside the cover's full wall at full travel
    poly(c, box(-w, 66.0, w, 73.0), DECK[1], seat[0] - DECK[1], JOIN)
    poly(c, box(-w, 37.5, w, 67.0), arm[0], arm[1] - arm[0], JOIN)
    cyl(c, 0, y, "sensor_journal_d + sensor_journal_fit", arm[0], arm[1] - arm[0], CUT)
    half = P["m3_clear_d"] / 2
    polys(c, [box(sx - half, 77.0 - SENSOR_TRAVEL - half, sx + half, 81.0) for sx in (-8.0, 8.0)], DECK[1], 4.0, CUT)   # forks, open to the north
    holes(c, [(-7.0, 69.5), (0.0, 69.5), (7.0, 69.5)], "insert_hole_d", seat[0], "-insert_depth")

    s = Part(root, "print_pan_sensor_seat")                                   # placeholder until the sensor board is chosen
    poly(s, box(-w, 33.5, w, 73.0), seat[0], seat[1] - seat[0], NEW)
    poly(s, box(-11.7, 32.5, 11.7, 56.6), seat[0] + 1.6, seat[1] - seat[0] - 1.6, CUT)   # the board, chip down, between shims below and above
    cyl(s, 0, y, 10.0, seat[0], 1.6, CUT)
    holes(s, [(-7.0, 69.5), (0.0, 69.5), (7.0, 69.5)], "m3_clear_d", seat[0], seat[1] - seat[0])

    k = Part(root, "print_pan_sensor_clamp")                                  # a flat bar: it holds the seat and the board down
    poly(k, box(-10.0, 50.0, 10.0, 73.0), seat[1], 2.0, NEW)
    holes(k, [(-7.0, 69.5), (0.0, 69.5), (7.0, 69.5)], "m3_clear_d", seat[1], 2.0)


def build_fit_test(root):
    """The fits that matter, as three small prints beside the model."""
    x = LOOSE_X + 110.0
    a = Part(root, "print_pan_fit_seat")
    cyl(a, x, 60.0, 54.0, 0, 9.0, NEW)
    cyl(a, x, 60.0, "42 mm + bearing_fit", 2.0, 7.0, CUT)
    cyl(a, x, 60.0, 39.0, 0, 2.0, CUT)
    b = Part(root, "print_pan_fit_journal")
    cyl(b, x, 0.0, "shaft_d", 0, 16.0, NEW)
    shaft_grooves(b, x, 0.0, 0, 16.0)
    cyl(b, x, 0.0, "cable_bore_d", 0, 16.0, CUT)
    c = Part(root, "print_pan_fit_key")
    cyl(c, x, -50.0, 44.0, 0, 6.0, NEW)
    keyed_bore(c, x, -50.0, 0, 6.0)


def refs(root):
    """Bought parts and references, as plain solids."""
    tb = adsk.fusion.TemporaryBRepManager.get()
    rim = P["rim_z"]

    def tube(x, y, z0, z1, d, bore=0.0):
        a, b = P3.create(cm(x), cm(y), cm(rim + z0)), P3.create(cm(x), cm(y), cm(rim + z1))
        body = tb.createCylinderOrCone(a, cm(d / 2), b, cm(d / 2))
        if bore:
            tb.booleanOperation(body, tb.createCylinderOrCone(a, cm(bore / 2), b, cm(bore / 2)), adsk.fusion.BooleanTypes.DifferenceBooleanType)
        return body

    def block(x0, y0, x1, y1, z0, z1):
        c = P3.create(cm((x0 + x1) / 2), cm((y0 + y1) / 2), cm(rim + (z0 + z1) / 2))
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0), cm(x1 - x0), cm(y1 - y0), cm(z1 - z0)))

    def add(name, bodies):
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = name
        bf = occ.component.features.baseFeatures.add()
        bf.startEdit()
        for label, b in bodies:
            occ.component.bRepBodies.add(b, bf).name = label
        bf.finishEdit()

    add("koop_pan_6806_2RS", [("lower", tube(0, 0, *BEARING_L, 42.0, 30.0)), ("upper", tube(0, 0, *BEARING_U, 42.0, 30.0))])
    add("koop_pan_F623", [(f"idler {i + 1}", tube(x, y, *IDLER, 11.5, 3.0)) for i, (x, y) in enumerate(IDLERS)])
    add("koop_pan_GT2_16T", [("pulley, flanges 14 mm (estimate), lower edge 7.5 mm above the motor's face", tube(0, MOTOR_Y, 10.5, 24.5, 14.0)), ("motor shaft", tube(0, MOTOR_Y, MOTOR_FACE, MOTOR_FACE + 24.0, 5.0))])
    add("koop_pan_magnet_D6x2.5", [("magnet", tube(0, SENSOR_Y, S_TEETH[1] - 2.5, S_TEETH[1], 6.0))])
    r_rim = P["base_od"] / 2 - P["wall_t"] - bb.BOSS_R_IN
    screws = [(f"rim M3x12 at {a}", tube(*polar(r_rim, a), DECK[1], DECK[1] + 3.0, 5.5)) for a in bb.BOSS_ANGLES]
    screws += [(f"motor M3x8 button head {i + 1}", tube(sx, MOTOR_Y + sy, DECK[1], DECK[1] + 2.2, 7.0)) for i, (sx, sy) in enumerate((x, y) for x in (-15.5, 15.5) for y in (-15.5, 15.5))]
    screws += [(f"tie M3x50 at {a}", tube(*polar(TIE_R, a), FLANGE[1] - 5.2 - 50.0, FLANGE[1] - 5.2, 3.0)) for a in TIES]
    screws += [(f"tie head at {a}", tube(*polar(TIE_R, a), FLANGE[1] - 5.2, FLANGE[1] - 2.2, 5.5)) for a in TIES]
    screws += [(f"idler M3x25 {i + 1}", tube(x, y, PLATE[1] - 3.2 - 25.0, PLATE[1] - 3.2, 3.0)) for i, (x, y) in enumerate(IDLERS)]
    screws += [(f"carriage M3x8 {i + 1}", tube(sx, 77.0, DECK[1] + 4.0, DECK[1] + 7.0, 5.5)) for i, sx in enumerate((-8.0, 8.0))]
    screws += [(f"sensor M3x12 button head {i + 1}", tube(sx, 69.5, 47.9, 49.55, 5.7)) for i, sx in enumerate((-7.0, 0.0, 7.0))]
    screws += [(f"leg M3x10 at {a}", tube(*polar(LEG_SCREW_R, a), 0.2, 3.2, 5.5)) for a in LEG_SCREWS]
    add("koop_pan_screws", screws)
    seat = COVER[2] - 3.4
    add("koop_pan_cover_screws", [(f"cover M3x20 at {a}", tube(*polar(COVER_POST_R, a), seat - 20.0, seat, 3.0)) for a in COVER_POSTS] +
        [(f"cover head at {a}", tube(*polar(COVER_POST_R, a), seat, seat + 3.0, 5.5)) for a in COVER_POSTS])
    add("ref_pan_sensor_board", [("board 23 x 23, on a 0.5 mm shim", block(-11.5, SENSOR_Y - 11.5, 11.5, SENSOR_Y + 11.5, 42.9, 44.5)),
                                 ("chip", block(-2.5, SENSOR_Y - 2.0, 2.5, SENSOR_Y + 2.0, 41.35, 42.9))])

    # belts as the hull of their two pulleys, 0.8 mm outside the pitch line and 0.35 mm wider than the belt each side
    b = Part(root, "ref_pan_belt_drive")

    def hull(c1, r1, c2, r2, n=40):
        d = math.hypot(c2[0] - c1[0], c2[1] - c1[1])
        base, t = math.atan2(c2[1] - c1[1], c2[0] - c1[0]), math.acos((r1 - r2) / d)
        return [(c1[0] + r1 * math.cos(base + t + (2 * math.pi - 2 * t) * i / n), c1[1] + r1 * math.sin(base + t + (2 * math.pi - 2 * t) * i / n)) for i in range(n + 1)] + \
               [(c2[0] + r2 * math.cos(base - t + 2 * t * i / n), c2[1] + r2 * math.sin(base - t + 2 * t * i / n)) for i in range(n + 1)]

    poly(b, hull((0, 0), 120 / math.pi + 0.8, (0, MOTOR_Y - TRAVEL_OUT), 16 / math.pi + 0.8), 11.65, 6.7, NEW)
    cyl(b, 0, 0, 2 * (120 / math.pi - 2.5), 11.65, 6.7, CUT)      # a band, not a plate: what is inside the loop is not the belt
    b.body.name = "drive belt, 120T, no idlers: the widest path"
    b = Part(root, "ref_pan_belt_sensor")
    poly(b, hull((0, 0), 60 / math.pi + 0.8, (0, SENSOR_Y), 60 / math.pi + 0.8), S_TEETH[0], 6.3, NEW)
    polys(b, [arc(0.0, 60 / math.pi - 2.5, 0, 360, 40, 0.0, cy)[:41] for cy in (0.0, SENSOR_Y)], S_TEETH[0], 6.3, CUT)
    b.body.name = "sensor belt"
    lim = Part(root, "ref_pan_stop_at_limits")
    for a in (STOP_AT + 180 - 170, STOP_AT + 180 + 170):
        poly(lim, arc(STOP_R[0] - 2.0, STOP_R[1], a - STOP_TOOTH, a + STOP_TOOTH, 6), DISC[0], DISC[1] - DISC[0], NEW)
        lim.body.name = f"stop tooth at {a - STOP_AT - 180:+.0f} degrees"


def build():
    app = adsk.core.Application.get()
    bb.build()
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent
    design.userParameters.add("rim_z", VI.createByString("floor_t + interior_h"), "mm", "Top of the shell's rim, where the deck sits")
    P["rim_z"] = P["floor_t"] + P["interior_h"]
    for name, v, comment in PARAMS:
        design.userParameters.add(name, VI.createByString(f"{v} mm"), "mm", comment)
        P[name] = v
    import json
    D = json.load(open(os.path.join(HERE, "..", "base", "board_data.json")))  # noqa: F821
    build_deck(root, D)
    build_frame(root, D)
    build_cover(root, D)
    build_shaft(root)
    build_small(root)
    build_pulley(root, 120, 0.0, "print_pan_pulley_120T")
    build_pulley(root, 100, LOOSE_X, "print_pan_pulley_100T")   # the 6.25:1 set-up's pulley, beside the model
    build_sensor(root)
    build_fit_test(root)
    refs(root)
    app.activeViewport.fit()
