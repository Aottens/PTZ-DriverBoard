"""Builds the tilt stage's fifth pass (specs/modules/tilt.md, "Fifth pass": form E, the parts enter from the back) on the pan stage's flange in the active Fusion design.

Run inside Fusion: exec this file with HERE set to its folder, then call build() (base and pan stage first, mechanica/pan/build_pan.py)
or build_tilt() (the tilt stage alone, on a pan stage that is there). The layout's numbers live in tilt_geom.py, blocks "the fifth pass"
and "the fifth pass's details"; what is below hangs on them. Sizes in mm; world x east, y north, z up from the pan flange's face.

The form, unchanged: a sole disc of 165 on the flange and one arm on it, its back the base's cylinder, its head a cylinder about the tilt
axis, one edge break on every outer edge. The arm's back is a lid from the sole's top to the head's crown, hooked under the head and held
by two screws low. Inside, from the arm's face back: both bearings in one block in the head with a rib between them, the motor under the
block with its shaft to the back, on a plate that slides on two rails; behind the block the tilt pulley on the shaft's end, the belt, the
tension cam and the sensor's bridge on two posts. Either side of the motor a bay for the connectors, entered from the back.

How the bodies are made: sole, arm and lid are cut from one solid that Fusion chamfers (so the break is one feature), everything else is
added and cut as temporary solids and lands as base features. Shaft, pulleys and the magnet's plug are the pan stage's own profiles
(build_pan.py), drawn along the tilt axis and moved onto it. Fit sizes are read from the design's user parameters when this runs:
change one, then run `fusion_tilt.py tilt` again (TLT-29: the bodies do not follow a parameter by themselves).

print_tilt_* are printed, koop_tilt_* are bought, ref_tilt_* are references. Loose copies stand at x = LOOSE_X.

How each printed part lies, written before the model was built (TLT-28, TLT-42); check_print.py and tilt-build.md hold the result:
- arm: lying on its face. Every room is a pocket that opens upward, both bearing seats and the rib's bore stand upright, the head's shell
  over the pulley's room is a standing wall. What hangs is cut on 45 degrees: the rails' thick ends, the blocks of the lid's bosses, the
  cone behind the front bearing's shoulder. That shoulder and the hook's lip are ledges of 1.5 mm.
- sole: top face down; the channels are grooves, the skin under them a bridge of 15 mm.
- lid: standing on its lower edge, a shell of 3 mm on an arc; the hook's tongue on a gusset of 45 degrees.
- disc: the camera's face down. Shaft: standing on its flange. Pulleys: rear flange down. Plate: the motor's side down, its lug up.
- everything else flat on its widest face, as BED in check_tilt.py says.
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
    ("tilt_bore_d", tg.BORE_D, "Tilt: the shaft's bore, where the magnet's plug sits in the pulley"),
    ("yoke_spigot_d", 19.8, "Tilt: the sole's spigot in the flange's 20 mm centring recess"),
    ("tilt_flange_d", 72.0, "Tilt: the shaft's flange; the disc's pocket is this + 2 x fit_clr"),
    ("clamp_side_hole_d", 6.6, "Tilt: holes in the disc's floor for the clamp's two 1/4 inch-20 screws"),
    ("magnet_pocket_d", 6.1, "Tilt: pocket in the plug for the 6 mm magnet"),
    ("stop_fit", 0.2, "Tilt: per side round a stop filler in its groove"),
    ("hook_fit", 0.4, "Tilt: between the lid's tongue and the lip under the head (fit test)"),
    ("post_fit", 0.15, "Tilt: per side between the sensor bridge's collars and its two posts: more lets the chip sit off the axis"),
]
F, H, R, XI, HALF = tg.RIM_TO_FLANGE, tg.H, tg.R_BASE, tg.FORM_XI, tg.FORM_HALF
EDGE = 1.5                                       # the one break on every outer edge of sole, arm and disc
LOOSE_X = 200.0
UNDER, TOP = tg.SOLE_UNDER, tg.FOOT_TOP
BOSS_D = 62.8                                    # through the pan cover's hole of 66
SIX = [polar(tg.YOKE_R, a) for a in tg.YOKE_ANGLES]
SCREW_X = tg.MOTOR_SCREW_X
SLOT = tg.SLOT5                                  # the motor's axis below the tilt axis: 81.33 .. 89.43
C75, C625 = tg.centres(*tg.SETUPS["7.5:1"]), tg.centres(*tg.SETUPS["6.25:1"])
D1 = XI - tg.DISC_GAP - tg.DISC_T5               # -1.5: the disc's face towards the camera, where the clamp stands
DB = XI - tg.DISC_GAP                            # 8.0: its back, and the flange's
FL = DB - tg.SHAFT_FLANGE[1]                     # 3.5: the flange's front, the floor's back
SIDE = [(-tg.CLAMP_SIDE[1], tg.CLAMP_SIDE[0]), (-tg.CLAMP_SIDE[1], -tg.CLAMP_SIDE[0])]   # the clamp's two 1/4" holes (x, z from the axis): jaws upright, the pair on the lens side. ASSUMED: shows on the test piece
TURN = 30.0                                      # the pan shaft's pattern of ties and grooves, turned this far about the tilt axis, so the clamp's two screws miss the ties
WEB = (tg.MAGNET5 - 6.0, tg.MAGNET5 - 3.0)       # 60.7 .. 63.7: the pulley's web under the ties' heads
KEY_END = WEB[0] - 0.5                           # the pulley's keyed bore ends here; the shaft 0.5 mm before it, so the ties draw the pulley onto the rear bearing's inner ring
LIP = 0.5                                        # the lip that holds the sensor board in its slot: 1.55 mm behind the ties' heads (TLT-31)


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


GROOVE_R = tg.SHAFT_D / 2 - 2.0                  # 12.95: the grooves' floor, 2 mm deep as the pan shaft's


def keyed_bore(part, z, h):
    """bp.keyed_bore on the tilt shaft's own diameter: a bore that slides on the shaft, with three tabs for its grooves."""
    cyl(part, 0, 0, "tilt_shaft_d + 0.4 mm", z, h, CUT)
    polys(part, [radial(a, GROOVE_R + bp.KEY_FIT, P["tilt_shaft_d"] / 2 + 1.0, bp.L.GROOVE_W - 2 * bp.KEY_FIT, 0, 0) for a in tg.GROOVES], z, h, JOIN)


