"""Builds the tilt stage's fourth pass, form E (specs/modules/tilt.md, "Fourth pass"), on the pan stage's flange in the active Fusion design.

Run inside Fusion: exec this file with HERE set to its folder, then call build() (base and pan stage first, mechanica/pan/build_pan.py)
or build_tilt() (the tilt stage alone, on a pan stage that is there). The layout's numbers live in tilt_geom.py, block "the fourth
pass"; what is below are the details that hang on them. Sizes in mm; world x east, y north, z up from the pan flange's face.

The form: a sole disc of 165 on the flange and one arm on it, its back the base's cylinder, its head a cylinder about the tilt axis,
one edge break on every outer edge. Everything else is inside: from the arm's face back the front bearing, the belt's room, the
partition, the motor's room. A door level with the face closes the lower end of the belt's room, where the bay's two rooms are; a
disc of 90 on the shaft's flange carries the owner's clamp.

How the bodies are made: sole and arm are cut from one solid that Fusion chamfers (so the break is one feature), everything else is
added and cut as temporary solids and lands as base features. The shaft, cap, spacers and pulleys are the pan stage's own profiles
(build_pan.py), drawn along the tilt axis and moved onto it. Fit sizes are read from the design's user parameters when this runs:
change one, then run `fusion_tilt.py tilt` again (TLT-29: the bodies do not follow a parameter by themselves).

print_tilt_* are printed, koop_tilt_* are bought, ref_tilt_* are references. Loose copies stand at x = LOOSE_X.

How each printed part lies, written before the model was built (TLT-28, TLT-42); check_print.py and tilt-build.md hold the result:
- sole: top face down. Support in the motor's pocket only (3.1 mm deep). The boss is on top.
- arm: standing on the joint's plane. The motor's room ends in a gable, the opening behind the door in a gable of 45 degrees, the
  belt's room in a round of r 42 that bridges 13 mm from the front wall to the partition. Bores and well lie: round, no support.
- disc: the camera's face down; support in the clamp's pocket, which lifts out. Door: outer face down, its ribs standing.
- shaft: standing on its flange. Everything else flat on its widest face, as BED in check_tilt.py says.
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
cyl, poly, polys, holes, radial = bp.cyl, bp.poly, bp.polys, bp.holes, bp.radial
V3 = adsk.core.Vector3D

# name, mm, comment: added to the base's and the pan stage's user parameters (TLT-29). The comment's first word marks them as the tilt stage's
PARAMS = [
    ("yoke_spigot_d", 19.8, "Tilt: the sole's spigot in the flange's 20 mm centring recess"),
    ("tilt_flange_d", 72.0, "Tilt: the shaft's flange; the disc's pocket is this + 2 x fit_clr"),
    ("clamp_pocket_fit", 0.2, "Tilt: per side round the owner's clamp of 68 x 50 in the disc (TLT-38: try on the test piece)"),
    ("clamp_side_hole_d", 6.6, "Tilt: holes in the disc's floor for the clamp's two 1/4 inch-20 screws"),
    ("magnet_pocket_d", 6.1, "Tilt: pocket in the cap for the 6 mm magnet"),
    ("door_gap", 0.3, "Tilt: round the bay's door in the arm's face"),
    ("stop_fit", 0.2, "Tilt: per side round a stop filler in its groove"),
]
F, H, R, XI, HALF = tg.RIM_TO_FLANGE, tg.H, tg.R_BASE, tg.FORM_XI, tg.FORM_HALF
EDGE = 1.5                                       # the one break on every outer edge of sole, arm and disc
LOOSE_X = 200.0
UNDER, TOP = tg.SOLE_UNDER, tg.FOOT_TOP
BOSS_D = 62.8                                    # through the pan cover's hole of 66
SIX = [polar(tg.YOKE_R, a) for a in tg.YOKE_ANGLES]
SCREW_X = tg.MOTOR_SCREW_X
SLOT = tg.figures()["slot"]                      # the motor's axis below the tilt axis: 84.60 .. 89.43
C75, C625 = tg.centres(*tg.SETUPS["7.5:1"]), tg.centres(*tg.SETUPS["6.25:1"])
D1 = XI - tg.DISC_GAP - tg.DISC_T                # -9.5: the disc's face towards the camera
DB = XI - tg.DISC_GAP                            # 8.0: its back, and the flange's
FL = DB - tg.SHAFT_FLANGE[1]                     # 3.5: the flange's front, the floor's back
PF = D1 + tg.CLAMP_SUNK                          # -1.5: the clamp's seat
SIDE = [(-tg.CLAMP_SIDE[1], tg.CLAMP_SIDE[0]), (-tg.CLAMP_SIDE[1], -tg.CLAMP_SIDE[0])]   # the clamp's two 1/4" holes (x, z from the axis): jaws upright, the pair on the lens side. ASSUMED: shows on the test piece
TURN = 30.0                                      # the pan shaft's pattern of ties and grooves, turned this far about the tilt axis
PILLAR = (33.0, 20.5, 26.0)                      # behind the door's lower corners: from this |x| out, back to this y (the 120T passes at 19.05), up to this z
SEAT_Y = (tg.BOARD4 - 1.0, tg.WELL4)             # the sensor's seat: a cup, its 1 mm front plate between board and cap
SEAT_SCREW = 15.5
CAM_Y = (tg.PARTITION[1] + 0.3, tg.PARTITION[1] + 8.3)
PIN_D, CLIP = 10.0, (tg.PARTITION[0] - 1.6, tg.PARTITION[0])
RIDGE = ((tg.ROOM_X[0] + tg.ROOM_X[1]) / 2 - 0.55, tg.BOX_Z[1])   # the motor room's gable: 50 degrees west, 47 east


def W(z):
    """A height above the flange's face, as bp's helpers take it: above the shell's rim."""
    return F + z


