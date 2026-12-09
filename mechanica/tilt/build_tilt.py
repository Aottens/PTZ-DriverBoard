"""Builds the tilt stage in outer form F174S (specs/modules/tilt.md; owner's choice, S1-21) on the pan stage's flange in the active Fusion design.

Run inside Fusion: exec this file with HERE set to its folder, then call build() (base and pan stage first, mechanica/pan/build_pan.py)
or build_tilt() (the tilt stage alone, on a pan stage that is there). The layout's numbers live in tilt_geom.py: FORMS6["F174S"] and
its modes --cables, --sensor, --drive, --mount, --harness and --details; the fifth pass's numbers that F174S keeps are moved by DY along y
and DZ along z, as --details lists. Sizes in mm; x across, y from the pan axis to the back, z up from the pan flange's face.

The form: a sole disc of 174 on the flange and one arm on it, its back the base's cylinder of the same size, its head a cylinder about the
tilt axis, a concave fillet of 15 between arm and sole, one rounding along the whole back edge (10 on the arm's rim, 6 on the sole's).
The arm's back is a lid inside that rounding, hooked under the head and held by two screws low. Inside, from the arm's face back: both
bearings in one block in the head with a spacer between their inner rings, the motor under the block with its shaft to the back, on a plate
that slides on two rails and is pushed down by a jack; behind the block the tilt pulley, the belt and the sensor's bridge on two posts.

How the bodies are made: sole, arm and lid are cut from one solid that Fusion rounds (and a second one, 3 mm inside it, that gives the
lid's inside); everything else is added and cut as temporary solids and lands as base features. Shaft and pulleys are the pan stage's own
profiles (build_pan.py), drawn along the tilt axis and moved onto it. Fit sizes are read from the design's user parameters when this runs:
change one, then run `fusion_tilt.py tilt` again (TLT-29: the bodies do not follow a parameter by themselves).

print_tilt_* are printed, koop_tilt_* are bought, ref_tilt_* are references. Loose copies stand at x = LOOSE_X.
How each printed part lies is BED in check_tilt.py.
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
    ("tilt_shaft_d", tg.SHAFT_D, "Tilt: the shaft's journal: slides through a 30 mm bearing bore (6806); the pan stage's shaft_d is its own, for a 6807"),
    ("tilt_bore_d", tg.SHAFT_BORE6, "Tilt: the shaft's bore"),
    ("yoke_spigot_d", tg.SPIGOT6[0], "Tilt: the sole's spigot in the flange's 20 mm centring recess"),
    ("tilt_flange_d", 72.0, "Tilt: the shaft's flange; the disc's pocket is this + 2 x fit_clr"),
    ("clamp_side_hole_d", 6.6, "Tilt: holes in the disc's floor for the clamp's two 1/4 inch-20 screws"),
    ("magnet_pocket_d", tg.POCKET_D, "Tilt: pocket in the shaft's spigot for the 6 mm magnet"),
    ("stop_fit", 0.2, "Tilt: per side round a stop filler in its groove"),
    ("hook_fit", tg.HOOK6["fit"], "Tilt: between the lid's tongue and the lip under the head (fit test)"),
    ("post_fit", tg.POST_FIT6, "Tilt: per side between the sensor bridge's collars and its two posts: more lets the chip sit off the axis (S1-34: 0.05, the fit test's coupons print 0.0, 0.05, 0.10)"),
]

# --- form F174S ---------------------------------------------------------------------------------------------------------------------
FM = tg.FORMS6["F174S"]
F, H, R, XI, HALF, TOP, UNDER = tg.RIM_TO_FLANGE, FM["h"], FM["back"], FM["xi"], FM["half"], FM["top"], tg.SOLE_UNDER
RB, SR, FIL, WALL = FM["rb"], FM["sr"], FM["fil"], tg.wall6(FM)
DY, DZ = tg.rear6(FM) - tg.PULLEY5[1], H - tg.H          # the rule --details gives for what F174S keeps of the fifth pass
INNER = HALF - WALL                                      # 44: the rooms' walls and the head's inside
BEAR_F = tg.BEARING5_F                                   # the front bearing stays at the face
BEAR_R = tuple(v + DY for v in tg.BEARING5_R)
PULLEY = tuple(v + DY for v in tg.PULLEY5)
MAGNET, BOARD, BELT_Y = tg.MAGNET5 + DY, tg.BOARD5 + DY, tg.BELT5_Y + DY
BRIDGE = tuple(v + DY for v in tg.BRIDGE5)
FEET = [(x, z + DZ) for x, z in tg.BRIDGE5_FEET]
MOTOR_Y = (XI + WALL + tg.R1_TAIL, XI + WALL + tg.R1_TAIL + tg.R1_MOTOR)
PLATE = (MOTOR_Y[1], MOTOR_Y[1] + tg.PLATE5[1] - tg.PLATE5[0])
BELTS, SLOT = tg.belts6(FM)                              # belt lengths; the motor's axis below the tilt axis
SETUPS = {name: (tg.SETUPS[name][0], BELTS[name]) for name in tg.SETUPS}
C75, C65 = tg.centres(*SETUPS["7.5:1"]), tg.centres(*SETUPS["6.5:1"])
ROOF = tg.bay6(FM)[1]                                    # 76.6: the motor room's roof
RAIL_OUT = tg.bay6(FM)[2]                                # 25.15
RAIL_IN = RAIL_OUT - tg.RAIL_MIN                         # 22.15
FIN_IN = tg.PLATE5_HALF + tg.R3_PASS                     # 31
FIN_OUT = FIN_IN + tg.FIN5[1]                            # 32.6
FIN_TOP = 88.0 + DZ
FLANGE_Z = TOP + tg.FLANGE5[1] - tg.FOOT_TOP             # 29.5
LID_W = tg.LID6["open"]
LID_IN = R - tg.LID_T                                    # 84: the lid's inside
PLATE_Z = [H - sum(SLOT) / 2 + s * tg.PLATE5_SCREW[1] for s in (1, -1)]   # 60.16, 38.16
FIL_C = (HALF + FIL, TOP + FIL)                          # the concave fillet's centre (|x|, z)

EDGE = 1.5                                       # the break on the arm's face, the sole's lower rim and the disc (the block model's)
LOOSE_X = 200.0
BOSS_D = 62.8                                    # through the pan cover's hole of 66
SIX = [polar(tg.YOKE_R, a) for a in tg.YOKE_ANGLES]
SCREW_X = tg.MOTOR_SCREW_X
D1 = XI - tg.DISC_GAP - tg.DISC_T5               # -1.5: the disc's face towards the camera, where the clamp stands
DB = XI - tg.DISC_GAP                            # 8.0: its back, and the flange's
FL = DB - tg.SHAFT_FLANGE[1]                     # 3.5: the flange's front, the floor's back
SIDE = [(-tg.CLAMP_SIDE[1], tg.CLAMP_SIDE[0]), (-tg.CLAMP_SIDE[1], -tg.CLAMP_SIDE[0])]   # the clamp's two 1/4" holes (x, z from the axis). ASSUMED: shows on the test piece
TURN = 30.0                                      # the pan shaft's pattern of ties and grooves, turned this far about the tilt axis
WEB = (MAGNET - 6.0, MAGNET - 3.0)               # 63.9 .. 66.9: the pulley's web under the ties' heads
KEY_END = WEB[0] - 0.5                           # the pulley's keyed bore ends here; the shaft 0.5 before it
SPIGOT_END = KEY_END - 0.5                       # the shaft's journal ends; the spigot runs on to the magnet's face
LIP = 0.5                                        # the lip that holds the sensor board in its slot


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


GROOVE_R = tg.SHAFT_D / 2 - 2.0                  # 12.95: the grooves' floor, 2 mm deep as the pan shaft's


def keyed_bore(part, z, h):
    """bp.keyed_bore on the tilt shaft's own diameter: a bore that slides on the shaft, with three tabs for its grooves."""
    cyl(part, 0, 0, "tilt_shaft_d + 0.4 mm", z, h, CUT)
    polys(part, [radial(a, GROOVE_R + bp.KEY_FIT, P["tilt_shaft_d"] / 2 + 1.0, bp.L.GROOVE_W - 2 * bp.KEY_FIT, 0, 0) for a in tg.GROOVES], z, h, JOIN)