def build_axis(root):
    """Shaft, the two pulleys and the magnet's plug: the pan stage's kind of journal, grooves and keyed bores (TLT-13, TLT-15), at the tilt shaft's own diameter and bore
    (S1-20: the pan shaft grew to 34.9 for a 6807, the tilt shaft stays 29.9 in its 6806)."""
    fy, ry, (p0, p1) = tg.BEARING5_F, tg.BEARING5_R, tg.PULLEY5
    ties = [polar(tg.TIE_R, a) for a in tg.TIES]                               # at the pan stage's angles; each part is turned afterwards
    s = Part(root, "print_tilt_shaft")                                         # stands on its flange when printed
    j0, sh, fl, face = T(KEY_END - 0.5), T(fy[0]), T(DB), T(FL)
    cyl(s, 0, 0, "tilt_shaft_d", j0, sh - j0, NEW)
    cyl(s, 0, 0, tg.RING_D, sh, fl - sh, JOIN)                                 # a shoulder on the front bearing's inner ring, across the shadow gap
    cyl(s, 0, 0, "tilt_flange_d", fl, face - fl, JOIN)
    polys(s, [radial(a, GROOVE_R, P["tilt_shaft_d"] / 2 + 2.0, bp.L.GROOVE_W, 0, 0) for a in tg.GROOVES], j0, sh - j0, CUT)
    cyl(s, 0, 0, "tilt_bore_d", j0, face - j0, CUT)
    holes(s, ties, "m3_clear_d", j0, face - j0)
    r = (5.5 + 2 * P["fit_clr"]) / math.sqrt(3)                                # nyloc nuts M3, captive between the flange and the disc's floor; a flat towards the bore
    polys(s, [[(x + r * math.cos(math.radians(a + 30 + 60 * k)), y + r * math.sin(math.radians(a + 30 + 60 * k))) for k in range(6)] for a, (x, y) in zip(tg.TIES, ties)], face, -4.2, CUT)
    holes(s, [turned(p) for p in SIDE], 11.8, face, -4.0)                      # room for the heads of the clamp's two screws, which bear on the disc's floor
    disc4 = [turned((x, z)) for x, z, _, _ in tg.disc_screws6()]
    holes(s, disc4, "m3_clear_d", fl, face - fl)                               # the disc's four screws, through the flange
    holes(s, disc4, tg.INSERT6[1], fl, tg.INSERT6[0])                          # short heat-set inserts, set from the flange's back (TLT-48)
    move(s, m_axis(TURN))

    for teeth, dx in ((120, 0.0), (100, LOOSE_X)):
        p = Part(root, f"print_tilt_pulley_{teeth}T")                          # prints with its rear flange down
        cyl(p, 0, 0, 2 * (tg.PULLEY5_R if teeth == 120 else teeth / math.pi + 1.8), T(p1), 1.0, NEW)
        poly(p, bp.gt2(teeth), T(p1 - 1.0), p1 - p0 - 2.0, JOIN)
        cyl(p, 0, 0, 2 * (teeth / math.pi + 0.75), T(p0 + 1.0), 1.0, JOIN)     # the front flange is a lip of 1 mm over the teeth: the 16T's own flanges guide the belt
        cyl(p, 0, 0, tg.RING_D, T(p0), p0 - ry[1], JOIN)                       # a hub on the rear bearing's inner ring
        keyed_bore(p, T(KEY_END), KEY_END - ry[1])
        cyl(p, 0, 0, "tilt_bore_d", T(p1), p1 - KEY_END, CUT)                 # the magnet's plug sits here
        holes(p, ties, "m3_clear_d", T(p1), p1 - ry[1])
        holes(p, ties, 6.0, T(p1), p1 - WEB[1])                                # the ties' heads: 2 mm in the pulley, 1 mm proud, level with the magnet's face
        move(p, m_axis(TURN, dx))

    g = Part(root, "print_tilt_magnet_plug")                                   # pressed in the pulley's hub: the magnet on the axis (TLT-18, TLT-19)
    cyl(g, 0, 0, "tilt_bore_d - 0.2 mm", T(p1), p1 - KEY_END - 0.2, NEW)
    cyl(g, 0, 0, 8.0, T(tg.MAGNET5), tg.MAGNET5 - p1, JOIN)                    # a nose of 8 mm round the magnet, 1 mm proud of the pulley
    cyl(g, 0, 0, 17.5, T(p1 + 0.6), 0.6, JOIN)                                 # a collar on the pulley's rear face, inside the ties' heads: the plug cannot go in deeper
    cyl(g, 0, 0, "magnet_pocket_d", T(tg.MAGNET5), 2.6, CUT)
    move(g, m_axis(0.0))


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

    def hexkey(c, depth, size=4.1):
        """A hex socket along y about the point c, `depth` long."""
        s3 = [slab(c, (math.cos(math.radians(60 * k)), 0, math.sin(math.radians(60 * k))), (0, 1, 0), (size, depth, 12.0)) for k in range(3)]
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

    def loose(b):
        m = adsk.core.Matrix3D.create()
        m.translation = V3.create(cm(LOOSE_X), 0, 0)
        tb.transform(b, m)
        return b

    # --- the outer form: sole and arm as one solid, one chamfer feature on every outer edge; then cut into sole, arm and lid ---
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

    def shell(w, zb):
        """The back's shell, as thick as the lid, inside a tombstone of half width w from zb up (the block model's, build_form_e.py)."""
        tomb = join(brick(-w, 0, zb, w, R + 5, H), rod((0, 0, H), (0, R + 5, H), 2 * w))
        return op(tomb, INTER, cut(up(0, 0, 0, H + HALF + 5, 2 * R + 10), up(0, 0, -1, H + HALF + 6, 2 * (R - tg.LID_T))))

    whole = op(tb.copy(form), INTER, brick(-100, -100, TOP, 100, 100, 200))
    sole = op(form, INTER, brick(-100, -100, -5, 100, 100, TOP))
    lid = op(tb.copy(whole), INTER, shell(tg.LID_W5 - tg.SEAM5, TOP + tg.SEAM5))
    arm = cut(whole, shell(tg.LID_W5, TOP))
    env = tb.copy(arm)                                                          # what is added inside the arm stays inside this
    inside = lambda b: op(op(b, INTER, tb.copy(env)), INTER, up(0, 0, 0, H + 60, 2 * (R - tg.LID_T - 0.3)))   # and 0.3 mm short of the lid

    # --- the arm: its rooms, cut from the back ---
    (f0, f1), (r0, r1) = tg.BEARING5_F, tg.BEARING5_R
    roof, inner, wall = tg.ROOF5, tg.INNER5, XI + tg.FORM_T
    ra, rb = tg.RAIL5
    (bx0, bx1), (by0, by1), _ = tg.BAY5
    (m0, m1), (pl0, pl1), ph = tg.MOTOR5_Y, tg.PLATE5, tg.PLATE5_HALF
    px, pz, pd = tg.PORT5
    (g0, g1), gd, fa, ga = tg.STOP4
    b0, b1 = tg.BRIDGE5
    camz, camr, pin_d, pin_l = tg.CAM5
    plate_z = [tg.MOTOR_MID5 + s * tg.PLATE5_SCREW[1] for s in (1, -1)]
    at = lambda x, z, r: (x / R * r, math.sqrt(R * R - x * x) / R * r, z)      # on the lid's screw at (x, z), r from the pan axis
    cut(arm,
        ax(0, 0, XI - 0.1, f1, 42.0 + fit),                                     # the front bearing, in from the camera's face against the rib
        ax(0, 0, f1 - 0.01, f1 + 1.5, 39.0, tg.RIB5_BORE), ax(0, 0, f1 + 1.49, r0 + 0.01, tg.RIB5_BORE),   # the rib's bore: a shoulder of 1.5 mm on a cone, so it prints lying
        ax(0, 0, r0, r1 + 0.1, 42.0 + fit),                                     # the rear bearing, in from the back
        *[ax(20.2 * math.cos(math.radians(a)), 20.2 * math.sin(math.radians(a)), f1 - 0.01, r0 + 0.01, 3.2) for a in (90, 210, 330)],   # a 3 mm pin through each drives the second bearing out by its outer ring
        cut(ring(g0, g1, XI - 0.1, XI + gd), sector(270 - (180 - ga), 270 + (180 - ga), 30.0, 50.0, XI - 0.2, XI + 10)),   # the stop's groove, behind the disc
        brick(-ra, wall, TOP, ra, m1 + 0.01, roof),                             # the motor's room
        op(brick(-ra, wall, roof - 0.01, ra, tg.KEY_RELIEF5[1], tg.KEY_RELIEF5[0]), INTER, half((0, tg.KEY_RELIEF5[1], roof), (0, 1, 1))),   # its roof lifted where an L-key turns over the north foot screws (TLT-02)
        *both(lambda s: brick(s * bx0, by0, TOP, s * bx1, by1 + 0.01, roof)),   # a bay either side
        brick(-inner, m1, TOP, inner, R + 5, roof),                             # behind the rails: the plate's way in, the lanes into the bays
        brick(-inner, r1, roof - 0.01, inner, R + 5, H), ax(0, 0, r1, R + 5, 2 * inner),   # the pulley's room, behind the bearings' block
        brick(ra - 0.01, wall + 1.0, roof - 6.0, rb + 0.01, m1 + 0.01, roof),   # the motor's leads: a slot over the east rail, open to the back, so nothing is threaded
        rod((px, XI - 1, pz), (px, wall + 0.1, pz), pd),                        # the wire port in the face (TLT-43 d)
        ax(0, camz - H, r1 - pin_l - 0.2, r1 + 0.1, pin_d + 0.3),               # the cam's pin
        brick(-6.5, pl0, roof - 0.01, 6.5, r1 + 0.1, roof + 1.0))               # the plate's lug at the slot's top
    ex, ey = tg.RAIL5_END
    fx, ft = tg.FIN5
    lx, lz, ly = tg.LID_BLOCK5
    flx, flz = tg.FLANGE5
    ha, bead_r, lip_r, tongue_r = tg.HOOK5[:4]
    tx, tz, tl = tg.TIE_POST5
    adds = [ax(x, z - H, r1 - 0.1, b0, tg.POST5_D) for x, z in tg.BRIDGE5_FEET]   # the sensor bridge's two posts
    adds += [rod((tx, wall - 0.1, tz), (tx, wall + tl - 2.0, tz), 5.0), rod((tx, wall + tl - 2.01, tz), (tx, wall + tl, tz), 5.0, 8.0)]   # a post with a head for the camera's cable (TLT-36)
    adds += [between(90 - ha - 2, 90 + ha + 2, ring(lip_r, inner + 0.05, 77.0, R + 5))]   # the hook's lip: square, so the bead cannot ride up it; a ledge of 1.5 mm when the arm prints
    for s in (1, -1):
        adds += [op(brick(s * rb, ey - (ex - rb), TOP, s * ex, m1, roof), INTER, half((s * rb, ey - (ex - rb), 0), (s, -1, 0))),   # the rail's thick end
                 brick(s * fx, m1 - 0.01, TOP, s * (fx + ft), R + 5, 88.0),     # the fin: wires outside, belt inside (B6)
                 brick(s * flx, wall - 0.01, TOP, s * inner, R + 5, flz),       # the joint's flange
                 op(brick(s * flx, ly - (lz - flz), flz - 0.01, s * inner, R + 5, lz), INTER, half((0, ly - (lz - flz), flz), (0, -1, 1))),   # the block of the lid's boss, over the flange
                 op(brick(s * lx, wall, TOP, s * flx, R + 5, lz), INTER, half((s * flx, ly - (lz - flz), flz), (-s, -1, 1)))]   # and beside it
    join(arm, *[inside(b) for b in adds])
    cut(arm,
        *[up(x, y, TOP - 0.01, TOP + tg.JOINT4_HOLE, ins_d) for x, y in tg.JOINT5],   # the joint's inserts, pressed in from below
        *[up(x, y, TOP - 0.01, TOP + 4.3, 4.2) for x, y in tg.PINS5],
        *[rod((s * tg.PLATE5_SCREW[0], m1 + 0.01, z), (s * tg.PLATE5_SCREW[0], m1 - 8.0, z), ins_d) for s in (1, -1) for z in plate_z],   # the plate's inserts in the rails' ends
        *[ax(x, z - H, b0 - ins_l, b0 + 0.01, ins_d) for x, z in tg.BRIDGE5_FEET],
        *[rod(at(x, z, R - tg.LID_T + 0.01), at(x, z, R - tg.LID_T - tg.LID_INSERT5), ins_d) for x, z in tg.LID_BOSS["B"]],
        brick(fx - 0.1, 64.5, 75.0, fx + ft + 0.1, R, 81.0))                    # the sensor's wire crosses the east fin here, laid in from the back

    # --- the lid: the back's shell, a tongue with a bead under the head, two countersunk screws low ---
    hook = join(sector(90 - ha, 90 + ha, tongue_r, lip_r - P["hook_fit"], 74.0, R), sector(90 - ha, 90 + ha, lip_r - P["hook_fit"] - 0.05, bead_r, 74.0, 76.7 - tg.HOOK5_BREAK),
                between(90 - ha, 90 + ha, cut(ax(0, 0, 76.69 - tg.HOOK5_BREAK, 76.7, 2 * bead_r, 2 * (bead_r - tg.HOOK5_BREAK)), ax(0, 0, 76.0, 76.8, 2 * (lip_r - P["hook_fit"] - 0.05)))),   # the bead's rear corner, broken
                op(brick(-9.0, 74.0, 150.0, 9.0, R, H + tongue_r + 0.05), INTER, half((0, R - tg.LID_T, 157.0), (0, -1, -1)), ax(0, 0, 70.0, R, 2 * tongue_r + 0.1)))   # and a gusset under it: the lid prints standing
    join(lid, op(hook, INTER, up(0, 0, 0, H + 60, 2 * (R - 1.0))))
    cut(lid, *[rod(at(x, z, R - tg.LID_T - 0.1), at(x, z, R + 0.1), m3) for x, z in tg.LID_BOSS["B"]], *[rod(at(x, z, R - 1.45), at(x, z, R + 0.05), m3, 6.4) for x, z in tg.LID_BOSS["B"]])

    # --- the sole ---
    cw, ca, cl = tg.CHANNEL5
    (t0, t1), (lo, hi) = tg.CHANNEL5_RAMP, tg.CHANNEL5_TOP
    (qx0, qx1), (qy0, qy1) = tg.RISE5
    flat = tg.POCKET5[0]
    skin = cut(up(0, 0, -3.0, UNDER + tg.SKIN5, 2 * R + 10), up(0, 0, -4.0, UNDER + tg.SKIN5 + 1, BOSS_D))   # what stays under channel and hole outside the boss (B7)
    cut(sole,
        op(brick(-flat - 3.2, wall, tg.SOLE_BOX_TOP, flat + 3.2, tg.POCKET5[1], TOP + 1), INTER, half((flat, 0, tg.SOLE_BOX_TOP), (1, 0, -1)), half((-flat, 0, tg.SOLE_BOX_TOP), (-1, 0, -1))),   # the pocket under the motor
        up(0, 0, -2.0, lo, P["cable_bore_d"]), up(0, 0, -1.01, -0.4, P["cable_bore_d"] + 1.2, P["cable_bore_d"]),   # the bore, its mouth broken (TLT-04)
        *[up(x, y, -2.0, tg.FOOT_HEAD + 0.01, m3) for x, y in SIX], *[up(x, y, tg.FOOT_HEAD, TOP + 1, 6.5) for x, y in SIX],   # six M3 x 12 DIN 912, heads sunk from the top (TLT-02)
        *[up(x, y, UNDER - 1, TOP + 1, m3) for x, y in tg.JOINT5], *[up(x, y, UNDER - 1, UNDER + tg.JOINT4_HEAD, 6.0) for x, y in tg.JOINT5],   # the joint: M3 x 16 DIN 912 from below
        *[up(x, y, TOP - 4.3, TOP + 1, 4.2) for x, y in tg.PINS5])
    for s in (1, -1):                                                           # the cables: a channel from the bore between two flange screws, climbing onto the skin, and up into the bay (TLT-39)
        c, sn = s * math.cos(math.radians(ca)), math.sin(math.radians(ca))
        along, across = (c, sn, 0), (-sn, c, 0)
        k = (hi - lo) / (t1 - t0)
        high = op(slab((c * (t0 + cl) / 2, sn * (t0 + cl) / 2, (hi - 1.0) / 2), along, across, (cl - t0, cw, hi + 1.0)), INTER, half((c * t0, sn * t0, lo), (-k * c, -k * sn, 1)))
        cut(sole, cut(join(slab((c * t0 / 2, sn * t0 / 2, (lo - 1.0) / 2), along, across, (t0 + 0.02, cw, lo + 1.0)), high, brick(s * qx0, qy0, UNDER, s * qx1, qy1, TOP + 1)), tb.copy(skin)))

    # --- the disc: as wide as the head, the clamp on its face, the shaft's flange in its back, the stop's finger on its back ---
    tr, (ta0, ta1), tie_d = tg.DISC_TIE6
    u0, wide, deep = tg.RECESS6                       # the fingers' recess in the face, from the clamp's side out through the rim (TLT-23, TLT-48)
    ties_ = [(tr * math.cos(math.radians(a)), tr * math.sin(math.radians(a))) for a in (ta0, ta1)]
    mid, chord = [(u + v) / 2 for u, v in zip(*ties_)], math.dist(*ties_)
    disc = join(ax(0, 0, D1, D1 + EDGE, 2 * HALF - 2 * EDGE, 2 * HALF), ax(0, 0, D1 + EDGE, DB - EDGE, 2 * HALF), ax(0, 0, DB - EDGE, DB, 2 * HALF, 2 * HALF - 2 * EDGE),
                sector(90 - fa, 90 + fa, g0 + 0.5, g1 - 0.5, DB - 0.01, XI + gd - 0.5))
    cut(disc, ax(0, 0, FL, DB + 0.1, P["tilt_flange_d"] + 2 * clr),
        *[ax(x, z, D1 - 0.1, FL + 0.1, P["clamp_side_hole_d"]) for x, z in SIDE],
        *[b for x, z, u, _ in tg.disc_screws6() for b in (ax(x, z, D1 - 0.1, FL + 0.1, m3), ax(x, z, D1 - 0.1, D1 + u + 0.01, 6.3), ax(x, z, D1 + u, D1 + u + 1.45, 6.3, m3))],   # countersunk, each head sunk to its depth (tg.disc_screws6)
        brick(u0, D1 - 0.1, H - wide / 2, HALF + 1.0, D1 + deep, H + wide / 2),
        *[ax(x, z, D1 - 0.1, DB + 0.1, tie_d) for x, z in ties_],               # a tie-wrap through the rim holds the camera's cable on what tilts (TLT-25, TLT-36)
        slab((mid[0], DB, H + mid[1]), ((ties_[1][0] - ties_[0][0]) / chord, 0, (ties_[1][1] - ties_[0][1]) / chord), (0, 1, 0), (chord, 3.0, 3.5)))

    # --- the motor's plate, drawn at 7.5:1; the cam on its lug; the sensor's bridge ---
    zm = H - C75
    zl, zu, zt = tg.PLATE5_Z
    plate = join(brick(-ph, pl0, zm + zl, ph, pl1, zm + zu), brick(-19.5, pl0, zm + zl - tg.PLATE5_DIP, 19.5, pl1, zm + zl + 0.01), brick(-6.0, pl0, zm + zu - 0.01, 6.0, pl1, zm + zt),
                 brick(-6.0, pl1 - 0.01, zm + 12.0, 6.0, pl1 + 6.0, zm + zt))   # the lug the cam bears on, behind the bearings' block
    cut(plate, rod((0, pl0 - 0.1, zm), (0, pl1 + 0.1, zm), 22.4),               # the motor's boss
        *[rod((sx, pl0 - 0.1, zm + sz), (sx, pl1 + 0.1, zm + sz), m3) for sx in (-SCREW_X, SCREW_X) for sz in (-SCREW_X, SCREW_X)],
        *[rod((sx, pl1 - 1.45, zm + sz), (sx, pl1 + 0.01, zm + sz), m3, 6.3) for sx in (-SCREW_X, SCREW_X) for sz in (-SCREW_X, SCREW_X)],   # countersunk in its back: nothing stands under the belt
        *[slot_z(s * tg.PLATE5_SCREW[0], pl0 - 0.1, pl1 + 0.1, zm + z - (H - SLOT[0]), zm + z - (H - SLOT[1]), m3) for s in (1, -1) for z in plate_z])
    ez = zm + zt + camr - camz                                                  # the cam where it bears on the lug at 7.5:1
    ex_ = math.sqrt(max(0.0, tg.CAM5_E ** 2 - ez ** 2))
    cam = cut(join(ax(ex_, camz + ez - H, r1 + 0.2, r1 + 6.2, 2 * camr), ax(0, camz - H, r1 + 0.2 - pin_l, r1 + 0.21, pin_d)), hexkey((ex_, r1 + 6.2, camz + ez), 10.0))   # a 4 mm key, 5 mm deep, from the back
    bd = tg.BOARD5
    bridge = join(brick(-15.5, b0, 76.0, 15.5, b1, 110.0), brick(-13.7, b0, 109.9, 13.7, b1, H + 13.7), brick(-5.0, b0, 64.0, 5.0, b1, 76.1),   # its lower end keeps the cam's pin in its hole
                  cut(brick(-13.7, bd - LIP, H - 13.7, 11.7, b0 + 0.01, H + 13.7), brick(-11.7, bd, H - 11.7, 12.0, b0 + 0.02, H + 11.7)),   # the board's slot: board and shims slide in from the east
                  *[ring(tg.POST5_D / 2 + P["post_fit"], 5.5, b0 - 2.5, b0 + 0.01, x, z - H) for x, z in tg.BRIDGE5_FEET])   # a collar round each post locates it (TLT-19)
    cut(bridge, ax(0, 0, bd - LIP - 0.1, bd + 0.1, 10.4),                       # the chip looks through here
        *[ax(x, z - H, b0 - 0.1, b1 + 0.1, m3) for x, z in tg.BRIDGE5_FEET], *[ax(x, z - H, b1 - 1.45, b1 + 0.01, m3, 6.3) for x, z in tg.BRIDGE5_FEET])

    # --- the stop's fillers, the shims, the fit pieces ---
    sf = P["stop_fit"]
    fillers = [("print 8: one for each 15 degrees a stop comes in", loose(sector(90 - 7.3, 90 + 7.3, g0 + sf, g1 - sf, XI + 0.1, XI + gd - sf)))]
    shim = loose(cut(brick(-11.4, b0 - tg.SHIM, H - 11.4, 11.4, b0, H + 11.4), ax(0, 0, b0 - 1, b0 + 1, 12.0)))
    fit_clamp = loose(cut(brick(-34.0, D1, H - 26.0, 10.0, FL, H + 26.0), *[ax(x, z, D1 - 0.1, FL + 0.1, P["clamp_side_hole_d"]) for x, z in SIDE]))   # the disc's floor under the clamp: thread depth, hole pattern, jaw travel
    fit_bearing = loose(cut(ax(0, 0, f0, f1 + 3.0, 50.0), ax(0, 0, f0 - 0.1, f1, 42.0 + fit), ax(0, 0, f1 - 0.01, f1 + 1.5, 39.0, tg.RIB5_BORE), ax(0, 0, f1 + 1.49, f1 + 3.1, tg.RIB5_BORE)))   # one bearing seat with its shoulder
    for name, b in (("print_tilt_sole", sole), ("print_tilt_arm", arm), ("print_tilt_back_lid", lid), ("print_tilt_disc", disc), ("print_tilt_motor_plate", plate), ("print_tilt_cam", cam),
                    ("print_tilt_sensor_bridge", bridge), ("print_tilt_sensor_shim", shim), ("print_tilt_fit_clamp", fit_clamp), ("print_tilt_fit_bearing", fit_bearing)):
        add(name, [(name[len("print_tilt_"):], b)])
    add("print_tilt_stop_filler", fillers)
    for i, pt in enumerate(tg.PINS5):
        add(f"print_tilt_joint_pin_{i + 1}", [("pin", up(*pt, TOP - 4.0, TOP + 4.0, 4.0))])

    # --- bought parts. Screws are drawn 0.4 mm thinner than their holes ---
    def cap_screw(a, way, length, head=3.0, head_d=5.5):
        """A screw from its seat at a along `way` (a unit vector), its head on the other side."""
        tip = [p + w * length for p, w in zip(a, way)]
        top = [p - w * head for p, w in zip(a, way)]
        return join(rod(a, tip, 3.0), rod(top, a, head_d))

    def csk(a, way, length):
        """A countersunk screw, its head's top at a, pointing along `way`."""
        neck = [p + w * 1.25 for p, w in zip(a, way)]
        return join(rod(neck, [p + w * length for p, w in zip(a, way)], 3.0), rod(a, neck, 5.5, 3.0))

    def insert(a, way):
        return cut(rod(a, [p + w * 5.7 for p, w in zip(a, way)], ins_d - 0.1), rod([p - w for p, w in zip(a, way)], [p + w * 6 for p, w in zip(a, way)], 3.1))

    N, S, U, D = (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)
    add("koop_tilt_6806_2RS", [("bearing 6806 front", ring(15.0, 21.0, f0, f1)), ("bearing 6806 rear", ring(15.0, 21.0, r0, r1))])
    add("koop_tilt_magnet", [("magnet D6 x 2.5, diametric", ax(0, 0, tg.MAGNET5 - 2.5, tg.MAGNET5, 6.0))])
    tf, tw, th, trad = tg.T16
    ty, y16 = tg.BELT5_Y, pl1 + tg.CLR4
    add("koop_tilt_GT2_16T", [("pulley GT2 16T, flanges of 14 mm, hub to the back (ASSUMED sizes), at 7.5:1",
                               cut(join(ax(0, -C75, y16, y16 + tf, 2 * trad), ax(0, -C75, y16 + tf, y16 + tf + tw, 9.7), ax(0, -C75, y16 + tf + tw, y16 + 2 * tf + tw, 2 * trad), ax(0, -C75, y16 + 2 * tf + tw, y16 + 2 * tf + tw + th, 13.0)),
                                   ax(0, -C75, y16 - 0.5, y16 + 2 * tf + tw + th + 0.5, 5.0)))])
    turning = []
    for a in tg.TIES4:
        x, v = polar(tg.TIE_R, a)
        turning.append((f"tie M3x{tg.TIE5:.0f} DIN 912 at {a}", cap_screw((x, WEB[1], H + v), S, tg.TIE5)))
        turning.append((f"tie nyloc nut M3 at {a}", cut(ax(x, v, FL + 0.2, FL + 4.2, 5.5), ax(x, v, FL, FL + 4.4, 3.1))))
    for x, v, under, length in tg.disc_screws6():
        turning.append((f"disc M3x{length:.0f} DIN 7991 at {x:+.0f}, {v:+.0f}", csk((x, D1 + under, H + v), N, length)))
        turning.append((f"insert M3 x {tg.INSERT6[0]:.0f} at {x:+.0f}, {v:+.0f}", cut(ax(x, v, DB - tg.INSERT6[0], DB, tg.INSERT6[1] - 0.1), ax(x, v, DB - tg.INSERT6[0] - 1, DB + 1, 3.1))))
    add("koop_tilt_turning_screws", turning)
    cw_, cl_ = tg.CLAMP[1] / 2, tg.CLAMP[0] / 2
    far = D1 - tg.CLAMP[2]                                                      # -15.5: the clamp's face towards the camera
    add("koop_tilt_turning_clamp", [("clamp SmallRig 2280, 68 x 50 x 14, jaws upright", brick(-cw_, far, H - cl_, cw_, D1, H + cl_)),
                                    ("knob (assumed size and side)", rod((cw_, (far + D1) / 2, H), (cw_ + tg.CLAMP_KNOB[1], (far + D1) / 2, H), tg.CLAMP_KNOB[0]))])
    add("koop_tilt_turning_clamp_screws", [(f"clamp 1/4-20 x 3/8 button head at {x:+.1f}, {v:+.1f}", join(ax(x, v, FL - 9.5, FL, 6.2), ax(x, v, FL, FL + 3.4, 11.1))) for x, v in SIDE])
    fixed = []
    for a, (x, y) in zip(tg.YOKE_ANGLES, SIX):
        fixed.append((f"foot M3x12 DIN 912 at {a}", cap_screw((x, y, tg.FOOT_HEAD), D, 12.0)))
    for x, y in tg.JOINT5:
        fixed.append((f"joint M3x16 DIN 912 at {x:+.1f}, {y:.1f}", cap_screw((x, y, UNDER + tg.JOINT4_HEAD), U, tg.JOINT4_SCREW)))
        fixed.append((f"insert joint at {x:+.1f}, {y:.1f}", insert((x, y, TOP + 0.05), U)))
    for s in (1, -1):
        for z in plate_z:
            fixed.append((f"plate M3x10 DIN 912 at {s * tg.PLATE5_SCREW[0]:+.0f}, {z:.1f}", cap_screw((s * tg.PLATE5_SCREW[0], pl1, z), S, 10.0)))
            fixed.append((f"insert plate at {s * tg.PLATE5_SCREW[0]:+.0f}, {z:.1f}", insert((s * tg.PLATE5_SCREW[0], m1 - 0.05, z), S)))
    for i, (sx, sz) in enumerate((x, v) for x in (-SCREW_X, SCREW_X) for v in (-SCREW_X, SCREW_X)):
        fixed.append((f"motor M3x8 DIN 7991 {i + 1}", csk((sx, pl1, zm + sz), S, 8.0)))
    for x, z in tg.BRIDGE5_FEET:
        fixed.append((f"bridge M3x8 DIN 7991 at {x:+.0f}", csk((x, b1, z), S, 8.0)))
        fixed.append((f"insert bridge at {x:+.0f}", insert((x, b0 - 0.05, z), S)))
    for x, z in tg.LID_BOSS["B"]:
        way = (-x / R, -math.sqrt(R * R - x * x) / R, 0)
        fixed.append((f"lid M3x8 DIN 7991 at {x:+.0f}", csk(at(x, z, R), way, 8.0)))
        fixed.append((f"insert lid at {x:+.0f}", insert(at(x, z, R - tg.LID_T - 0.05), way)))
    add("koop_tilt_fixed", fixed)

    # --- references ---
    motors, a = [], tg.MOTOR_SQ / 2
    for label, c in (("7.5:1", C75), ("6.25:1", C625), ("slot upper end", SLOT[0]), ("slot lower end", SLOT[1])):
        zc = H - c
        m = op(brick(-a, m0, zc - a, a, m1, zc + a), INTER, slab((0, (m0 + m1) / 2, zc), (1 / math.sqrt(2), 0, 1 / math.sqrt(2)), (0, 1, 0), (tg.MOTOR_DIAG, tg.MOTOR_LEN, tg.MOTOR_DIAG)))
        cut(m, *[rod((sx, m1 - 4.5, zc + sz), (sx, m1 + 0.1, zc + sz), 3.2) for sx in (-SCREW_X, SCREW_X) for sz in (-SCREW_X, SCREW_X)])   # its four tapped holes
        motors.append((f"tilt motor {label}", join(m, rod((0, m1, zc), (0, m1 + 2.0, zc), 22.0), rod((0, m1, zc), (0, m1 + tg.MOTOR_SHAFT, zc), 4.9))))
    add("ref_tilt_motor", motors, hide=(1, 2, 3))
    belts = []
    for name, c in (("7.5:1", C75), ("6.25:1", C625)):                         # the belt's back, 1.6 thick, round both pulleys, the motor at the end of its tension travel: the widest path
        teeth, length = tg.SETUPS[name]
        r1_, r2_, d = teeth / math.pi + 0.8, 16 / math.pi + 0.8, c + tg.TRAVEL
        sb = (r1_ - r2_) / d
        cb = math.sqrt(1 - sb * sb)
        spans = [slab((s * cb * (r1_ + r2_ - 1.6) / 2, ty, H - d / 2 - sb * (r1_ + r2_ - 1.6) / 2), (s * sb, 0, cb), (0, 1, 0), (d * cb, 6.0, 1.6)) for s in (1, -1)]
        belts.append((f"belt {name}: {length} mm on the {teeth}T", join(ring(r1_ - 1.6, r1_, ty - 3.0, ty + 3.0), ring(r2_ - 1.6, r2_, ty - 3.0, ty + 3.0, 0, -d), *spans)))
    add("ref_tilt_belt", belts, hide=(1,))
    add("ref_tilt_sensor_board", [("board 23 x 23, gap 0.5 mm: all five shims behind it", brick(-11.5, bd, H - 11.5, 11.5, bd + 1.6, H + 11.5)), ("chip", brick(-2.5, bd - tg.CHIP_H, H - 2.0, 2.5, bd, H + 2.0))])
    near = XI - tg.STACK5                                                       # -21.5: the camera's near side
    add("ref_tilt_swing", [(f"camera's swing, r {tg.SWING_R:.0f}, from the clamp's face to the far side of a camera {tg.CAMERA_W[1]:.0f} wide (TLT-08)", rod((0, far, H), (0, near - tg.CAMERA_W[1], H), 2 * tg.SWING_R))])
    bw, bt, bu, bl = tg.BRACKET
    cw2, cl2, cb2, ct2 = tg.CAMERA
    by, low = far + tg.BRACKET_SUNK, H - cb2 - bt
    add("ref_tilt_bracket", [("upright leg 38 x 8 x 100 (ASSUMED size)", brick(-bw / 2, by - bt, low, bw / 2, by, low + bu)), ("leg under the camera 38 x 8 x 150 (ASSUMED size)", brick(-bw / 2, by - bl, low, bw / 2, by - bt, low + bt))])
    add("ref_tilt_camera", [(f"camera {cw2:.0f} wide, {cl2:.0f} long (ASSUMED size), on the bracket", brick(-cl2 / 2, near - cw2, H - cb2, cl2 / 2, near, H + ct2))])
    ld, l0, l1 = tg.LENS
    add("ref_tilt_lens", [(f"lens of {ld:.0f} mm, its side flush with the camera's near side (TLT-24)", rod((-l0, near - ld / 2, H), (-l1, near - ld / 2, H), ld))])
    add("ref_tilt_hdmi_zone", [("free for a plug beside a camera of 125 mm (TLT-35)", brick(-60.0, near - cw2 - 60.0, H - 60.0, 90.0, near - cw2, H + 30.0))])
    pw, pt_, plen = tg.PLUG
    c, sn = math.cos(math.radians(ca)), math.sin(math.radians(ca))
    th_ = math.radians(tg.PLUG_POSE5[0])                                        # the plug with its tail on the flange, leaning over the skin's edge, as tilt_geom reckons it
    tc, zc_ = tg.PLUG_POSE5[1] + plen / 2 * math.cos(th_) - pt_ / 2 * math.sin(th_), plen / 2 * math.sin(th_) + pt_ / 2 * math.cos(th_)
    stations = [("1 in the pan bore, upright", slab((0, -1.5, -3.0), (1, 0, 0), (0, 0, 1), (pw, plen, pt_))),
                ("2 flat in the east channel, on the flange", slab((c * 16.0, sn * 16.0, pt_ / 2 + 0.3), (-sn, c, 0), (c, sn, 0), (pw, plen, pt_))),
                ("3 climbing over the skin's edge", slab((c * tc, sn * tc, zc_), (c * math.cos(th_), sn * math.cos(th_), math.sin(th_)), (-sn, c, 0), (plen, pw, pt_))),
                ("4 rising through the sole into the east bay", slab(((qx0 + qx1) / 2, (qy0 + qy1) / 2, 12.5), (1, 0, 0), (0, 1, 0), (pt_, pw, plen)))]
    add("ref_tilt_plug", stations)
    px_, py_, pz_ = tg.PAIR
    add("ref_tilt_pairs", [(f"pair {i + 1} of 6, {px_:.0f} x {py_:.0f} x {pz_:.0f} on edge (ASSUMED size)", brick(x - pz_ / 2, y - px_ / 2, z - py_ / 2, x + pz_ / 2, y + px_ / 2, z + py_ / 2)) for i, (x, y, z) in enumerate(tg.PAIRS5)])
    add("ref_tilt_wires", [(f"{name}: {dia:.1f} mm", join(*[tb.createSphere(wp(*p), cm(dia / 2)) for p in pts], *[rod(p, q, dia) for p, q in zip(pts, pts[1:])])) for name, dia, pts in tg.WIRE_RUNS5])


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