def m_axis(turn=0.0, dx=0.0):
    """Profile frame (x, v, rim_z + t) to world: about the axis by `turn`, a quarter turn about x, onto the tilt axis; t = Y4_T0 - y."""
    m = adsk.core.Matrix3D.create()
    m.setToRotation(math.radians(turn), V3.create(0, 0, 1), P3.create(0, 0, 0))
    q = adsk.core.Matrix3D.create()
    q.setToRotation(math.pi / 2, V3.create(1, 0, 0), P3.create(0, 0, 0))
    q.translation = V3.create(cm(dx), cm(tg.Y4_T0 + P["rim_z"]), cm(P["rim_z"] + F + H))
    m.transformBy(q)
    return m


def move(part, m):
    col = adsk.core.ObjectCollection.create()
    col.add(part.body)
    mf = part.comp.features.moveFeatures
    inp = mf.createInput2(col)
    inp.defineAsFreeMove(m)
    mf.add(inp)


def T(y):
    return tg.Y4_T0 - y


def turned(pt, by=-TURN):
    c, s = math.cos(math.radians(by)), math.sin(math.radians(by))
    return (pt[0] * c - pt[1] * s, pt[0] * s + pt[1] * c)


def build_axis(root):
    """Shaft, cap, two spacers and the pulleys: the pan stage's journal, grooves and keyed bores (TLT-13, TLT-15), on its parameters."""
    fy, rear = tg.BEARING_F, tg.BEARING_R
    s = Part(root, "print_tilt_shaft")                                         # stands on its flange when printed
    j0, sh, fl, face = T(rear[1] - 1.0), T(fy[0]), T(DB), T(FL)               # 1 mm short of the cap, as on the pan stage
    cyl(s, 0, 0, "shaft_d", j0, sh - j0, NEW)
    cyl(s, 0, 0, tg.RING_D, sh, fl - sh, JOIN)                                 # a shoulder on the front bearing's inner ring, through the lip at the arm's face
    cyl(s, 0, 0, "tilt_flange_d", fl, face - fl, JOIN)
    bp.shaft_grooves(s, 0, 0, j0, sh - j0)
    cyl(s, 0, 0, "cable_bore_d", j0, face - j0, CUT)
    ties = [polar(tg.TIE_R, a) for a in tg.TIES]                               # at the pan stage's angles; the whole part is turned afterwards
    holes(s, ties, "m3_clear_d", j0, face - j0)
    holes(s, ties, 5.8, face, T(tg.TIE4_SEAT) - face)                          # the heads' seats, 1 mm under the flange's face (third review B3)
    holes(s, [turned(p) for p in SIDE], 11.8, face, -4.0)                      # room for the heads of the clamp's two screws, which bear on the disc's floor (B4)
    holes(s, [turned(p) for p in tg.DISC_SCREWS], "m3_clear_d", fl, face - fl)   # the disc's four screws, through the flange into the nuts
    polys(s, [radial(math.degrees(math.atan2(z, x)) - TURN, math.hypot(x, z) - 2.95, 40.0, 5.9) for x, z in tg.DISC_SCREWS], fl, 2.0, CUT)   # square nuts M3 DIN 562, slid in from the rim
    move(s, m_axis(TURN))

    c = Part(root, "print_tilt_cap")                                           # the pan cap, closed, with the magnet in its outer face (TLT-18)
    c0, c1 = T(tg.CAP4[1]), T(tg.CAP4[0])
    cyl(c, 0, 0, 34.0, c0, c1 - c0, NEW)
    cyl(c, 0, 0, tg.RING_D, c1, T(rear[1]) - c1, JOIN)                         # a lip on the inner ring only
    cyl(c, 0, 0, "cable_bore_d - 0.2 mm", T(rear[1]), 3.0, JOIN)               # a spigot in the shaft's bore: centres the magnet (TLT-19)
    holes(c, ties, "m3_clear_d", c0, c1 - c0 + 0.6)
    r = (5.5 + 2 * P["fit_clr"]) / math.sqrt(3)
    polys(c, [[(x + r * math.cos(math.radians(a + 30 + 60 * k)), y + r * math.sin(math.radians(a + 30 + 60 * k))) for k in range(6)] for a, (x, y) in zip(tg.TIES, ties)], c0, 2.6, CUT)
    cyl(c, 0, 0, "magnet_pocket_d", c0, 2.6, CUT)
    move(c, m_axis(TURN))

    for name, y0, y1 in (("print_tilt_spacer_front", fy[1], tg.PULLEY4[0]), ("print_tilt_spacer_rear", tg.PULLEY4[1], rear[0])):
        sp = Part(root, name)
        cyl(sp, 0, 0, tg.RING_D, T(y1), y1 - y0, NEW)
        bp.keyed_bore(sp, 0, 0, T(y1), y1 - y0)
        move(sp, m_axis(TURN))
    for teeth, dx in ((120, 0.0), (100, LOOSE_X)):
        p = Part(root, f"print_tilt_pulley_{teeth}T")
        poly(p, bp.gt2(teeth), T(tg.PULLEY4[1]), tg.PULLEY4[1] - tg.PULLEY4[0], NEW)
        bp.keyed_bore(p, 0, 0, T(tg.PULLEY4[1]), tg.PULLEY4[1] - tg.PULLEY4[0])
        move(p, m_axis(TURN, dx))