def build_axis(root):
    """Shaft (with the magnet's spigot, one piece) and the two pulleys (TLT-13, TLT-15, TLT-18, TLT-47)."""
    p0, p1 = PULLEY
    ties = [polar(tg.TIE_R6, a) for a in tg.TIES]                              # the pan stage's angles; each part is turned afterwards
    s = Part(root, "print_tilt_shaft")                                         # stands on its flange when printed
    j0, sh, fl, face = T(SPIGOT_END), T(BEAR_F[0]), T(DB), T(FL)
    cyl(s, 0, 0, "tilt_shaft_d", j0, sh - j0, NEW)
    cyl(s, 0, 0, tg.RING_D, sh, fl - sh, JOIN)                                 # a shoulder on the front bearing's inner ring, across the shadow gap
    cyl(s, 0, 0, "tilt_flange_d", fl, face - fl, JOIN)
    polys(s, [radial(a, GROOVE_R, P["tilt_shaft_d"] / 2 + 2.0, bp.L.GROOVE_W, 0, 0) for a in tg.GROOVES], j0, sh - j0, CUT)
    cyl(s, 0, 0, "tilt_bore_d", T(SPIGOT_END - 1.6), face - T(SPIGOT_END - 1.6), CUT)   # to y 61.3
    holes(s, ties, "m3_clear_d", j0, face - j0)
    r = (5.5 + 2 * P["fit_clr"]) / math.sqrt(3)                                # nyloc nuts M3, captive between the flange and the disc's floor; a flat towards the bore
    nut_end = FL + tg.NUT3[2] + 1.0                                            # 8.5
    polys(s, [[(x + r * math.cos(math.radians(a + 30 + 60 * k)), y + r * math.sin(math.radians(a + 30 + 60 * k))) for k in range(6)] for a, (x, y) in zip(tg.TIES, ties)], face, -(nut_end - FL), CUT)
    holes(s, [turned(p) for p in SIDE], 11.8, face, -4.0)                      # room for the heads of the clamp's two screws
    disc4 = [turned((x, z)) for x, z, _, _ in tg.disc_screws6()]
    holes(s, disc4, "m3_clear_d", fl, face - fl)                               # the disc's four screws, through the flange
    holes(s, disc4, tg.INSERT6[1], fl, tg.INSERT6[0])                          # short heat-set inserts, set from the flange's back (TLT-48)
    cyl(s, 0, 0, tg.SPIGOT_D, T(MAGNET), MAGNET - SPIGOT_END, JOIN)            # the spigot that carries the magnet (TLT-18, TLT-19)
    cyl(s, 0, 0, "magnet_pocket_d", T(MAGNET), tg.MAGNET_H, CUT)
    move(s, m_axis(TURN))

    for teeth, dx in ((120, 0.0), (104, LOOSE_X)):
        p = Part(root, f"print_tilt_pulley_{teeth}T")                          # prints with its rear flange down
        cyl(p, 0, 0, 2 * (tg.PULLEY5_R if teeth == 120 else teeth / math.pi + 1.8), T(p1), 1.0, NEW)
        poly(p, bp.gt2(teeth), T(p1 - 1.0), p1 - p0 - 2.0, JOIN)
        cyl(p, 0, 0, 2 * (teeth / math.pi + 0.75), T(p0 + 1.0), 1.0, JOIN)     # the front flange is a lip of 1 mm over the teeth
        cyl(p, 0, 0, tg.RING_D, T(p0), p0 - BEAR_R[1], JOIN)                   # a hub on the rear bearing's inner ring
        keyed_bore(p, T(KEY_END), KEY_END - BEAR_R[1])
        cyl(p, 0, 0, tg.HUB_HOLE_D, T(p1), p1 - KEY_END, CUT)                  # round the spigot
        holes(p, ties, "m3_clear_d", T(p1), p1 - BEAR_R[1])
        holes(p, ties, 6.0, T(p1), p1 - WEB[1])                                # the ties' heads
        move(p, m_axis(TURN, dx))


def build_rest(root, design):
    """Sole, arm, lid, disc and the small parts as temporary solids; then the bought parts and the references."""
    tb = adsk.fusion.TemporaryBRepManager.get()
    UNION, DIFF, INTER = (adsk.fusion.BooleanTypes.UnionBooleanType, adsk.fusion.BooleanTypes.DifferenceBooleanType, adsk.fusion.BooleanTypes.IntersectionBooleanType)
    z0 = P["rim_z"] + F
    fit, clr = P["bearing_fit"], P["fit_clr"]
    ins_d, ins_l, m3 = P["insert_hole_d"], P["insert_depth"], P["m3_clear_d"]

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

    def copy(b):
        return tb.copy(b)

    def both(fn):
        """The same solid on either side: fn(1) and fn(-1)."""
        return [fn(1), fn(-1)]

    def ring(r0, r1, y0, y1, x=0.0, z=0.0):
        return cut(ax(x, z, y0, y1, 2 * r1), ax(x, z, y0, y1, 2 * r0))

    def between(a0, a1, body):
        """What of `body` lies between two angles about the tilt axis, less than half a turn apart (degrees from +x towards +z)."""
        d0, d1 = (math.cos(math.radians(a0)), math.sin(math.radians(a0))), (math.cos(math.radians(a1)), math.sin(math.radians(a1)))
        return op(body, INTER, half((0, 0, H), (d0[1], 0, -d0[0])), half((0, 0, H), (-d1[1], 0, d1[0])))

    def sector(a0, a1, r0, r1, y0, y1):
        return between(a0, a1, ring(r0, r1, y0, y1))

    def slot_z(x, y0, y1, za, zb, d):
        """A hole along y that can move from za to zb."""
        return join(brick(x - d / 2, y0, za, x + d / 2, y1, zb), rod((x, y0, za), (x, y1, za), d), rod((x, y0, zb), (x, y1, zb), d))

    def hexz(x, y, za, zb, af):
        """A hex prism along z, two flats square to x."""
        s3 = [slab((x, y, (za + zb) / 2), (math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k)), 0), (0, 0, 1), (af, zb - za, 12.0)) for k in range(3)]
        return op(s3[0], INTER, *s3[1:])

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

    def loose(b, dz=0.0):
        m = adsk.core.Matrix3D.create()
        m.translation = V3.create(cm(LOOSE_X), 0, cm(dz))
        tb.transform(b, m)
        return b

    # --- the outer form: sole, arm and the concave fillet between them as one solid, one rounding along the back edge (TLT-43) ---
    def rounded(h_, back, rb, sr, chamfer, extra=()):
        """The form with half width h_ and its back on `back`: the outer one, or the one LID_T inside it (the same call, radii less LID_T)."""
        fil, top = FIL_C[0] - h_, FIL_C[1] - (FIL_C[0] - h_)
        plan = op(brick(-h_, XI, top - 1.0, h_, back + 5, H + h_ + 5), INTER, up(0, 0, top - 6.0, H + h_ + 10, 2 * back))
        side = join(brick(-h_, 0, top - 6.0, h_, back + 5, H), rod((0, 0, H), (0, back + 5, H), 2 * h_))
        form = join(up(0, 0, UNDER, top, 2 * back), op(plan, INTER, side), *extra)
        for s in (1, -1):                                                   # the concave fillet, one strip a side
            strip = cut(brick(s * (h_ - 0.1), XI, top - sr, s * FIL_C[0], back + 5, FIL_C[1]), rod((s * FIL_C[0], 0, FIL_C[1]), (s * FIL_C[0], back + 6, FIL_C[1]), 2 * fil))
            join(form, op(strip, INTER, up(0, 0, top - sr - 1, FIL_C[1] + 1, 2 * back)))
        toe_d = 0.22 * rb                                                   # a point at the fillet's toe: kept by a rounding of sr, gone at rb
        az = FIL_C[0] - 0.1
        for flips in ((0, 0), (1, 1), (0, 1), (1, 0)):                      # which end of each arc Fusion calls the start is not known: try, then look
            occ = add("tmp_tilt_form", [("form", copy(form))])
            comp = occ.component
            body = comp.bRepBodies.item(0)
            const_rb, const_sr, arcs = adsk.core.ObjectCollection.create(), adsk.core.ObjectCollection.create(), {1: adsk.core.ObjectCollection.create(), -1: adsk.core.ObjectCollection.create()}
            for e, x, y, z in edges_of(body):
                if abs(math.hypot(x, y) - back) > 0.01 or z < top - 0.01:
                    continue
                if abs(z - top) < 0.01:
                    const_sr.add(e)
                elif z < FIL_C[1] and abs(x) > h_ + 0.01:
                    arcs[1 if x > 0 else -1].add(e)
                else:
                    const_rb.add(e)
            fi = comp.features.filletFeatures.createInput()
            sets = fi.edgeSetInputs
            sets.addConstantRadiusEdgeSet(const_rb, VI.createByReal(cm(rb)), False)
            sets.addConstantRadiusEdgeSet(const_sr, VI.createByReal(cm(sr)), False)
            for s, flip in zip((1, -1), flips):
                a, b = (sr, rb) if flip else (rb, sr)
                sets.addVariableRadiusEdgeSet(arcs[s], VI.createByReal(cm(a)), VI.createByReal(cm(b)), False)
            try:
                comp.features.filletFeatures.add(fi)
            except RuntimeError as err:
                print("fillet", back, flips, "refused:", err)
                occ.deleteMe()
                continue
            body = comp.bRepBodies.item(0)
            kept = [body.pointContainment(wp(s * az, math.sqrt((back - toe_d) ** 2 - az ** 2), top - toe_d)) == adsk.fusion.PointContainment.PointInsidePointContainment for s in (1, -1)]
            if all(kept):
                break
            print("fillet", back, flips, "has the wrong radius at the toe:", kept)
            occ.deleteMe()
        else:
            raise RuntimeError("Fusion refuses the varying radius on the back edge (TLT-43): stop and ask the owner, a constant radius is the owner's choice")
        if chamfer:                                                         # the arm's face and the sole's lower rim
            edges = adsk.core.ObjectCollection.create()
            for e, x, y, z in edges_of(comp.bRepBodies.item(0)):
                if (abs(math.hypot(x, y) - back) < 0.01 and abs(z - UNDER) < 0.01) or (abs(y - XI) < 0.01 and z > top + 0.01):
                    edges.add(e)
            ci = comp.features.chamferFeatures.createInput2()
            ci.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, VI.createByReal(cm(EDGE)), False)
            comp.features.chamferFeatures.add(ci)
        out = copy(comp.bRepBodies.item(0))
        occ.deleteMe()
        return out

    def edges_of(body):
        """(edge, x, y, z) at each sharp edge's middle, z from the flange's face."""
        for e in body.edges:
            ev = e.evaluator
            _, a, b = ev.getParameterExtents()
            _, pt = ev.getPointAtParameter((a + b) / 2)
            n = [f.evaluator.getNormalAtPoint(pt)[1] for f in e.faces]
            if len(n) == 2 and abs(n[0].dotProduct(n[1])) < 0.999:
                yield e, pt.x * 10, pt.y * 10, pt.z * 10 - z0

    form = rounded(HALF, R, RB, SR, True, (up(0, 0, 0, UNDER, BOSS_D), up(0, 0, -tg.SPIGOT6[1], 0, P["yoke_spigot_d"])))
    inner = rounded(INNER, LID_IN, RB - tg.LID_T, SR - tg.LID_T, False)

    def tomb(w, zb):
        return join(brick(-w, 40.0, zb, w, R + 5, H), rod((0, 40.0, H), (0, R + 5, H), 2 * w))

    seam, sock, fseam = tg.LID6["seam"], tg.FOOT6["sock"], tg.FOOT6["seam"]
    toe = FIL_C[0]                                                              # 62
    def recess(xw, off, zhi):
        """The recess in the sole's top (S1-23, FOOT6): straight back at |x| xw to r `turn`, then radially out from the pan axis; off moves the radial part `off` towards the arm."""
        yt = math.sqrt(tg.FOOT6["turn"] ** 2 - (toe + fseam) ** 2)                # 51.64: where the sole's wall turns
        dx, dy = (toe + fseam) / tg.FOOT6["turn"], yt / tg.FOOT6["turn"]          # the radial wall's direction
        px, py = (toe + fseam) - off * dy, yt + off * dx                          # a point on the (offset) radial line
        ys = py - (px - xw) * dy / dx                                             # where it meets the straight wall x = xw
        out = []
        for s in (1, -1):
            out.append(brick(s * HALF, XI, TOP - sock, s * xw, ys, zhi))
            out.append(op(brick(s * HALF, ys - 0.01, TOP - sock, s * 200, 200, zhi), INTER, half((s * px, py, 0), (s * dy, -dx, 0))))
        return join(*out)
    whole = op(copy(form), INTER, brick(-100, -100, TOP, 100, 100, 200))
    join(whole, op(copy(form), INTER, recess(toe, fseam, TOP)))                  # the fillet's foot, 1.6 deep in the sole; its toe follows the sole's wall, the seam inside
    sole = cut(op(form, INTER, brick(-100, -100, -5, 100, 100, TOP)), recess(toe + fseam, 0.0, TOP + 1))
    lid = op(copy(whole), INTER, cut(tomb(LID_W - seam, TOP + seam), copy(inner)))
    form_whole = copy(whole)
    arm = cut(whole, cut(tomb(LID_W, TOP), copy(inner)))
    env, outer = copy(arm), copy(form_whole)                                    # what is added inside the arm stays inside this
    inside = lambda b: op(op(b, INTER, copy(env)), INTER, up(0, 0, 0, H + 60, 2 * (LID_IN - 0.3)))   # and 0.3 mm short of the lid
    room = lambda b: op(b, INTER, copy(inner))                                  # a room ends at the walls

    # --- the arm: its rooms, cut from the back ---
    (f0, f1), (r0, r1) = BEAR_F, BEAR_R
    wall = XI + WALL
    m0, m1 = MOTOR_Y
    pl0, pl1 = PLATE
    (g0, g1), gd, fa, ga = tg.STOP4
    b0, b1 = BRIDGE
    (px0, px1), (pz0, pz1) = tg.PORT6
    wl, (wz0, wz1) = tg.WINDOW6
    seat = tg.MOTOR_SQ / 2 + tg.R3_PASS                                         # the lug's top over the motor's axis
    yj = r1 - tg.JACK_IN6 - tg.NUT3[1] / 2                                      # the jack's axis
    pk = tg.SPAN55[0] / 2 + tg.R3_PASS
    roof_p = H - SLOT[0] + seat + tg.SPAN55[1] + tg.R4_SPARE                    # 82.15
    nut_z = roof_p + tg.WALL_MIN6 + tg.JACK_FIT6                                # 83.95
    bore_end = H - 21.0 - tg.WALL_MIN6
    nut_w = tg.NUT3[0] + 0.6
    cut(arm,
        ax(0, 0, XI - 0.1, f1, 42.0 + fit),                                     # the front bearing, in from the camera's face against the rib
        ax(0, 0, f1 - 0.01, f1 + 1.5, 39.0, tg.RIB5_BORE), ax(0, 0, f1 + 1.49, r0 + 0.01, tg.RIB5_BORE),   # the rib's bore: a shoulder of 1.5 on a cone
        ax(0, 0, r0, r1 + 0.1, 42.0 + fit),                                     # the rear bearing, in from the back
        *[ax(20.2 * math.cos(math.radians(a)), 20.2 * math.sin(math.radians(a)), f1 - 0.01, r0 + 0.01, 3.2) for a in (90, 210, 330)],   # drive-out holes
        cut(ring(g0, g1, XI - 0.1, XI + gd), sector(270 - (180 - ga), 270 + (180 - ga), 30.0, 50.0, XI - 0.2, XI + 10)),   # the stop's groove, behind the disc
        brick(-RAIL_IN, wall, TOP, RAIL_IN, m1 + 0.01, ROOF),                   # the motor's room
        *both(lambda s: room(brick(s * RAIL_OUT, wall, TOP, s * INNER, m1 + 0.01, ROOF))),   # a bay either side
        room(brick(-INNER, m1, TOP, INNER, R + 5, ROOF)),                       # behind the rails: the plate's way in
        room(join(brick(-INNER, r1, ROOF - 0.01, INNER, R + 5, H), ax(0, 0, r1, R + 5, 2 * INNER))),   # the pulley's room
        brick(px0, XI - 1, pz0, px1, wall + 0.1, pz1),                          # the port in the face (TLT-43 d)
        brick(RAIL_IN - 0.1, wall, wz0, RAIL_OUT + 0.1, wall + wl, wz1),        # the window in the east rail
        brick(-pk, yj - pk, ROOF - 0.01, pk, r1 + 0.1, roof_p),                 # the jack's pocket over the plate's lug (TLT-46)
        brick(-nut_w / 2, yj - tg.NUT3[1] / 2, roof_p + tg.WALL_MIN6, nut_w / 2, r1 + 0.1, nut_z + tg.NUT3[2]),   # the nut's slot, open to the back
        up(0, yj, roof_p - 0.1, bore_end, 3.4))                                 # the bolt's bore
    ex, ey1 = tg.RAIL_END6[1], tg.RAIL_END6[0]                                  # 29.95, from y 40.6
    y_flare = pl0 - (FIN_OUT - ex)                                              # 51.85
    sz0, sz1 = tg.SADDLE6["boss_z"]
    s0, sw, sd, nd = tg.SADDLE6["slot"]
    ry, lane_x, sz = tg.STRAIN6[0], (FIN_OUT + INNER) / 2, tg.STRAIN6[1]        # 40, 38.3, 41.5
    face_y = tg.SADDLE6["face"]
    bz, by0 = tg.LID6["block"][0], tg.LID6["block"][1] + DY                     # 35.0, 60.2
    flx = tg.FLANGE5[0]
    h6 = tg.HOOK6
    in_top = LID_IN - (RB - tg.LID_T) + math.sqrt((RB - tg.LID_T) ** 2 - (LID_W - tg.LID6["seam"] - (HALF - RB)) ** 2)   # 81.2: the lid's inside at its upper edge
    lip0, lip1 = in_top + h6["lip_y"][0], in_top + h6["lip_y"][1]               # 78.4, 80.9
    la = h6["lip"]
    c0 = FIN_OUT                                                                # clip A on the east fin
    ch, deep, (nw, nl), cw_, clong = tg.CLIP6["ch"], tg.CLIP6["deep"], tg.CLIP6["nib"], tg.CLIP6["wall"], tg.CLIP6["long"]
    ay = tg.CLIP6["a_y"]                                                        # 69.9: the floor's rear face
    az0, az1 = FIN_TOP - clong, FIN_TOP
    adds = [ax(x, z - H, r1 - 0.1, b0, tg.POST5_D) for x, z in FEET]            # the sensor bridge's two posts
    adds += [between(90 - la, 90 + la, join(ring(h6["lip_r"], INNER + 0.05, lip0, lip1),       # the hook's lip, on 45 degrees to the wall before it
                                            cut(ax(0, 0, lip0 - (INNER - h6["lip_r"]), lip0 + 0.01, 2 * INNER + 0.1), ax(0, 0, lip0 - (INNER - h6["lip_r"]), lip0 + 0.01, 2 * INNER, 2 * h6["lip_r"]))))]
    for s in (1, -1):
        adds += [op(brick(s * (RAIL_OUT - 0.05), ey1, TOP, s * ex, pl0, ROOF), INTER, half((s * RAIL_OUT, ey1, 0), (s, -1, 0))),   # the rail's thick end
                 op(brick(s * (ex - 0.05), y_flare, TOP, s * FIN_OUT, pl0, ROOF), INTER, half((s * ex, y_flare, 0), (s, -1, 0))),
                 brick(s * FIN_IN, pl0 - 0.01, TOP, s * FIN_OUT, R + 5, FIN_TOP),   # the fin: wires outside, belt inside
                 brick(s * flx, wall - 0.01, TOP, s * INNER, R + 5, FLANGE_Z)]      # the joint's flange
    adds += [brick(c0 - 0.01, ay - cw_, az0, c0 + ch + cw_, ay, az1),           # clip A: floor, outer wall, two nibs, a gusset before the floor
             brick(c0 + ch, ay - 0.01, az0, c0 + ch + cw_, ay + deep + nl, az1),
             brick(c0 - 0.01, ay + deep, az0, c0 + nw, ay + deep + nl, az1),
             brick(c0 + ch - nw, ay + deep, az0, c0 + ch + 0.01, ay + deep + nl, az1),
             op(brick(c0 - 0.01, ay - cw_ - (ch + cw_), az0, c0 + ch + cw_, ay - cw_ + 0.01, az1), INTER, half((c0, ay - cw_ - (ch + cw_), 0), (1, -1, 0)))]
    join(arm, *[inside(b) for b in adds])
    # the lead slot (S1-32, R3): through the east rail and its thick end, from the window back to the plate, LEAD_SLOT6 high about the middle of the motor's travel: the motor's lead bushing goes in along it, tail first
    lead_z = H - sum(SLOT) / 2
    lead = [brick(RAIL_IN - 0.1, wall + wl - 0.01, lead_z - tg.LEAD_SLOT6 / 2, RAIL_OUT + 0.1, ey1, lead_z + tg.LEAD_SLOT6 / 2),
            brick(RAIL_IN - 0.1, ey1 - 0.01, lead_z - tg.LEAD_SLOT6 / 2, FIN_OUT + 0.1, pl0 + 0.01, lead_z + tg.LEAD_SLOT6 / 2)]
    cut(arm, *lead)
    blocks = [op(brick(s * FIN_IN, by0, TOP, s * INNER, R + 5, bz), INTER, half((0, by0, FLANGE_Z), (0, -1, 1))) for s in (1, -1)]   # the lid's screw bosses: their faces are the lid's inside
    boss = op(brick(tg.SADDLE6["west"], face_y, sz0, INNER, ry, sz1), INTER, half((INNER, face_y, 0), (-1, -1, 0)))   # the strain relief's boss (TLT-44), its own wall closes the slot's west side (S1-23)
    join(arm, *[op(b, INTER, copy(env)) for b in blocks + [boss]])
    at = lambda x, z, r: (x / R * r, math.sqrt(R * R - x * x) / R * r, z)       # on the lid's screw at (x, z), r from the pan axis
    lid_screws = [(s * tg.LID6["screw"][0], TOP + tg.LID6["screw"][1]) for s in (1, -1)]
    cut(arm,
        *[up(x, y, TOP - 0.01, TOP + tg.JOINT4_HOLE, ins_d) for x, y in tg.JOINT5],   # the joint's inserts, pressed in from below
        *[up(x, y, TOP - 0.01, TOP + 4.3, 4.2) for x, y in tg.PINS5],
        *[rod((s * tg.PLATE5_SCREW[0], pl0 + 0.01, z), (s * tg.PLATE5_SCREW[0], pl0 - tg.INSERT_STD6[2], z), ins_d) for s in (1, -1) for z in PLATE_Z],
        *[ax(x, z - H, b0 - ins_l, b0 + 0.01, ins_d) for x, z in FEET],
        *[rod(at(x, z, LID_IN + 0.01), at(x, z, LID_IN - tg.LID6["hole"]), tg.INSERT6[1]) for x, z in lid_screws],
        brick(s0 - 0.01, ry - sd, sz0 - 0.1, s0 + sw, ry + 0.01, sz1 + 0.1),     # the cables' slot in the boss
        rod((lane_x, ry + 0.01, sz), (lane_x, ry - tg.SADDLE6["hole"], sz), tg.INSERT_STD6[1]))

    # --- the lid: the back's shell, a tongue with a bead under the head, two countersunk screws low ---
    t0r, t1r = h6["tongue_r"][0], h6["lip_r"] - P["hook_fit"]
    bead0, bead1 = in_top + h6["bead_y"][0], in_top + h6["bead_y"][1]            # 75.9, 78.1
    br, ta = h6["bead_r"], h6["tongue"]
    slope = br - t1r                                                            # the bead's rear face: down on 45 degrees to the tongue's top, parallel to the lip's (S1-23)
    hook = join(sector(90 - ta, 90 + ta, t0r, t1r, bead0, LID_IN + 0.5), sector(90 - ta, 90 + ta, t1r - 0.05, br, bead0, bead1 + 0.01),
                between(90 - ta, 90 + ta, cut(ax(0, 0, bead1, bead1 + slope, 2 * br, 2 * t1r), ax(0, 0, bead1 - 0.1, bead1 + slope + 0.1, 2 * (t1r - 0.05)))),
                op(brick(-h6["gusset"] / 2, bead0, H + t0r - (LID_IN - bead0), h6["gusset"] / 2, LID_IN + 0.5, H + t0r + 0.05), INTER,
                   half((0, bead0, H + t0r), (0, -1, -1)), ax(0, 0, bead0, LID_IN + 0.5, 2 * t0r + 0.1)))   # and a gusset under it: the lid prints standing
    join(lid, op(hook, INTER, outer))
    cut(lid, *[rod(at(x, z, LID_IN - 0.1), at(x, z, R + 0.1), m3) for x, z in lid_screws], *[rod(at(x, z, R - 1.45), at(x, z, R + 0.05), m3, 6.4) for x, z in lid_screws])

    # --- the sole ---
    cw, top6, wide6, ang = tg.CH6_W, tg.CH6_TOP, tg.CH6_W_SKIN, tg.CH6_ANGLE
    sb, sh, sm = tg.SOLE_BORE6, tg.SPIGOT6[1], tg.SOLE_MOUTH6
    rise_x = (RAIL_OUT, min(x for x, _ in tg.JOINT5 if x > 0) - 3.0 - tg.WALL_MIN6)   # 25.15 .. 33.40: a wall to the joint's counterbore
    rise_y = (13.5, 13.5 + tg.RISE6[1])                                         # 13.5 .. 37.5
    skin = cut(up(0, 0, -3.0, UNDER + tg.SKIN5, 2 * R + 10), up(0, 0, -4.0, UNDER + tg.SKIN5 + 1, BOSS_D))
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    along, across = (c, sn, 0), (-sn, c, 0)
    channel = join(slab((c * 31.0 / 2, sn * 31.0 / 2, (top6 - 1.0) / 2), along, across, (31.02, cw, top6 + 1.0)),   # 16 wide to r 31, 24 wide beyond, a skin under it
                   slab((c * 45.5, sn * 45.5, (top6 - 1.0) / 2), along, across, (29.0, wide6, top6 + 1.0)))
    op(channel, INTER, brick(-100, -100, -5, rise_x[1], 100, 50))                # it ends in the rise: the wall to the joint's counterbore at (38, 16)
    join(channel, brick(rise_x[0], rise_y[0], UNDER, rise_x[1], rise_y[1], TOP + 1))
    seat_j = UNDER + tg.JOINT4_HEAD + DZ                                         # 10.5: the joint's heads, 6 mm of M3 x 16 in the arm
    # the channel's floor (S1-33, TLT-04): CH6_FLOOR thick from the flange's face, from a straight edge MOUTH6[0] from the pan axis (square to the channel, so the sole prints it as a plain bridge from wall to wall)
    # to the boss's edge, where the skin goes on. The edge is rounded MOUTH_R6 above and broken SOLE_MOUTH6 below; a 45 degree gusset in each lower corner before the edge
    ms6, mg6, m06 = tg.MOUTH6
    fl6, rr6 = tg.CH6_FLOOR, tg.MOUTH_R6
    cpt = lambda u, v, z: (c * u - sn * v, sn * u + c * v, z)                    # a point in the channel's frame (along, across, z from the flange) in the model's
    floor6 = op(slab(cpt(ms6 + 40.0, 0, (fl6 - 1.0) / 2), along, across, (80.0, 40.0, fl6 + 1.0)), INTER, up(0, 0, -2.0, fl6 + 1.0, BOSS_D))
    cut(floor6, cut(slab(cpt(ms6 + rr6 / 2 - 0.005, 0, fl6 - rr6 / 2 + 0.005), along, across, (rr6 + 0.01, 40.0, rr6 + 0.01)), rod(cpt(ms6 + rr6, -25.0, fl6 - rr6), cpt(ms6 + rr6, 25.0, fl6 - rr6), 2 * rr6)),   # the round
        op(slab(cpt(ms6 + sm / 2, 0, sm / 2), along, across, (sm + 0.02, 40.0, sm + 0.02)), INTER, half(cpt(ms6 + sm, 0, 0), (c, sn, 1))))                                                   # the break
    gussets = [op(slab(cpt((m06 + ms6) / 2, s * (cw / 2 - mg6 / 2 + 0.025), mg6 / 2), along, across, (ms6 - m06, mg6 + 0.05, mg6)), INTER, half(cpt(m06, s * (cw / 2 - mg6), 0), (s * sn, -s * c, 1))) for s in (1, -1)]
    cut(sole,
        cut(cut(channel, skin), copy(floor6)),
        cut(up(0, 0, -2.0, top6, sb), copy(floor6)),                             # the bore: 16.6, not the pan shaft's 18 (S1-29); the floor's edge stays where MOUTH6 puts it
        *[up(x, y, -2.0, tg.FOOT_HEAD + 0.01, m3) for x, y in SIX], *[up(x, y, tg.FOOT_HEAD, TOP + 1, 6.5) for x, y in SIX],   # six M3 x 12 DIN 912 (TLT-02)
        *[up(x, y, UNDER - 1, TOP + 1, m3) for x, y in tg.JOINT5], *[up(x, y, UNDER - 1, seat_j, 6.0) for x, y in tg.JOINT5],   # the joint: M3 x 16 DIN 912 from below
        *[up(x, y, TOP - 4.3, TOP + 1, 4.2) for x, y in tg.PINS5])
    # the spigot back as a ring 1.6 wide (S1-29), left out over the channel between two radial ends (S1-30: whole, its arc there was 1.0 high with
    # the channel above it, printed over air). Its mouth to the pan's bore is broken all round; in the gap the cables turn over the pan flange's chamfer
    ga, gb = (math.radians(ang + sgn * tg.SPIGOT_GAP6) for sgn in (-1, 1))
    gap = lambda: op(up(0, 0, -sh - 0.1, 0, P["yoke_spigot_d"] + 2.0), INTER, half((0, 0, 0), (math.sin(ga), -math.cos(ga), 0)), half((0, 0, 0), (-math.sin(gb), math.cos(gb), 0)))
    join(sole, *gussets)
    cut(sole, gap())                                                             # and what the channel left of the form's own spigot beside it: two feathered ends
    join(sole, cut(up(0, 0, -sh, 0, P["yoke_spigot_d"]), up(0, 0, -2.0, 1.0, sb), up(0, 0, -sh - 0.01, -sh + sm, sb + 2 * sm + 0.02, sb), gap()))

    # --- the disc: as wide as the head, the clamp on its face, the shaft's flange in its back, the stop's finger on its back ---
    tr, (ta0, ta1), tie_d = tg.DISC_TIE6
    u0, wide, rdeep = tg.RECESS6

    def make_disc(turn):
        """The disc; turn rotates the finger and the cable's tie holes about the tilt axis (-90: position L, TLT-23)."""
        ties_ = [(tr * math.cos(math.radians(a + turn)), tr * math.sin(math.radians(a + turn))) for a in (ta0, ta1)]
        mid, chord = [(u + v) / 2 for u, v in zip(*ties_)], math.dist(*ties_)
        disc = join(ax(0, 0, D1, D1 + EDGE, 2 * HALF - 2 * EDGE, 2 * HALF), ax(0, 0, D1 + EDGE, DB - EDGE, 2 * HALF), ax(0, 0, DB - EDGE, DB, 2 * HALF, 2 * HALF - 2 * EDGE),
                    sector(90 + turn - fa, 90 + turn + fa, g0 + 0.5, g1 - 0.5, DB - 0.01, XI + gd - 0.5))
        return cut(disc, ax(0, 0, FL, DB + 0.1, P["tilt_flange_d"] + 2 * clr),
                   *[ax(x, z, D1 - 0.1, FL + 0.1, P["clamp_side_hole_d"]) for x, z in SIDE],
                   *[b for x, z, u, _ in tg.disc_screws6() for b in (ax(x, z, D1 - 0.1, FL + 0.1, m3), ax(x, z, D1 - 0.1, D1 + u + 0.01, 6.3), ax(x, z, D1 + u, D1 + u + 1.45, 6.3, m3))],
                   *[ax(tg.TIE_R6 * math.cos(math.radians(a)), tg.TIE_R6 * math.sin(math.radians(a)), D1 - 0.1, FL + 0.1, 3.6) for a in tg.TIES4],   # the ties' tips
                   brick(u0, D1 - 0.1, H - wide / 2, HALF + 1.0, D1 + rdeep, H + wide / 2),   # the fingers' recess (TLT-48)
                   *[ax(x, z, D1 - 0.1, DB + 0.1, tie_d) for x, z in ties_],    # a tie-wrap through the rim holds the camera's cable (TLT-25, TLT-36)
                   slab((mid[0], DB, H + mid[1]), ((ties_[1][0] - ties_[0][0]) / chord, 0, (ties_[1][1] - ties_[0][1]) / chord), (0, 1, 0), (chord, 3.0, 3.5)))

    disc, disc_l = make_disc(0.0), loose(make_disc(-90.0))

    # --- the motor's plate, drawn at 7.5:1; the sensor's bridge; the saddle; the spacer ---
    zm = H - C75
    zl, zu, _ = tg.PLATE5_Z
    ph = tg.PLATE5_HALF
    lug = tg.LUG6[0]
    plate = join(brick(-ph, pl0, zm + zl, ph, pl1, zm + zu), brick(-19.5, pl0, zm + zl - tg.PLATE5_DIP, 19.5, pl1, zm + zl + 0.01), brick(-lug, pl0, zm + zu - 0.01, lug, pl1, zm + seat))
    cut(plate, rod((0, pl0 - 0.1, zm), (0, pl1 + 0.1, zm), 22.4),               # the motor's boss
        *[rod((sx, pl0 - 0.1, zm + sz_), (sx, pl1 + 0.1, zm + sz_), m3) for sx in (-SCREW_X, SCREW_X) for sz_ in (-SCREW_X, SCREW_X)],
        *[rod((sx, pl1 - 1.45, zm + sz_), (sx, pl1 + 0.01, zm + sz_), m3, 6.3) for sx in (-SCREW_X, SCREW_X) for sz_ in (-SCREW_X, SCREW_X)],
        *[slot_z(s * tg.PLATE5_SCREW[0], pl0 - 0.1, pl1 + 0.1, zm + z - (H - SLOT[0]), zm + z - (H - SLOT[1]), m3) for s in (1, -1) for z in PLATE_Z])
    bd = BOARD
    stem, stem_lo = tg.BRIDGE_STEM5[0], FEET[0][1] - 3.5                        # |x| 15.5, z 81.5
    bw, bh = tg.SENSOR_BOARD[0] / 2 + tg.BOARD_FIT6, tg.SENSOR_BOARD[1] / 2 + tg.BOARD_FIT6   # the board's slot, BOARD_FIT6 a side all round (S1-34); open to the east, the board slides in from there; no header and no notch (S1-35)
    bridge = join(brick(-stem, b0, stem_lo, stem, b1, 113.5), brick(-13.7, b0, 113.4, 13.7, b1, H + 13.7),
                  cut(brick(-13.7, bd - LIP, H - 13.7, bw, b0 + 0.01, H + 13.7), brick(-bw, bd, H - bh, bw + 0.3, b0 + 0.02, H + bh)),   # the board's slot
                  *[ring(tg.POST5_D / 2 + P["post_fit"], 5.5, b0 - 2.5, b0 + 0.01, x, z - H) for x, z in FEET])
    cut(bridge, ax(0, 0, bd - LIP - 0.1, bd + 0.1, 10.4),                       # the chip looks through here
        *[ax(x, z - H, b0 - 0.1, b1 + 0.1, m3) for x, z in FEET], *[ax(x, z - H, b1 - 1.45, b1 + 0.01, m3, 6.3) for x, z in FEET])
    bx = stem                                                                   # clip B on the stem's east edge
    bz0 = H + tg.CLIP6["b_z"] - clong / 2                                       # 104.5
    floor = b1 - deep - nl                                                      # 74.25
    clip_b = cut(brick(bx - 0.01, floor - cw_, bz0, bx + 2 * cw_ + ch, b1, bz0 + clong), brick(bx + cw_, floor, bz0 - 0.1, bx + cw_ + ch, b1 + 0.1, bz0 + clong + 0.1))
    join(bridge, clip_b, brick(bx + cw_ - 0.01, b1 - nl, bz0, bx + cw_ + nw, b1, bz0 + clong), brick(bx + cw_ + ch - nw, b1 - nl, bz0, bx + cw_ + ch + 0.01, b1, bz0 + clong))
    bx0, thick, east = tg.SADDLE6["x"], tg.SADDLE6["thick"], tg.SADDLE6["east"]
    saz0, saz1 = tg.SADDLE6["z"]                                                # no blade (S1-23): all of it behind the boss's rear face
    west = ex + tg.R3_PASS                                                      # 30.95
    saddle = cut(brick(bx0, ry, saz0, east, ry + thick, saz1),
                 op(brick(bx0 - 0.1, ry + nd, saz0 - 0.1, west, ry + thick + 0.1, saz1 + 0.1), INTER, half((bx0, ry + nd, 0), (1, -1, 0))))
    cut(saddle, brick(s0, ry - 0.1, saz0 - 0.1, s0 + sw, ry + nd, saz1 + 0.1), rod((lane_x, ry - 0.1, sz), (lane_x, ry + thick + 0.1, sz), m3))
    sp_i, sp_o = tg.SPACER6
    spacer = ring(sp_i / 2, sp_o / 2, f1, r0)                                    # between the bearings' inner rings: 35.1
    trims = [(f"spacer {L:.1f}", loose(ring(sp_i / 2, sp_o / 2, f1, f1 + L), -45.0 * i)) for i, L in enumerate((34.9, 35.0, 35.2, 35.3))]

    # --- the stop's fillers, the shims, the fit pieces ---
    sf = P["stop_fit"]
    fillers = [("print 8: one for each 15 degrees a stop comes in", loose(sector(90 - 7.3, 90 + 7.3, g0 + sf, g1 - sf, XI + 0.1, XI + gd - sf)))]
    wz, wx = tg.WIRE_CH6                                                        # the shims behind the board are slotted for the wires' soldered joints (S1-35): |z| <= wz, from x = -wx to their east edge
    shim = loose(cut(brick(-11.4, b0 - tg.SHIM, H - 11.4, 11.4, b0, H + 11.4), ax(0, 0, b0 - 1, b0 + 1, 12.0), brick(-wx, b0 - tg.SHIM - 0.1, H - wz, 11.5, b0 + 0.1, H + wz)))
    fit_clamp = loose(cut(brick(-34.0, D1, H - 26.0, 10.0, FL, H + 26.0), *[ax(x, z, D1 - 0.1, FL + 0.1, P["clamp_side_hole_d"]) for x, z in SIDE]))
    fit_bearing = loose(cut(ax(0, 0, f0, f1 + 3.0, 50.0), ax(0, 0, f0 - 0.1, f1, 42.0 + fit), ax(0, 0, f1 - 0.01, f1 + 1.5, 39.0, tg.RIB5_BORE), ax(0, 0, f1 + 1.49, f1 + 3.1, tg.RIB5_BORE)))
    # the sensor bridge's fit coupons (S1-34, POST_STEPS6): collars on a post and the board's slot, at 0.0, 0.05 and 0.10 a side, loose beyond the other fit pieces. Sizes as the bridge's own: the collar Ø11 x 2.5,
    # the slot's lip, depth and open east side; the post is a stub of the arm's
    pd, depth, cx0 = tg.POST5_D, b0 - bd, LOOSE_X + 100.0
    fit_collar = [(f"collar, {st:.2f} a side", cut(ax(cx0 + 14.0 * i, 0, 0, 2.5, 11.0), ax(cx0 + 14.0 * i, 0, -0.1, 2.6, pd + 2 * st))) for i, st in enumerate(tg.POST_STEPS6)]
    fit_post = [("post, a stub of the arm's", join(ax(cx0 - 20.0, 0, 0, 1.5, 14.0), ax(cx0 - 20.0, 0, 1.4, 8.0, pd)))]
    fit_slot = []
    for i, st in enumerate(tg.POST_STEPS6):
        x, w_ = cx0 + 32.0 * i, tg.SENSOR_BOARD[0] / 2 + st
        fit_slot.append((f"slot, {st:.2f} a side", cut(brick(x - 13.7, -LIP, H - 40.0 - 13.7, x + w_, depth + 0.01, H - 40.0 + 13.7), brick(x - w_, 0, H - 40.0 - w_, x + w_ + 0.3, depth + 0.02, H - 40.0 + w_), ax(x, -40.0, -LIP - 0.1, 0.1, 10.4))))
    for name, b in (("print_tilt_sole", sole), ("print_tilt_arm", arm), ("print_tilt_back_lid", lid), ("print_tilt_disc", disc), ("print_tilt_disc_L", disc_l), ("print_tilt_motor_plate", plate),
                    ("print_tilt_sensor_bridge", bridge), ("print_tilt_saddle", saddle), ("print_tilt_spacer", spacer), ("print_tilt_sensor_shim", shim), ("print_tilt_fit_clamp", fit_clamp), ("print_tilt_fit_bearing", fit_bearing)):
        add(name, [(name[len("print_tilt_"):], b)])
    add("print_tilt_spacer_trim", trims)
    add("print_tilt_fit_collar", fit_collar)
    add("print_tilt_fit_post", fit_post)
    add("print_tilt_fit_slot", fit_slot)
    add("print_tilt_stop_filler", fillers)
    for i, pt in enumerate(tg.PINS5):
        add(f"print_tilt_joint_pin_{i + 1}", [("pin", up(*pt, TOP - 4.0, TOP + 4.0, 4.0))])

    # --- bought parts. Screws are drawn 0.4 mm thinner than their holes ---
    def cap_screw(a, way, length, head=3.0, head_d=5.5):
        """A screw from its seat at a along `way` (a unit vector), its head on the other side."""
        tip = [p + w * length for p, w in zip(a, way)]
        top_ = [p - w * head for p, w in zip(a, way)]
        return join(rod(a, tip, 3.0), rod(top_, a, head_d))

    def csk(a, way, length):
        """A countersunk screw, its head's top at a, pointing along `way`."""
        neck = [p + w * 1.25 for p, w in zip(a, way)]
        return join(rod(neck, [p + w * length for p, w in zip(a, way)], 3.0), rod(a, neck, 5.5, 3.0))

    def insert(a, way, long=tg.INSERT_STD6[0], d=ins_d):
        return cut(rod(a, [p + w * long for p, w in zip(a, way)], d - 0.1), rod([p - w for p, w in zip(a, way)], [p + w * (long + 1) for p, w in zip(a, way)], 3.1))

    N, S, U, D = (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)
    add("koop_tilt_6806_2RS", [("bearing 6806 front", ring(15.0, 21.0, f0, f1)), ("bearing 6806 rear", ring(15.0, 21.0, r0, r1))])
    add("koop_tilt_magnet", [("magnet D6 x 2.5, diametric", ax(0, 0, MAGNET - tg.MAGNET_H, MAGNET, tg.MAGNET_D))])
    tf, tw, th, trad = tg.T16
    y16 = pl1 + tg.CLR4
    add("koop_tilt_GT2_16T", [("pulley GT2 16T, flanges of 14 mm, hub to the back (ASSUMED sizes), at 7.5:1",
                               cut(join(ax(0, -C75, y16, y16 + tf, 2 * trad), ax(0, -C75, y16 + tf, y16 + tf + tw, 9.7), ax(0, -C75, y16 + tf + tw, y16 + 2 * tf + tw, 2 * trad), ax(0, -C75, y16 + 2 * tf + tw, y16 + 2 * tf + tw + th, 13.0)),
                                   ax(0, -C75, y16 - 0.5, y16 + 2 * tf + tw + th + 0.5, 5.0)))])
    turning = []
    nut_y = (FL + 1.0, FL + 1.0 + tg.NUT3[2])
    for a in tg.TIES4:
        x, v = polar(tg.TIE_R6, a)
        turning.append((f"tie M3x{tg.TIE6:.0f} DIN 912 at {a}", cap_screw((x, WEB[1], H + v), S, tg.TIE6)))
        turning.append((f"tie nyloc nut M3 at {a}", cut(ax(x, v, *nut_y, 5.5), ax(x, v, nut_y[0] - 0.2, nut_y[1] + 0.2, 3.1))))
    for x, v, under, length in tg.disc_screws6():
        turning.append((f"disc M3x{length:.0f} DIN 7991 at {x:+.0f}, {v:+.0f}", csk((x, D1 + under, H + v), N, length)))
        turning.append((f"insert M3 x {tg.INSERT6[0]:.0f} at {x:+.0f}, {v:+.0f}", cut(ax(x, v, DB - tg.INSERT6[0], DB, tg.INSERT6[1] - 0.1), ax(x, v, DB - tg.INSERT6[0] - 1, DB + 1, 3.1))))
    add("koop_tilt_turning_screws", turning)
    cwx, clz = tg.CLAMP[1] / 2, tg.CLAMP[0] / 2
    far = D1 - tg.CLAMP[2]                                                      # -15.5: the clamp's face towards the camera
    add("koop_tilt_turning_clamp", [("clamp SmallRig 2280, 68 x 50 x 14, jaws upright", brick(-cwx, far, H - clz, cwx, D1, H + clz)),
                                    ("knob (assumed size and side)", rod((cwx, (far + D1) / 2, H), (cwx + tg.CLAMP_KNOB[1], (far + D1) / 2, H), tg.CLAMP_KNOB[0]))])
    add("koop_tilt_turning_clamp_screws", [(f"clamp 1/4-20 x 3/8 button head at {x:+.1f}, {v:+.1f}", join(ax(x, v, FL - 9.5, FL, 6.2), ax(x, v, FL, FL + 3.4, 11.1))) for x, v in SIDE])
    fixed = []
    for a, (x, y) in zip(tg.YOKE_ANGLES, SIX):
        fixed.append((f"foot M3x12 DIN 912 at {a}", cap_screw((x, y, tg.FOOT_HEAD), D, 12.0)))
    for x, y in tg.JOINT5:
        fixed.append((f"joint M3x16 DIN 912 at {x:+.1f}, {y:.1f}", cap_screw((x, y, seat_j), U, tg.JOINT4_SCREW)))
        fixed.append((f"insert joint at {x:+.1f}, {y:.1f}", insert((x, y, TOP + 0.05), U)))
    for s in (1, -1):
        for z in PLATE_Z:
            fixed.append((f"plate M3x10 DIN 912 at {s * tg.PLATE5_SCREW[0]:+.0f}, {z:.1f}", cap_screw((s * tg.PLATE5_SCREW[0], pl1, z), S, 10.0)))
            fixed.append((f"insert plate at {s * tg.PLATE5_SCREW[0]:+.0f}, {z:.1f}", insert((s * tg.PLATE5_SCREW[0], pl0 - 0.05, z), S)))
    for i, (sx, sz_) in enumerate((x, v) for x in (-SCREW_X, SCREW_X) for v in (-SCREW_X, SCREW_X)):
        fixed.append((f"motor M3x8 DIN 7991 {i + 1}", csk((sx, pl1, zm + sz_), S, 8.0)))
    for x, z in FEET:
        fixed.append((f"bridge M3x8 DIN 7991 at {x:+.0f}", csk((x, b1, z), S, 8.0)))
        fixed.append((f"insert bridge at {x:+.0f}", insert((x, b0 - 0.05, z), S)))
    for x, z in lid_screws:
        way = (-x / R, -math.sqrt(R * R - x * x) / R, 0)
        fixed.append((f"lid M3x{tg.LID6['length']:.0f} DIN 7991 at {x:+.0f}", csk(at(x, z, R), way, tg.LID6["length"])))
        fixed.append((f"insert lid at {x:+.0f}", insert(at(x, z, LID_IN - 0.05), way, tg.INSERT6[0], tg.INSERT6[1])))
    fixed.append((f"saddle M3x{tg.SADDLE6['screw']:.0f} DIN 912", cap_screw((lane_x, ry + thick, sz), S, tg.SADDLE6["screw"])))
    fixed.append(("insert saddle", insert((lane_x, ry - 0.05, sz), S)))
    kz = zm + seat                                                              # the jack's head stands on the lug (7.5:1)
    kaf, kh, klen = tg.JACK6
    fixed.append((f"jack M3x{klen:.0f} hex bolt (head ASSUMED)", join(hexz(0, yj, kz, kz + kh, kaf), up(0, yj, kz + kh, kz + kh + klen, 3.0))))
    fixed.append(("jack nyloc nut M3", cut(hexz(0, yj, nut_z, nut_z + tg.NUT3[2], tg.NUT3[0]), up(0, yj, nut_z - 1, nut_z + tg.NUT3[2] + 1, 3.1))))
    add("koop_tilt_fixed", fixed)

    # --- references ---
    motors, a = [], tg.MOTOR_SQ / 2
    for label, c_ in (("7.5:1", C75), ("6.5:1", C65), ("slot upper end", SLOT[0]), ("slot lower end", SLOT[1]), ("slot middle", sum(SLOT) / 2)):
        zc = H - c_
        m = op(brick(-a, m0, zc - a, a, m1, zc + a), INTER, slab((0, (m0 + m1) / 2, zc), (1 / math.sqrt(2), 0, 1 / math.sqrt(2)), (0, 1, 0), (tg.MOTOR_DIAG, m1 - m0, tg.MOTOR_DIAG)))
        cut(m, *[rod((sx, m1 - 4.5, zc + sz_), (sx, m1 + 0.1, zc + sz_), 3.2) for sx in (-SCREW_X, SCREW_X) for sz_ in (-SCREW_X, SCREW_X)])   # its four tapped holes
        bat, bsq, bout = tg.LEADS6                                              # the lead bushing (S1-32, ASSUMED size): in the middle of the east face, bat from the tail's end, bout proud of it
        bush = brick(a - 0.1, m0 + bat - bsq / 2, zc - bsq / 2, a + bout, m0 + bat + bsq / 2, zc + bsq / 2)
        motors.append((f"tilt motor {label}", join(m, bush, rod((0, m1, zc), (0, m1 + 2.0, zc), 22.0), rod((0, m1, zc), (0, m1 + tg.MOTOR_SHAFT, zc), 4.9))))
    add("ref_tilt_motor", motors, hide=(1, 2, 3, 4))
    belts = []
    for name, c_ in (("7.5:1", C75), ("6.5:1", C65)):                         # the belt's back, 1.6 thick, the motor at the end of its tension travel
        teeth, length = SETUPS[name]
        r1_, r2_, d = teeth / math.pi + 0.8, 16 / math.pi + 0.8, c_ + tg.TRAVEL
        sb = (r1_ - r2_) / d
        cb = math.sqrt(1 - sb * sb)
        spans = [slab((s * cb * (r1_ + r2_ - 1.6) / 2, BELT_Y, H - d / 2 - sb * (r1_ + r2_ - 1.6) / 2), (s * sb, 0, cb), (0, 1, 0), (d * cb, 6.0, 1.6)) for s in (1, -1)]
        belts.append((f"belt {name}: {length} mm on the {teeth}T", join(ring(r1_ - 1.6, r1_, BELT_Y - 3.0, BELT_Y + 3.0), ring(r2_ - 1.6, r2_, BELT_Y - 3.0, BELT_Y + 3.0, 0, -d), *spans)))
    add("ref_tilt_belt", belts, hide=(1,))
    add("ref_tilt_sensor_board", [("board 23 x 23, the cable soldered to it (no header, S1-35); the shims behind it", brick(-11.5, bd, H - 11.5, 11.5, bd + 1.6, H + 11.5)), ("chip", brick(-2.5, bd - tg.CHIP_H, H - 2.0, 2.5, bd, H + 2.0))])
    near = XI - tg.STACK5                                                       # -21.5: the camera's near side
    add("ref_tilt_swing", [(f"camera's swing, r {tg.SWING_R:.0f}, from the clamp's face to the far side of a camera {tg.CAMERA_W[1]:.0f} wide (TLT-08)", rod((0, far, H), (0, near - tg.CAMERA_W[1], H), 2 * tg.SWING_R))])
    bw, bt, bu, bl = tg.BRACKET
    cw2, cl2, cb2, ct2 = tg.CAMERA
    byy, low = far + tg.BRACKET_SUNK, H - cb2 - bt
    add("ref_tilt_bracket", [("upright leg 38 x 8 x 100 (ASSUMED size)", brick(-bw / 2, byy - bt, low, bw / 2, byy, low + bu)), ("leg under the camera 38 x 8 x 150 (ASSUMED size)", brick(-bw / 2, byy - bl, low, bw / 2, byy - bt, low + bt))])
    add("ref_tilt_camera", [(f"camera {cw2:.0f} wide, {cl2:.0f} long (ASSUMED size), on the bracket", brick(-cl2 / 2, near - cw2, H - cb2, cl2 / 2, near, H + ct2))])
    ld, l0, l1 = tg.LENS
    add("ref_tilt_lens", [(f"lens of {ld:.0f} mm, its side flush with the camera's near side (TLT-24)", rod((-l0, near - ld / 2, H), (-l1, near - ld / 2, H), ld))])
    add("ref_tilt_hdmi_zone", [("free for a plug beside a camera of 125 mm (TLT-35)", brick(-60.0, near - cw2 - 60.0, H - 60.0, 90.0, near - cw2, H + 30.0))])
    pw, pt_, plen = 12.3, 5.95, 7.5                                              # XHP-4 (JST eXH.pdf p.4)
    mid_y = sum(rise_y) / 2
    add("ref_tilt_plug", [("1 in the pan bore, upright", slab((0, -1.5, -3.0), (1, 0, 0), (0, 0, 1), (pw, plen, pt_))),
                          ("2 flat in the channel, on the flange", slab((c * 16.0, sn * 16.0, tg.CH6_FLOOR + pt_ / 2 + 0.3), (-sn, c, 0), (c, sn, 0), (pw, plen, pt_))),
                          ("3 rising through the sole into the east bay", slab((sum(rise_x) / 2, mid_y, 12.5), (1, 0, 0), (0, 1, 0), (pt_, pw, plen)))])
    # the wires that lie still, from the top of the rise: --cables' points, through the strain relief's slot and the two clips of --details.
    # S1-25: the runs are tilt_geom.wires6's points as they stand (the motor at 7.5:1's running centres): each cable straight up through the slot and over the boss's top; the sensor's goes on through the clips
    ax_c, bx_c = (c0 + ch / 2, ay + 1.7), (bx + cw_ + ch / 2, floor + 1.7)
    w6 = tg.wires6(FM, H - C75)
    run = lambda k: [q for _, q in w6[k][1]]
    mw = run("tilt motor")                                                      # through the window and on to the lead bushing's face (S1-36): its last point, 0.05 off the face
    sw_y = (bd + 1.6 + b0) / 2                                                  # the sensor's cable ends in the shims' slot behind the board, east of the bridge plate (the four wires go on to the pads, S1-35)
    runs = [(3.9, mw[:-1] + [(tg.MOTOR_SQ / 2 + tg.LEADS6[2] + 3.9 / 2 + 0.05, mw[-1][1], mw[-1][2])]), (3.9, run("camera")),                    # through the window; out of the port, at its top
            (3.1, run("tilt sensor") + [(*ax_c, az0), (*ax_c, az1 + 1.7), (*bx_c, bz0 - 2.0), (*bx_c, bz0 + clong + 2.0), (bx_c[0], bx_c[1], H + tg.SENS_EXIT_Z), (bx_c[0], sw_y, H + tg.SENS_EXIT_Z)])]
    wires = [b for dia, pts in runs for b in [tb.createSphere(wp(*p), cm(dia / 2)) for p in pts[1:-1]] + [rod(p, q, dia) for p, q in zip(pts, pts[1:])] + [tb.createSphere(wp(*pts[0]), cm(dia / 2))]]
    add("ref_tilt_wires", [("cables: trunk, motor, camera, sensor", join(*wires))])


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