def build_rest(root, design):
    """Sole, arm, door, disc and the small parts as temporary solids; then the bought parts and the references."""
    tb = adsk.fusion.TemporaryBRepManager.get()
    UNION, DIFF, INTER = (adsk.fusion.BooleanTypes.UnionBooleanType, adsk.fusion.BooleanTypes.DifferenceBooleanType, adsk.fusion.BooleanTypes.IntersectionBooleanType)
    z0 = P["rim_z"] + F
    fit, clr = P["bearing_fit"], P["fit_clr"]

    def wp(x, y, z):
        return P3.create(cm(x), cm(y), cm(z0 + z))

    def brick(x0, y0, za, x1, y1, zb):
        c = wp((x0 + x1) / 2, (y0 + y1) / 2, (za + zb) / 2)
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, V3.create(1, 0, 0), V3.create(0, 1, 0), cm(abs(x1 - x0)), cm(abs(y1 - y0)), cm(abs(zb - za))))

    def slab(c, along, across, size):
        """A box about the point c: size[0] along `along`, size[1] along `across`, size[2] along their normal."""
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(wp(*c), V3.create(*along), V3.create(*across), cm(size[0]), cm(size[1]), cm(size[2])))

    def rod(a, b, d, d2=None):
        return tb.createCylinderOrCone(wp(*a), cm(d / 2), wp(*b), cm((d if d2 is None else d2) / 2))

    def ax(x, z, y0, y1, d, d2=None):
        """A cylinder along the tilt axis' direction at x, z (z from the tilt axis), from y0 to y1."""
        return rod((x, y0, H + z), (x, y1, H + z), d, d2)

    def up(x, y, za, zb, d, d2=None):
        return rod((x, y, za), (x, y, zb), d, d2)

    def half(pt, n):
        """The half space behind the plane through pt with outward normal n, as a box of 600 mm."""
        L = math.sqrt(sum(v * v for v in n))
        n = [v / L for v in n]
        w = (-n[2], 0, n[0]) if abs(n[1]) < 0.9 else (0, n[2], -n[1])       # n x y, or n x x when n lies along y
        Lw = math.sqrt(sum(v * v for v in w))
        return slab([p - v * 300.0 for p, v in zip(pt, n)], n, [v / Lw for v in w], (600.0, 600.0, 600.0))

    def op(a, kind, *others):
        for b in others:
            tb.booleanOperation(a, b, kind)
        return a

    def join(*bodies):
        return op(bodies[0], UNION, *bodies[1:])

    def cut(a, *others):
        return op(a, DIFF, *others)

    def both(fn):
        """The same solid on either side: fn(1) and fn(-1)."""
        return [fn(1), fn(-1)]

    def ring(r0, r1, y0, y1, x=0.0, z=0.0):
        return cut(ax(x, z, y0, y1, 2 * r1), ax(x, z, y0, y1, 2 * r0))

    def sector(a0, a1, r0, r1, y0, y1):
        """Part of a ring about the tilt axis between two angles less than half a turn apart (degrees from +x towards +z)."""
        d0, d1 = (math.cos(math.radians(a0)), math.sin(math.radians(a0))), (math.cos(math.radians(a1)), math.sin(math.radians(a1)))
        return op(ring(r0, r1, y0, y1), INTER, half((0, 0, H), (d0[1], 0, -d0[0])), half((0, 0, H), (-d1[1], 0, d1[0])))

    def slot_z(x, y0, y1, za, zb, d):
        """A hole along y that can move from za to zb."""
        return join(brick(x - d / 2, y0, za, x + d / 2, y1, zb), rod((x, y0, za), (x, y1, za), d), rod((x, y0, zb), (x, y1, zb), d))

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

    def loose(b):
        m = adsk.core.Matrix3D.create()
        m.translation = V3.create(cm(LOOSE_X), 0, 0)
        tb.transform(b, m)
        return b

    # --- the outer form: sole and arm as one solid, one chamfer feature on every outer edge, then cut apart at the joint's plane ---
    plan = op(brick(-HALF, XI, TOP - 1.0, HALF, R + 5, H + HALF + 5), INTER, up(0, 0, TOP - 6.0, H + HALF + 10, 2 * R))
    side = join(brick(-HALF, 0, TOP - 6.0, HALF, R + 5, H), rod((0, 0, H), (0, R + 5, H), 2 * HALF))
    form = join(up(0, 0, UNDER, TOP, 2 * R), up(0, 0, 0, UNDER, BOSS_D), up(0, 0, -1.0, 0, P["yoke_spigot_d"]), op(plan, INTER, side))
    occ = add("tmp_tilt_form", [("form", form)])
    body = occ.component.bRepBodies.item(0)
    edges = adsk.core.ObjectCollection.create()
    for e in body.edges:
        ev = e.evaluator
        _, a, b = ev.getParameterExtents()
        _, pt = ev.getPointAtParameter((a + b) / 2)
        x, y, z = pt.x * 10, pt.y * 10, pt.z * 10 - z0
        n = [f.evaluator.getNormalAtPoint(pt)[1] for f in e.faces]
        sharp = len(n) == 2 and abs(n[0].dotProduct(n[1])) < 0.999
        if sharp and (abs(math.hypot(x, y) - R) < 0.01 or (z > TOP + 0.01 and (abs(abs(x) - HALF) < 0.01 or abs(y - XI) < 0.01 or z > H + 0.01))):
            edges.add(e)
    ci = occ.component.features.chamferFeatures.createInput2()
    ci.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, adsk.core.ValueInput.createByReal(cm(EDGE)), False)
    occ.component.features.chamferFeatures.add(ci)
    form = tb.copy(occ.component.bRepBodies.item(0))
    occ.deleteMe()
    arm = op(tb.copy(form), INTER, brick(-100, -100, TOP, 100, 100, 200))
    sole = op(form, INTER, brick(-100, -100, -5, 100, 100, TOP))

    # --- the arm, from its face back ---
    (fy0, fy1), (ry0, ry1), (by0, by1), (py0, py1) = tg.BEARING_F, tg.BEARING_R, tg.BELT_ROOM, tg.PARTITION
    (dx0, dx1), (dz0, dz1), dt = tg.DOOR
    dy, wall, lane = XI + dt, tg.DOOR_WALL, tg.LANE_X
    rx0, rx1 = tg.ROOM_X
    my0, my1 = tg.ROOM_Y
    inner = HALF - tg.FORM_T                                                    # 42: the belt's room, as wide as the arm's wall allows
    cut(arm,
        ax(0, 0, XI - 0.1, fy0 + 0.01, 39.0),                                   # a lip of 1.5 mm at the face: the front bearing goes in from behind and cannot come out forward
        ax(0, 0, fy0, fy1 + 0.01, 42.0 + fit),
        *[ax(20.2 * math.cos(math.radians(a)), 20.2 * math.sin(math.radians(a)), XI - 0.1, fy0 + 0.01, 3.0) for a in (90, 210, 330)],   # a pin through each drives the bearing's outer ring back out
        ax(0, 0, by0, by1 + 0.05, 2 * inner), brick(-inner, by0, TOP, inner, by1 + 0.05, H),   # the belt's room: a round in the head, a slot down to the sole. Pulley, belt and bearings go up it
        brick(-inner, wall, TOP, inner, by0 + 0.01, 85.0),                      # below the head the face's wall is thinner: the bay's rooms
        op(brick(-inner, wall, 84.99, inner, by0 + 0.01, 85.0 + by0 - wall), INTER, half((0, wall, 85.0), (0, -1, 1))),   # and thickens under 45 degrees
        op(brick(dx0, dy - 0.01, TOP, dx1, wall + 0.01, dz1), INTER, half((0, 0, tg.GABLE_Z), (1, 0, 1)), half((0, 0, tg.GABLE_Z), (-1, 0, 1))),   # the opening behind the door: a gable, so nothing bridges
        op(brick(dx0, XI - 0.1, TOP, dx1, dy, dz1), INTER, half((0, XI + tg.DOOR_LAND, dz1), (0, 1, 1))),   # the door's rebate, level with the face; its top under 45 degrees, so it prints without a ledge
        ax(0, 0, py0 - 0.01, ry1, 42.0 + fit), ax(0, 0, ry1 - 0.01, tg.WELL4, 39.0),   # the rear bearing against its ledge, and the well for cap, magnet and sensor: closed behind (TLT-43 d)
        *[ax(0, s * SEAT_SCREW, tg.WELL4 - 0.01, tg.WELL4 + P["insert_depth"] + 2.0, P["insert_hole_d"]) for s in (1, -1)],   # 2 mm deeper than the screw reaches
        up(tg.DUCT4[0], tg.DUCT4[1], 70.0, H - 8.0, tg.DUCT4[2]),              # the sensor's wires, down into the motor's room
        brick(rx0, my0, TOP, rx1, my1, tg.MOTOR_ROOF + 0.01),                   # the motor's room, open below: the motor goes in from there, then the sole closes it
        op(brick(rx0, my0, tg.MOTOR_ROOF, rx1, my1, RIDGE[1] + 1), INTER, half((rx0, 0, tg.MOTOR_ROOF), (-(RIDGE[1] - tg.MOTOR_ROOF), 0, RIDGE[0] - rx0)), half((rx1, 0, tg.MOTOR_ROOF), (RIDGE[1] - tg.MOTOR_ROOF, 0, rx1 - RIDGE[0]))),
        brick(-11.5, py1 - 2.2, TOP, 11.5, py1 + 0.01, H - SLOT[0] + 11.5),     # the boss on the motor's face
        brick(-tg.SLIT_W / 2, py0 - 0.01, TOP, tg.SLIT_W / 2, py1, H - SLOT[0] + tg.SLIT_W / 2),   # its shaft
        brick(rx1 - tg.WIRE_NOTCH4[0], py0 - 0.01, TOP, rx1, py1 + 0.01, tg.WIRE_NOTCH4[1]),              # its leads and the sensor's wires, into the east bay room: open below until the sole is on
        ax(0, tg.CAM_Z - H, py0 - 0.01, py1 + 0.01, PIN_D + 0.3),               # the tension cam's pin
        *[up(x, y, TOP - 0.01, TOP + tg.JOINT4_HOLE, P["insert_hole_d"]) for x, y in tg.JOINT4],   # the joint's inserts, pressed in from below (K1: 2 mm deeper than the screw reaches)
        *[up(x, y, TOP - 0.01, TOP + 4.3, 4.2) for x, y in tg.PINS4],
        cut(ring(tg.STOP4[0][0], tg.STOP4[0][1], XI - 0.1, XI + tg.STOP4[1]), sector(270 - (180 - tg.STOP4[3]), 270 + (180 - tg.STOP4[3]), 30.0, 50.0, XI - 0.2, XI + 10)))   # the stop's groove, behind the disc
    for s in (1, -1):                                                           # the four motor screws: slots in the partition, their heads sunk in its front
        lo, hi = H - SLOT[1], H - SLOT[0]
        cut(arm, brick(s * SCREW_X - 1.7, py0 - 0.01, TOP, s * SCREW_X + 1.7, py1 + 0.01, hi - SCREW_X), ax(s * SCREW_X, hi - SCREW_X - H, py0 - 0.01, py1 + 0.01, 3.4),   # the lower two ride up slots that are open below
            brick(s * SCREW_X - 3.2, py0 - 0.01, TOP, s * SCREW_X + 3.2, py0 + tg.MOTOR_SINK, hi - SCREW_X + 3.2),
            slot_z(s * SCREW_X, py0 - 0.01, py1 + 0.01, lo + SCREW_X, hi + SCREW_X, 3.4), brick(s * SCREW_X - 3.2, py0 - 0.01, lo + SCREW_X - 3.2, s * SCREW_X + 3.2, py0 + tg.MOTOR_SINK, hi + SCREW_X + 3.2))
    px, pyb, pz = PILLAR
    for s in (1, -1):                                                           # the door's four inserts: a pillar in each lower corner, a boss on the gable above
        a, b = sorted((s * px, s * inner))
        join(arm, brick(a, dy, TOP, b, pyb, pz),
             op(brick(s * 31.0 if s > 0 else -inner, wall - 0.01, 56.0, inner if s > 0 else -31.0, pyb, 71.0), INTER, half((0, wall, 57.1), (0, 1, -1))))
    cut(arm, *[rod((x, dy - 0.01, z), (x, dy + P["insert_depth"], z), P["insert_hole_d"]) for x, z in tg.DOOR_SCREWS])

    # --- the sole ---
    cw, ca, cl = tg.CHANNEL4
    (qx0, qx1), (qy0, qy1) = tg.RISE4
    cut(sole, brick(rx0, my0, tg.SOLE_BOX_TOP, rx1, my1, TOP + 1),              # a pocket of 3.1 mm under the motor: 10.3 mm is left (TLT-40)
        up(0, 0, -2.0, tg.CHANNEL[1], P["cable_bore_d"]), up(0, 0, -1.01, -0.4, P["cable_bore_d"] + 1.2, P["cable_bore_d"]),   # the bore, its mouth broken (TLT-04)
        *[up(x, y, -2.0, tg.FOOT_HEAD + 0.01, P["m3_clear_d"]) for x, y in SIX], *[up(x, y, tg.FOOT_HEAD, TOP + 1, 6.5) for x, y in SIX],   # six M3 x 12 DIN 912, heads sunk from the top (TLT-02)
        *[up(x, y, UNDER - 1, TOP + 1, P["m3_clear_d"]) for x, y in tg.JOINT4], *[up(x, y, UNDER - 1, UNDER + tg.JOINT4_HEAD, 6.0) for x, y in tg.JOINT4],   # the joint: M3 x 16 DIN 912 from below
        *[up(x, y, TOP - 4.3, TOP + 1, 4.2) for x, y in tg.PINS4])
    for s in (1, -1):                                                           # the cables: a channel from the bore to each bay room, between two flange screws, and up through the sole (TLT-39)
        c, sn = s * math.cos(math.radians(ca)), math.sin(math.radians(ca))
        cut(sole, slab((c * cl / 2, sn * cl / 2, tg.CHANNEL[1] / 2 - 0.5), (c, sn, 0), (-sn, c, 0), (cl, cw, tg.CHANNEL[1] + 1.0)), brick(s * qx0, qy0, -1.0, s * qx1, qy1, TOP + 1))

    # --- the door: a plate level with the arm's face, two ribs that wall the belt's lane off from the bay's rooms ---
    g = P["door_gap"]
    tip = (H - SLOT[1], H - SLOT[0])
    door = join(op(brick(dx0 + g, XI, dz0 + g, dx1 - g, dy, dz1 - g), INTER, half((0, XI + tg.DOOR_LAND, dz1 - g), (0, 1, 1))), *both(lambda s: brick(s * lane, dy - 0.01, dz0 + 0.6, s * (lane + tg.RIB), py0 + tg.MOTOR_SINK - 3.5, dz1 - lane - tg.RIB - 2.0)))   # the ribs end 0.5 mm before the motor screws' heads
    cut(door, slot_z(0, dy - 0.8, dy + 0.01, tip[0], tip[1], 16.0),            # a dimple over the motor's shaft tip and its pulley's hub
        brick(23.0, XI - 0.1, dz0, 31.0, dy + 0.01, dz0 + g + 5.0),            # the 16 wires of TLT-25 leave here, at the door's lower edge
        *[rod((x, XI - 0.1, z), (x, dy + 0.1, z), P["m3_clear_d"]) for x, z in tg.DOOR_SCREWS], *[rod((x, XI - 0.01, z), (x, XI + 1.45, z), 6.3, P["m3_clear_d"]) for x, z in tg.DOOR_SCREWS])

    # --- the disc: as wide as the head, the clamp sunk in its face, the shaft's flange in its back, the stop's finger on its back ---
    f = P["clamp_pocket_fit"]
    hw, hl = tg.CLAMP[1] / 2 + f, tg.CLAMP[0] / 2 + f
    (g0, g1), gd, fa, ga = tg.STOP4
    disc = join(ax(0, 0, D1, D1 + EDGE, 2 * HALF - 2 * EDGE, 2 * HALF), ax(0, 0, D1 + EDGE, DB - EDGE, 2 * HALF), ax(0, 0, DB - EDGE, DB, 2 * HALF, 2 * HALF - 2 * EDGE),
                sector(90 - fa, 90 + fa, g0 + 0.5, g1 - 0.5, DB - 0.01, XI + gd - 0.5))
    cut(disc, brick(-hw, D1 - 0.1, H - hl, hw, PF, H + hl), brick(hw - 0.01, D1 - 0.1, H - 16.0, HALF + 1, PF, H + 16.0),   # the clamp, and a scallop for its knob with 9.5 mm for a finger on either side (ASSUMED: on the middle of a long side)
        ax(0, 0, FL, DB + 0.1, P["tilt_flange_d"] + 2 * clr),
        *[ax(x, z, PF - 0.1, FL + 0.1, P["clamp_side_hole_d"]) for x, z in SIDE],
        *[ax(x, z, D1 - 0.1, FL + 0.1, P["m3_clear_d"]) for x, z in tg.DISC_SCREWS], *[ax(x, z, D1 - 0.1, DB - 10.0, 6.0) for x, z in tg.DISC_SCREWS])

    # --- the sensor's seat, the cam and its clip, the stop's fillers, the shims, the clamp's test piece ---
    seat = cut(ax(0, 0, SEAT_Y[0], SEAT_Y[1], 38.6), brick(-11.7, tg.BOARD4, H - 11.7, 11.7, SEAT_Y[1] + 0.1, H + 11.7), ax(0, 0, SEAT_Y[0] - 0.1, tg.BOARD4 + 0.1, 10.0),
               brick(11.69, tg.BOARD4, H - 18.0, 20.0, SEAT_Y[1] + 0.1, H - 3.0),   # the wires' way to the duct
               *[ax(0, s * SEAT_SCREW, SEAT_Y[0] - 0.1, SEAT_Y[1] + 0.1, P["m3_clear_d"]) for s in (1, -1)], *[ax(0, s * SEAT_SCREW, SEAT_Y[0] - 0.1, SEAT_Y[0] + 3.2, 6.0) for s in (1, -1)])
    top75 = H - C75 + tg.MOTOR_SQ / 2                                           # the cam, drawn where it bears on the motor at 7.5:1
    ez = top75 + tg.CAM_R - tg.CAM_Z
    ex = math.sqrt(tg.CAM_E ** 2 - ez ** 2)
    cz = tg.CAM_Z - H
    cam = join(ax(ex, cz + ez, CAM_Y[0], CAM_Y[1], 2 * tg.CAM_R), ax(0, cz, CLIP[0] - 1.7, CAM_Y[0] + 0.01, PIN_D))   # 1.6 mm of pin before the clip's groove
    cut(cam, ring(3.75, 6.0, CLIP[0] - 0.1, CLIP[1], 0, cz),                    # a groove for the clip, in front of the partition
        op(*[slab((0, CLIP[0] + 1.3, tg.CAM_Z), (math.cos(math.radians(60 * k)), 0, math.sin(math.radians(60 * k))), (0, 1, 0), (4.1, 8.2, 12.0)) for k in range(3)][:1], INTER,
           *[slab((0, CLIP[0] + 1.3, tg.CAM_Z), (math.cos(math.radians(60 * k)), 0, math.sin(math.radians(60 * k))), (0, 1, 0), (4.1, 8.2, 12.0)) for k in (1, 2)]))   # a 4 mm hex key, from the front
    clip = cut(ax(0, cz, CLIP[0] + 0.1, CLIP[1] - 0.1, 15.0), ax(0, cz, CLIP[0], CLIP[1], 7.7), brick(-3.85, CLIP[0], tg.CAM_Z, 3.85, CLIP[1], tg.CAM_Z + 9.0))
    sf = P["stop_fit"]
    fillers = [("print 8: one for each 15 degrees a stop comes in", loose(sector(90 - 7.3, 90 + 7.3, g0 + sf, g1 - sf, XI + 0.1, XI + gd - sf)))]
    shim = loose(cut(brick(-11.5, SEAT_Y[1] - tg.SHIM, H - 11.5, 11.5, SEAT_Y[1], H + 11.5), brick(-8.0, SEAT_Y[1] - 1, H - 8.0, 8.0, SEAT_Y[1] + 1, H + 8.0)))
    fitp = loose(cut(brick(-hw - 3, PF, H - hl - 3, hw + 3, PF + 5.0, H + hl + 3), brick(-hw, PF - 0.1, H - hl, hw, PF + 2.0, H + hl), *[ax(x, z, PF, PF + 6.0, P["clamp_side_hole_d"]) for x, z in SIDE]))
    for name, b in (("print_tilt_sole", sole), ("print_tilt_arm", arm), ("print_tilt_bay_door", door), ("print_tilt_disc", disc), ("print_tilt_sensor_seat", seat),
                    ("print_tilt_cam", cam), ("print_tilt_cam_clip", clip), ("print_tilt_sensor_shim", shim), ("print_tilt_fit_clamp", fitp)):
        add(name, [(name[len("print_tilt_"):], b)])
    add("print_tilt_stop_filler", fillers)
    for i, pt in enumerate(tg.PINS4):
        add(f"print_tilt_joint_pin_{i + 1}", [("pin", up(*pt, TOP - 4.0, TOP + 4.0, 4.0))])

    # --- bought parts. Screws are drawn 0.4 mm thinner than their holes ---
    def cap_screw(a, way, length, head=3.0, head_d=5.5):
        """A screw from its seat at a along `way` (a unit vector), its head on the other side."""
        tip = [p + w * length for p, w in zip(a, way)]
        top = [p - w * head for p, w in zip(a, way)]
        return join(rod(a, tip, 3.0), rod(top, a, head_d))

    def insert(a, way):
        return cut(rod(a, [p + w * 5.7 for p, w in zip(a, way)], P["insert_hole_d"] - 0.1), rod([p - w for p, w in zip(a, way)], [p + w * 6 for p, w in zip(a, way)], 3.1))

    N, S, U, D = (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)
    add("koop_tilt_6806_2RS", [("bearing 6806 front", ring(15.0, 21.0, fy0, fy1)), ("bearing 6806 rear", ring(15.0, 21.0, ry0, ry1))])
    add("koop_tilt_magnet", [("magnet D6 x 2.5, diametric", ax(0, 0, tg.CAP4[1] - 2.5, tg.CAP4[1], 6.0))])
    ty = tg.BELT_Y
    add("koop_tilt_GT2_16T", [("pulley GT2 16T, hub towards the door, flanges 14 mm (estimate), at 7.5:1", cut(join(ax(0, -C75, ty - 4.5, ty + 4.5, 14.0), ax(0, -C75, ty - 10.5, ty - 4.5, 13.0)), ax(0, -C75, ty - 11, ty + 5, 5.0)))])
    turning = []
    for a in tg.TIES4:
        x, v = polar(tg.TIE_R, a)
        turning.append((f"tie M3x40 DIN 912 at {a}", cap_screw((x, tg.TIE4_SEAT, H + v), N, tg.TIE4_LEN)))
        turning.append((f"tie nut M3 at {a}", cut(ax(x, v, tg.CAP4[1] - 2.5, tg.CAP4[1] - 0.1, 5.5), ax(x, v, tg.CAP4[1] - 3, tg.CAP4[1], 3.1))))
    for x, v in tg.DISC_SCREWS:
        turning.append((f"disc M3x10 DIN 912 at {x:+.0f}, {v:+.0f}", cap_screw((x, DB - 10.0, H + v), N, 10.0)))
        turning.append((f"square nut M3 DIN 562 at {x:+.0f}, {v:+.0f}", cut(slab((x, DB - 1.0, H + v), (x / math.hypot(x, v), 0, v / math.hypot(x, v)), (0, 1, 0), (5.5, 1.8, 5.5)), ax(x, v, DB - 2.5, DB + 0.5, 3.1))))
    add("koop_tilt_turning_screws", turning)
    cw_, cl_ = tg.CLAMP[1] / 2, tg.CLAMP[0] / 2
    far = PF - tg.CLAMP[2]                                                      # -15.5: the clamp's face towards the camera
    add("koop_tilt_turning_clamp", [("clamp SmallRig 2280, 68 x 50 x 14, jaws upright", brick(-cw_, far, H - cl_, cw_, PF, H + cl_)),
                                    ("knob (assumed size and side)", rod((cw_, (far + PF) / 2, H), (cw_ + tg.CLAMP_KNOB[1], (far + PF) / 2, H), tg.CLAMP_KNOB[0]))])
    add("koop_tilt_turning_clamp_screws", [(f"clamp 1/4-20 x 3/8 button head at {x:+.1f}, {v:+.1f}", join(ax(x, v, FL - 9.5, FL, 6.2), ax(x, v, FL, FL + 3.4, 11.1))) for x, v in SIDE])
    fixed = []
    for a, (x, y) in zip(tg.YOKE_ANGLES, SIX):
        fixed.append((f"foot M3x12 DIN 912 at {a}", cap_screw((x, y, tg.FOOT_HEAD), D, 12.0)))
    for x, y in tg.JOINT4:
        fixed.append((f"joint M3x16 DIN 912 at {x:+.1f}, {y:.1f}", cap_screw((x, y, UNDER + tg.JOINT4_HEAD), U, tg.JOINT4_SCREW)))
        fixed.append((f"insert joint at {x:+.1f}, {y:.1f}", insert((x, y, TOP + 0.05), U)))
    for i, (sx, sz) in enumerate((x, v) for x in (-SCREW_X, SCREW_X) for v in (-SCREW_X, SCREW_X)):
        fixed.append((f"motor M3x8 DIN 912 {i + 1}", cap_screw((sx, py0 + tg.MOTOR_SINK, H - C75 + sz), N, 8.0)))
    for x, z in tg.DOOR_SCREWS:
        fixed.append((f"door M3x8 DIN 7991 at {x:+.1f}, {z:.0f}", join(rod((x, XI + 1.25, z), (x, XI + 8.0, z), 3.0), rod((x, XI, z), (x, XI + 1.25, z), 5.5, 3.0))))
        fixed.append((f"insert door at {x:+.1f}, {z:.0f}", insert((x, dy + 0.05, z), N)))
    for s in (1, -1):
        fixed.append((f"seat M3x10 DIN 912 at {s * SEAT_SCREW:+.1f}", cap_screw((0, SEAT_Y[0] + 3.2, H + s * SEAT_SCREW), N, 10.0)))
        fixed.append((f"insert seat at {s * SEAT_SCREW:+.1f}", insert((0, tg.WELL4 + 0.05, H + s * SEAT_SCREW), N)))
    add("koop_tilt_fixed", fixed)

    # --- references ---
    motors, a = [], tg.MOTOR_SQ / 2
    for label, c in (("7.5:1", C75), ("6.25:1", C625), ("slot upper end", SLOT[0]), ("slot lower end", SLOT[1])):
        zm = H - c
        m = op(brick(-a, py1, zm - a, a, py1 + tg.MOTOR_LEN, zm + a), INTER, slab((0, py1 + tg.MOTOR_LEN / 2, zm), (1 / math.sqrt(2), 0, 1 / math.sqrt(2)), (0, 1, 0), (bp.MOTOR_DIAG, tg.MOTOR_LEN, bp.MOTOR_DIAG)))
        cut(m, *[rod((sx, py1 - 0.1, zm + sz), (sx, py1 + 4.5, zm + sz), 3.2) for sx in (-SCREW_X, SCREW_X) for sz in (-SCREW_X, SCREW_X)])   # its four tapped holes
        motors.append((f"tilt motor {label}", join(m, rod((0, py1 - 2.0, zm), (0, py1, zm), 22.0), rod((0, py1 - tg.MOTOR_SHAFT, zm), (0, py1, zm), 4.9))))
    add("ref_tilt_motor", motors, hide=(1, 2, 3))
    belts = []
    for name, c in (("7.5:1", C75), ("6.25:1", C625)):                         # the belt's back, 1.6 thick, round both pulleys, the motor at the end of its tension travel: the widest path
        teeth, length = tg.SETUPS[name]
        r1, r2, d = teeth / math.pi + 0.8, 16 / math.pi + 0.8, c + tg.TRAVEL
        sb = (r1 - r2) / d
        cb = math.sqrt(1 - sb * sb)
        spans = [slab((s * cb * (r1 + r2 - 1.6) / 2, ty, H - d / 2 - sb * (r1 + r2 - 1.6) / 2), (s * sb, 0, cb), (0, 1, 0), (d * cb, 6.0, 1.6)) for s in (1, -1)]
        belts.append((f"belt {name}: {length} mm on the {teeth}T", join(ring(r1 - 1.6, r1, ty - 3.0, ty + 3.0), ring(r2 - 1.6, r2, ty - 3.0, ty + 3.0, 0, -d), *spans)))
    add("ref_tilt_belt", belts, hide=(1,))
    add("ref_tilt_sensor_board", [("board 23 x 23, gap 0.5 mm: no shim before it", brick(-11.5, tg.BOARD4, H - 11.5, 11.5, tg.BOARD4 + 1.6, H + 11.5)), ("chip", brick(-2.5, tg.BOARD4 - tg.CHIP_H, H - 2.0, 2.5, tg.BOARD4, H + 2.0))])
    near = XI - tg.STACK                                                        # -21.5: the camera's near side
    add("ref_tilt_swing", [(f"camera's swing, r {tg.SWING_R:.0f}, from the clamp's face to the far side of a camera {tg.CAMERA_W[1]:.0f} wide (TLT-08)", rod((0, far, H), (0, near - tg.CAMERA_W[1], H), 2 * tg.SWING_R))])
    bw, bt, bu, bl = tg.BRACKET
    cw2, cl2, cb2, ct2 = tg.CAMERA
    by, low = far + tg.BRACKET_SUNK, H - cb2 - bt
    add("ref_tilt_bracket", [("upright leg 38 x 8 x 100 (ASSUMED size)", brick(-bw / 2, by - bt, low, bw / 2, by, low + bu)), ("leg under the camera 38 x 8 x 150 (ASSUMED size)", brick(-bw / 2, by - bl, low, bw / 2, by - bt, low + bt))])
    add("ref_tilt_camera", [(f"camera {cw2:.0f} wide, {cl2:.0f} long (ASSUMED size), on the bracket", brick(-cl2 / 2, near - cw2, H - cb2, cl2 / 2, near, H + ct2))])
    ld, l0, l1 = tg.LENS
    add("ref_tilt_lens", [(f"lens of {ld:.0f} mm, its side flush with the camera's near side (TLT-24)", rod((-l0, near - ld / 2, H), (-l1, near - ld / 2, H), ld))])
    add("ref_tilt_hdmi_zone", [("free for a plug beside a camera of 125 mm (TLT-35)", brick(-60.0, near - cw2 - 60.0, H - 60.0, 90.0, near - cw2, H + 30.0))])
    pw, pt_, pl = tg.PLUG
    c, sn = math.cos(math.radians(ca)), math.sin(math.radians(ca))
    stations = [("1 in the pan bore, upright", slab((0, -1.5, -3.0), (1, 0, 0), (0, 0, 1), (pw, pl, pt_))),
                ("2 flat in the east channel, under the swing", slab((c * 16.0, sn * 16.0, pt_ / 2 + 0.3), (-sn, c, 0), (c, sn, 0), (pw, pl, pt_))),
                ("3 at the rise's edge, still over the flange", slab((c * 26.0, sn * 26.0, pt_ / 2 + 0.3), (-sn, c, 0), (c, sn, 0), (pw, pl, pt_))),
                ("4 rising through the sole into the east room", slab(((qx0 + qx1) / 2, (qy0 + qy1) / 2, 12.5), (1, 0, 0), (0, 1, 0), (pt_, pw, pl)))]
    add("ref_tilt_plug", stations)
    px_, py_, pz_ = tg.PAIR
    add("ref_tilt_pairs", [(f"pair {i + 1} of 6, {px_:.0f} x {py_:.0f} x {pz_:.0f} standing (ASSUMED size)", brick(x - pz_ / 2, y - py_ / 2, z - px_ / 2, x + pz_ / 2, y + py_ / 2, z + px_ / 2)) for i, (x, y, z) in enumerate(tg.PAIRS4)])
    add("ref_tilt_wires", [(f"{name}: {dia:.1f} mm", join(*[tb.createSphere(wp(*p), cm(dia / 2)) for p in pts], *[rod(p, q, dia) for p, q in zip(pts, pts[1:])])) for name, dia, pts in tg.WIRE_RUNS4])


def build_tilt():
    """The tilt stage alone, on a pan stage that is already there."""
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    for i in range(design.userParameters.count):                              # the base's and the pan stage's own: the same parameters (TLT-29)
        up_ = design.userParameters.item(i)
        if up_.unit == "mm":
            P[up_.name] = up_.value * 10
    for name, v, comment in PARAMS:
        design.userParameters.add(name, VI.createByString(f"{v} mm"), "mm", comment)
        P[name] = v
    build_axis(design.rootComponent)
    build_rest(design.rootComponent, design)
    app.activeViewport.fit()


def build():
    bp.build()
    build_tilt()
