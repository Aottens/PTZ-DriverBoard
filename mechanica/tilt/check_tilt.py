"""Checks the tilt stage's fifth pass (form E, the parts enter from the back) on the pan stage and base in the active Fusion design (specs/modules/tilt.md, TLT-33, TLT-43).
Run inside Fusion: exec this file with HERE set to its folder, then call check(). Prints one line per finding: `ok` or `FAIL` with the criterion's id, `note` for what a
model cannot test; changes nothing. The pan stage's own check is check_pan.py.

What it expects of the model (build_tilt.py):
- printed parts print_tilt_*, bought parts koop_tilt_*, references ref_tilt_*; loose copies beyond x = 140 mm;
- print_tilt_sole, print_tilt_arm and print_tilt_back_lid stand still, and so do the motor's plate, the cam and the sensor's bridge inside; everything whose name starts with
  one of TURNING turns with the camera, drawn at tilt 0;
- koop_tilt_turning_clamp: the owner's clamp and its knob (body `knob ...`); ref_tilt_swing: the cylinder of TLT-08 from the clamp's face; ref_tilt_bracket,
  ref_tilt_camera, ref_tilt_lens: of assumed size; ref_tilt_hdmi_zone: the free space of TLT-35;
- ref_tilt_belt: bodies `belt 7.5:1` and `belt 6.5:1`, each the widest path of its set-up; ref_tilt_motor: bodies `tilt motor 7.5:1`, `tilt motor 6.5:1`,
  `tilt motor slot upper end`, `tilt motor slot lower end`. Only the 7.5:1 ones are switched on, and plate, cam and 16T are drawn there; print_tilt_pulley_104T stands loose at x = +LOOSE_X;
- ref_tilt_plug: a plug at each station from the pan bore to the bay (TLT-39); ref_tilt_pairs: six mated pairs (TLT-04); ref_tilt_wires: the wires that lie still;
- in koop_tilt_fixed the screws are bodies named `foot M3...`, `joint M3...`, `plate M3...`, `motor M3...`, `bridge M3...`, `lid M3...`; in koop_tilt_turning_screws `disc M3...` and `tie M3...`.

Tools are swept: a key is tested along the way it goes in and over the turn it needs, a part along the way it comes out. What no swept body can show prints as `note`.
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
# form F174S (S1-21): the names below that are the fifth pass's take this form's values, here and nowhere else
_F = tg.FORMS6["F174S"]
_dy = tg.rear6(_F) - tg.PULLEY5[1]
_belts, tg.SLOT5 = tg.belts6(_F)
tg.SETUPS = {n: (t, _belts[n]) for n, (t, _) in tg.SETUPS.items()}
tg.H, tg.FOOT_TOP, tg.R_BASE, tg.FORM_HALF, tg.LID_W5 = _F["h"], _F["top"], _F["back"], _F["half"], tg.LID6["open"]
tg.BEARING5_R = tuple(v + _dy for v in tg.BEARING5_R)
tg.LID_BOSS = dict(tg.LID_BOSS, B=[(s * tg.LID6["screw"][0], _F["top"] + tg.LID6["screw"][1]) for s in (1, -1)])

LOOSE_FROM_X, LOOSE_X = 140.0, 200.0
AXIS_MAX = 140.0                                  # TLT-06's limit as the sixth pass's R6 sets it (specs/modules/tilt.md:541)
TURNING = ("print_tilt_disc", "print_tilt_shaft", "print_tilt_pulley", "print_tilt_magnet_plug", "koop_tilt_turning", "koop_tilt_magnet", "print_tilt_spacer", "ref_tilt_swing",
           "ref_tilt_hdmi_zone", "ref_tilt_bracket", "ref_tilt_camera", "ref_tilt_lens")
PAN_TURNING = ("print_pan_shaft", "print_pan_cap", "print_pan_spacer", "print_pan_stop_disc", "print_pan_pulley", "ref_pan_stop_at_limits")   # turn with the flange; so do bodies named `tie ...`
TILTS = (-90, -45, 45, 90)
WIRE_TOUCH = 0.5                                  # mm3 (a knob, S1-29): a cable drawn at margin 0.00 against the wall it lies on (--cables: the slot, the saddle's notch) is contact, not a clash; a cable is soft and its size ASSUMED
# pairs that are meant to touch or overlap, each named with its reason. A name ending in $ is that component alone, any other a prefix
EXPECTED = [("ref_tilt_belt", "print_tilt_pulley", "the belt lies on its pulley"), ("ref_tilt_belt", "koop_tilt_GT2_16T", "the belt lies on its pulley"),
            ("ref_tilt_motor", "koop_tilt_GT2_16T", "the pulley on the motor's shaft"),
            ("ref_tilt_swing", "ref_tilt_", "references drawn through each other"), ("ref_tilt_hdmi_zone", "ref_tilt_", "references drawn through each other"),
            ("ref_tilt_camera", "ref_tilt_", "references drawn through each other"), ("ref_tilt_lens", "ref_tilt_", "references drawn through each other"),
            ("ref_tilt_bracket", "koop_tilt_turning_clamp$", "the bracket's dovetail in the clamp's jaws"),
            ("koop_tilt_turning_clamp$", "koop_tilt_turning_clamp_screws", "the clamp's screws in its own threads"),
            ("ref_tilt_pairs", "ref_tilt_wires", "the wires end at the pairs"), ("ref_tilt_plug", "ref_tilt_plug", "one plug, drawn at each station it passes")]
# how each printed part lies on the bed: which way is down. The builder fills this in; it is a statement, not a limit
BED = {"print_tilt_sole": "+z", "print_tilt_arm": "-y", "print_tilt_joint_pin_1": "-z", "print_tilt_joint_pin_2": "-z", "print_tilt_back_lid": "-z", "print_tilt_disc": "-y",
       "print_tilt_shaft": "-y", "print_tilt_pulley_120T": "+y", "print_tilt_pulley_104T": "+y", "print_tilt_magnet_plug": "-y", "print_tilt_motor_plate": "-y", "print_tilt_cam": "+y",
       "print_tilt_sensor_bridge": "+y", "print_tilt_sensor_shim": "+y", "print_tilt_stop_filler": "+y", "print_tilt_fit_clamp": "+y", "print_tilt_fit_bearing": "-y", "print_tilt_fit_collar": "-y", "print_tilt_fit_post": "-y", "print_tilt_fit_slot": "-y",
       "print_tilt_disc_L": "-y", "print_tilt_saddle": "-z", "print_tilt_spacer": "-y", "print_tilt_spacer_trim": "-y"}
# smallest gaps that are a criterion: (a, b, at least, criterion)
GAPS = [("ref_tilt_swing", "print_tilt_sole", 3.0, "TLT-08"), ("ref_tilt_swing", "print_tilt_arm", 3.0, "TLT-08"), ("ref_tilt_swing", "print_tilt_back_lid", 3.0, "TLT-08"),
        ("ref_tilt_swing", "print_pan_cover", 3.0, "TLT-08"), ("ref_tilt_swing", "print_base_shell", 3.0, "TLT-08"), ("ref_tilt_swing", "koop_tilt_fixed", 3.0, "TLT-08: screw heads in the sole's top"),
        ("print_tilt_sole", "print_pan_cover", 1.5, "TLT-01, TLT-43 b: the underside 3.6 mm above the flange is 1.5 mm above the pan cover"),
        ("koop_tilt_fixed", "print_pan_cover", 1.5, "O7: the joint's screw heads sunk in the sole's underside"),
        ("print_tilt_disc", "print_tilt_arm", 0.5, "the stop's finger in its groove; the shadow gap of 1.5 mm is tilt_geom's DISC_GAP"),
        ("print_tilt_shaft", "print_tilt_arm", 0.5, "shaft to the arm's face and the rib's bore"),
        ("ref_tilt_belt", "print_tilt_arm", 1.5, "TLT-11: the block's rear face, the fins, the bridge's posts"), ("ref_tilt_belt", "print_tilt_back_lid", 1.5, "TLT-11, TLT-31"),
        ("ref_tilt_belt", "koop_tilt_fixed", 1.5, "TLT-11: screw heads behind the plate"), ("ref_tilt_belt", "print_tilt_motor_plate", 1.5, "TLT-11: the plate and its lug inside the loop"),
        ("ref_tilt_belt", "print_tilt_sensor_bridge", 1.5, "TLT-11"), ("ref_tilt_belt", "ref_tilt_wires", 1.5, "TLT-11, TLT-42 (B6)"),
        ("print_tilt_pulley", "print_tilt_arm", 1.5, "TLT-31: pulley to the block's rear face, the head's wall, the hook's lip and the bridge's posts"),
        ("print_tilt_pulley", "print_tilt_back_lid", 1.5, "TLT-31"), ("print_tilt_pulley", "print_tilt_sensor_bridge", 1.5, "TLT-31"), ("print_tilt_pulley", "ref_tilt_wires", 1.5, "TLT-31, TLT-42: the sensor's wire behind the pulley"),
        ("koop_tilt_turning_screws", "print_tilt_sensor_bridge", 1.5, "TLT-31: the ties' heads before the sensor's slot"),
        ("koop_tilt_GT2_16T", "print_tilt_arm", 1.5, "TLT-31"), ("koop_tilt_GT2_16T", "print_tilt_back_lid", 1.5, "TLT-31: the motor pulley's hub before the lid"),
        ("koop_tilt_GT2_16T", "print_tilt_motor_plate", 1.5, "TLT-31: the 16T's flange behind the plate"),
        ("ref_tilt_motor", "print_tilt_back_lid", 1.5, "TLT-31: the motor's shaft tip before the lid"),
        ("ref_tilt_motor", "print_tilt_sole", 0.5, "TLT-40: the motor over the sole's pocket, at 7.5:1 as drawn; at the slot's lower end by tilt_geom"),
        ("koop_tilt_magnet", "koop_tilt_", 5.0, "TLT-19: steel near the magnet"), ("koop_tilt_magnet", "ref_tilt_motor", 5.0, "TLT-19: steel near the magnet"),
        ("ref_tilt_hdmi_zone", "print_tilt_", 0.0, "TLT-35"), ("ref_tilt_hdmi_zone", "koop_tilt_", 0.0, "TLT-35")]


# --- TLT-43, the fourth pass's form (written before the model exists; the builder runs it) ---
# Body names the builder must use: print_tilt_sole, print_tilt_arm, print_tilt_back_lid (fixed), print_tilt_disc (tilts), koop_tilt_* bought parts,
# ref_ references; tilt_geom.py must define FORM_XI (the arm's inner face from the pan axis) and FORM_HALF (45). Units: the API's cm, here mm.
R_BASE, EDGE_MAX, EDGE_SIZE = tg.R_BASE, 3.0, 1.5   # a chamfer of 1.5 on the corner of 123 degrees between the arm's side and its back is 2.63 wide
MM = lambda p: (p.x * 10, p.y * 10, p.z * 10)


def named(ctx, prefix):
    return [b for n, b in ctx.inside if n.startswith(prefix)]


def samples(b, n=4):
    """Points of a body in mm: its vertices, nine points along every edge, and an n x n parametric grid on every face, kept where the grid point is on or in the body.
    ponytail: the largest extent of a bulging face between its edges is found only as far as the grid reaches; for the planar and axis-parallel shapes of this form the edges decide."""
    for v in b.vertices:
        yield MM(v.geometry)
    for e in b.edges:
        ok, t0, t1 = e.evaluator.getParameterExtents()
        for i in range(1, 9) if ok else ():
            ok2, p = e.evaluator.getPointAtParameter(t0 + (t1 - t0) * i / 9)
            if ok2:
                yield MM(p)
    for f in b.faces:
        rng = f.evaluator.parametricRange()
        for i in range(n):
            for j in range(n):
                ok, p = f.evaluator.getPointAtParameter(adsk.core.Point2D.create(rng.minPoint.x + (rng.maxPoint.x - rng.minPoint.x) * (i + 0.5) / n, rng.minPoint.y + (rng.maxPoint.y - rng.minPoint.y) * (j + 0.5) / n))
                if not ok:
                    continue
                try:
                    if b.pointContainment(p) == adsk.fusion.PointContainment.PointOutsidePointContainment:
                        continue
                except Exception:    # no containment test: keep the point (it can only widen the extent, so a pass is never faked)
                    pass
                yield MM(p)


def tlt_43_a_nothing_overhangs(c):
    """a. every non-tilting print_tilt_ body within 82.5 + 0.05 mm of the pan axis. Exact on edges and vertices, sampled on faces (see samples)."""
    if not c.fixed_print:
        return c.line(False, "TLT-43 a no non-tilting print_tilt_ body in the model")
    r, who = max((math.hypot(x, y), n + "/" + b.name) for n, b in c.fixed_print for x, y, z in samples(b))
    c.line(r <= R_BASE + 0.05, "TLT-43 a the widest non-tilting printed point is %.2f mm from the pan axis (%s), at most %.2f; %d bodies" % (r, who, R_BASE + 0.05, len(c.fixed_print)))


def tlt_43_b_sole_disc(c):
    """b. the sole's rim: a vertical cylinder of Ø165 +- 0.3 about the pan axis all the way round; the gap from the sole's underside to the pan cover's top, by vertical rays
    at r 78 every 15 degrees, even within 0.2 mm. Exact (faces and ray hits)."""
    sole, cover = named(c, "print_tilt_sole"), named(c, "print_pan_cover")
    if not sole:
        return c.line(False, "TLT-43 b no such body: print_tilt_sole")
    rims, bins = [], set()
    for b in sole:
        for f in b.faces:
            g = f.geometry
            if g.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(g.axis.z) > 0.9999 and math.hypot(g.origin.x, g.origin.y) * 10 < 0.1 and abs(g.radius * 10 - R_BASE) < 0.5:
                rims.append(g.radius * 20)
                rng = f.evaluator.parametricRange()
                (u0, v0), (u1, v1) = (rng.minPoint.x, rng.minPoint.y), (rng.maxPoint.x, rng.maxPoint.y)
                for i in range(72):               # which of the two parameters runs round is not fixed: sample along both
                    for u, v in ((u0 + (u1 - u0) * (i + 0.5) / 72, (v0 + v1) / 2), ((u0 + u1) / 2, v0 + (v1 - v0) * (i + 0.5) / 72)):
                        ok, p = f.evaluator.getPointAtParameter(adsk.core.Point2D.create(u, v))
                        if ok:
                            bins.add(int((math.degrees(math.atan2(p.y, p.x)) % 360) // 10))
    c.line(bool(rims) and all(abs(d - 2 * R_BASE) <= 0.3 for d in rims) and len(bins) == 36,
           "TLT-43 b the sole's rim: %d cylinder faces about the pan axis, diameters %s (2 x R_BASE +- 0.3), %d of 36 ten-degree sectors covered" % (len(rims), sorted(set(round(d, 2) for d in rims)), len(bins)))
    if not cover:
        return c.line(False, "TLT-43 b no such body: print_pan_cover (the gap to the base cannot be measured)")
    tokens = {id_: k for k, bs in (("sole", sole), ("cover", cover)) for id_ in (b.entityToken for b in bs)}
    gaps, missed = [], []
    for a0 in range(0, 360, 15):
        for a in (a0, a0 + 7, a0 - 7, a0 + 11, a0 - 11, a0 + 19, a0 - 19, a0 + 27, a0 - 27):   # a ray that falls in a screw hole of the sole or in one of the cover's two recesses over the base's connectors (Ø174: the west one is 33.5 wide) is taken aside
            x, y = 78.0 * math.cos(math.radians(a)) / 10, 78.0 * math.sin(math.radians(a)) / 10
            pts = adsk.core.ObjectCollection.create()
            hits = c.root.findBRepUsingRay(adsk.core.Point3D.create(x, y, (c.za + 200.0) / 10), adsk.core.Vector3D.create(0, 0, -1), adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, pts)
            z = {"sole": [], "cover": []}
            for i in range(hits.count):
                k = tokens.get(hits.item(i).body.entityToken)
                if k:
                    z[k].append(pts.item(i).z * 10)
            if z["sole"] and z["cover"]:
                gaps.append(min(z["sole"]) - max(z["cover"]))
                break
        else:
            missed.append(a0)
    c.line(len(gaps) == 24 and max(gaps) - min(gaps) <= 0.2,
           "TLT-43 b the gap, sole's underside to the pan cover's top at r 78: %s mm over %d of 24 angles (spread at most 0.2)%s" % ("%.2f to %.2f" % (min(gaps), max(gaps)) if gaps else "none", len(gaps), "; no hit at %s degrees" % missed if missed else ""))


ROUNDS = (tg.FORMS6["F174S"]["rb"], tg.FORMS6["F174S"]["sr"], tg.FORMS6["F174S"]["fil"])   # 10, 6, 15: the form's own roundings (TLT-43, form F174S)


def rounds(f):
    """A face of the form's rounding: its sample point is within the rounding radius of the back's cylinder (F174S: one rounding along the whole back edge, the concave fillet before it)."""
    p = f.pointOnFace
    return math.hypot(p.x, p.y) * 10 >= R_BASE - max(ROUNDS) - 0.5


def face_kind(f, za):
    """(kind, size, text): plane, pan cylinder, tilt cylinder, break (chamfer or fillet, size = its width), hole (cylinder of r <= 6 that is not a fillet), or other."""
    g, S = f.geometry, adsk.core.SurfaceTypes
    t = g.surfaceType
    area = f.area * 100
    width = area / max(1e-9, max(e.length for e in f.edges) * 10)
    if t == S.PlaneSurfaceType:
        ok, nrm = f.evaluator.getNormalAtPoint(f.pointOnFace)
        slanted = max(abs(nrm.x), abs(nrm.y), abs(nrm.z)) < 0.999
        return ("break", width, "plane") if slanted and width <= EDGE_MAX else ("plane", width, "plane")
    if t == S.CylinderSurfaceType:
        r = g.radius * 10
        if abs(g.axis.z) > 0.9999 and math.hypot(g.origin.x, g.origin.y) * 10 < 0.1 and abs(r - R_BASE) < 0.05:
            return ("pan cylinder", r, "cylinder")
        if abs(g.axis.y) > 0.9999 and math.hypot(g.origin.x, g.origin.z - za / 10) * 10 < 0.1:
            return ("tilt cylinder", r, "cylinder")
        if abs(g.axis.z) > 0.9999 and math.hypot(g.origin.x, g.origin.y) * 10 < 0.1 and r < 35.0:
            return ("pan fit", r, "cylinder")     # boss, spigot and bore on the pan flange (TLT-01): under the sole, not form
        if width <= EDGE_MAX:
            return ("break", width, "fillet")
        if (abs(r - ROUNDS[2]) < 0.05 and abs(g.axis.y) > 0.9999) or (any(abs(r - v) < 0.05 for v in ROUNDS[:2]) and rounds(f)):
            return ("rounding", r, "cylinder r %.1f" % r)      # F174S: the concave fillet and the roundings of the back's edges
        return ("hole", r, "cylinder") if r <= 6.0 else ("other", r, "cylinder r %.1f" % r)
    if t == S.ConeSurfaceType and width <= EDGE_MAX:
        return ("break", width, "cone")
    if t == S.TorusSurfaceType and width <= EDGE_MAX:
        return ("break", width, "fillet")
    if width <= EDGE_MAX:                         # a chamfer between two cylinders is a NURBS surface
        return ("break", width, "ruled")
    if t in (S.TorusSurfaceType, S.NurbsSurfaceType) and rounds(f):
        return ("rounding", width, "rounding")        # F174S: the varying radius on the back edge, the torus where it meets the head's crown
    return ("other", width, str(t))


def setback(f):
    """The chamfer's size on a break face: its width where its two long edges are halfway, over 2 cos(half the angle between the normals of the faces it joins).
    A face's width alone is not the break's size: 1.5 mm on a square edge is 2.12 wide, on the arm's back corners 2.63. Measured at seven places along its longest edge, the largest counts.
    The break round the head's crown, which the lid's seam cuts into by 0.1 mm, is measured where it is whole."""
    own = sorted(f.edges, key=lambda e: -e.length)
    e1, rest, vals = own[0], [e for e in own[1:] if e.length * 10 > 2 * EDGE_MAX], []
    _, a, b = e1.evaluator.getParameterExtents()
    for frac in (0.1, 0.25, 0.37, 0.5, 0.63, 0.75, 0.9):
        _, p = e1.evaluator.getPointAtParameter(a + (b - a) * frac)
        across = []
        for e2 in rest:
            _, a2, b2 = e2.evaluator.getParameterExtents()
            across += [(p.distanceTo(s), i, e2, s) for i in range(1, 400) for ok, s in [e2.evaluator.getPointAtParameter(a2 + (b2 - a2) * i / 400)] if ok]   # the point across, by sampling
        if not across:
            continue
        w, i, e2, q = min(across, key=lambda t: t[0])
        if i in (1, 399):
            continue                                  # the edge across ends before this place (cut away): no width to measure here
        n1, n2 = ([g for g in e.faces if g != f][0].evaluator.getNormalAtPoint(s)[1] for e, s in ((e1, p), (e2, q)))
        if n1.angleTo(n2) < math.radians(150):       # not an edge where the lid's seam cut the break: the face across is then the seam's wall, facing back
            vals.append(w * 10 / (2 * math.cos(n1.angleTo(n2) / 2)))
    return max(vals) if vals else 0.0


def shows(c, f):
    """A face shows when a ray from a point on it, along its outward normal, meets no face of a printed or bought body (references and the camera do not hide anything)."""
    p = f.pointOnFace
    ok, nrm = f.evaluator.getNormalAtPoint(p)
    o = adsk.core.Point3D.create(p.x + nrm.x * 0.02, p.y + nrm.y * 0.02, p.z + nrm.z * 0.02)
    hits = c.root.findBRepUsingRay(o, adsk.core.Vector3D.create(nrm.x, nrm.y, nrm.z), adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False)
    return not any(hits.item(i).body.entityToken in c.solid for i in range(hits.count))


def tlt_43_c_three_kinds_of_face(c):  # F174S has roundings as a fourth kind (S1-24): rb 10, sr 6, fil 15; the breaks stay 1.5
    """c. every outer face of sole and arm is a plane, the pan cylinder r 82.5, the tilt cylinder, or an edge break no wider than 3.0; all breaks one size (see setback) within 0.1.
    Break faces under 5 mm2 are the ends of a break cut off by the joint between sole and arm: counted, not measured.
    Outer = a face that shows (see shows): the rooms inside the arm are in its outer shell too, since they are open below. A thin slanted plane counts as a break, a screw hole
    (cylinder r <= 6) is not judged here (d judges where holes may be), nor are boss, spigot and bore on the pan flange."""
    bodies = named(c, "print_tilt_sole") + named(c, "print_tilt_arm")
    if not bodies:
        return c.line(False, "TLT-43 c no such bodies: print_tilt_sole, print_tilt_arm")
    count, offenders, breaks = {}, [], []
    for b in bodies:
        for sh in b.shells:
            if sh.isVoid:
                continue
            for f in sh.faces:
                if not shows(c, f):
                    continue
                kind, size, text = face_kind(f, c.za)
                count[kind] = count.get(kind, 0) + 1
                if kind == "other":
                    offenders.append("%s: %s, %.0f mm2" % (b.name, text, f.area * 100))
                if kind == "break" and f.area * 100 > 5.0:
                    breaks.append(setback(f))
    c.line(not offenders, "TLT-43 c outer faces %s; %d offenders%s" % (count, len(offenders), (": " + "; ".join(offenders[:12])) if offenders else ""))
    c.line(bool(breaks) and max(breaks) - min(breaks) <= 0.1 and abs(min(breaks) - EDGE_SIZE) <= 0.1,
           "TLT-43 c edge breaks: %d faces measured, size %s mm (one size within 0.1, the block model's 1.5)" % (len(breaks), "%.2f to %.2f" % (min(breaks), max(breaks)) if breaks else "none"))


SHOWN = ("motor", "belt", "pulley", "gt2", "bearing", "stop", "wire")


def tlt_43_d_nothing_shows(c):
    """d (fifth pass). No bought motor, belt, pulley, bearing, stop or wire body (koop_tilt_ and ref_tilt_motor/belt, by name) outside the arm's envelope. The arm's flat sides and
    what is left of its back have one outer loop each; the lid's back has exactly two holes, both low (its screws); the sole's top has the four counterbores of the pan-flange
    screws before the arm (owner, 2026-12-03) and no other hole that is open to the sky (fourth review B9: a ray straight up from each inner loop's edge must meet a body). The envelope is a box in x, z and the cylinder r 82.5 in y: by bounding box, exact for parts aligned to the axes, wider for others (so a pass is real)."""
    xi, half = getattr(tg, "FORM_XI", None), getattr(tg, "FORM_HALF", None)
    if xi is None or half is None:
        return c.line(False, "TLT-43 d tilt_geom.py defines no FORM_XI / FORM_HALF: the arm's envelope is unknown")
    z_lo, z_hi = c.z0 + tg.SOLE_UNDER, c.za + half
    worst, who, n = -1e9, "", 0
    for name, b in c.inside:
        if not (name.startswith("koop_tilt_") or name.startswith(("ref_tilt_motor", "ref_tilt_belt"))) or not any(k in (name + b.name).lower() for k in SHOWN):
            continue
        n += 1
        bb = b.boundingBox
        lo, hi = MM(bb.minPoint), MM(bb.maxPoint)
        over = max(abs(lo[0]) - half, abs(hi[0]) - half, xi - lo[1], max(math.hypot(x, y) for x in (lo[0], hi[0]) for y in (lo[1], hi[1])) - R_BASE, z_lo - lo[2], hi[2] - z_hi)
        if over > worst:
            worst, who = over, name + "/" + b.name
    c.line(n > 0 and worst <= 0.05, "TLT-43 d %d bought motor, belt, pulley, bearing, stop and wire bodies; the one that reaches furthest out of the arm's envelope (y >= %.1f, |x| <= %.1f, r <= %.1f): %s by %.2f mm" % (n, xi, half, R_BASE, who, worst))
    bad = []
    for b in named(c, "print_tilt_arm"):
        for f in b.faces:
            g, S = f.geometry, adsk.core.SurfaceTypes
            ok, nrm = f.evaluator.getNormalAtPoint(f.pointOnFace)
            back = g.surfaceType == S.CylinderSurfaceType and abs(g.axis.z) > 0.9999 and abs(g.radius * 10 - R_BASE) < 0.05 and f.pointOnFace.z * 10 - c.z0 > tg.FOOT_TOP
            side = g.surfaceType == S.PlaneSurfaceType and abs(nrm.x) > 0.999 and abs(abs(f.pointOnFace.x) * 10 - half) < 0.05
            if (back or side) and f.loops.count != 1:
                bad.append("%s %s: %d loops, %.0f mm2" % (b.name, "back" if back else "side", f.loops.count, f.area * 100))
    c.line(bool(named(c, "print_tilt_arm")) and not bad, "TLT-43 d the arm's back and flat sides have no hole or pocket (one loop each)%s" % ((": " + "; ".join(bad[:10])) if bad else "" if named(c, "print_tilt_arm") else ": no such body print_tilt_arm"))
    holes = []
    for b in named(c, "print_tilt_back_lid"):
        for f in b.faces:
            g = f.geometry
            if g.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(g.axis.z) > 0.9999 and abs(g.radius * 10 - R_BASE) < 0.05:
                holes += [lp.boundingBox.maxPoint.z * 10 - c.z0 for lp in f.loops if not lp.isOuter]
    c.line(len(holes) == 2 and max(holes) <= tg.FOOT_TOP + 20.0, "TLT-43 d the back lid has %d holes in its back, their tops at z %s (exactly two, within 20 mm of the sole's top)%s"
           % (len(holes), ", ".join("%.1f" % h for h in sorted(holes)) or "-", "" if named(c, "print_tilt_back_lid") else ": no such body print_tilt_back_lid"))
    sky, four = [], []
    allowed = [(tg.YOKE_R * math.cos(math.radians(a)), tg.YOKE_R * math.sin(math.radians(a))) for a in tg.YOKE_ANGLES if tg.YOKE_R * math.sin(math.radians(a)) < xi]
    for b in named(c, "print_tilt_sole"):
        for f in b.faces:
            ok, nrm = f.evaluator.getNormalAtPoint(f.pointOnFace)
            if f.geometry.surfaceType != adsk.core.SurfaceTypes.PlaneSurfaceType or nrm.z < 0.999 or abs(f.pointOnFace.z * 10 - c.z0 - tg.FOOT_TOP) > 0.05:
                continue
            for lp in f.loops:
                if lp.isOuter:
                    continue
                lo, hi = MM(lp.boundingBox.minPoint), MM(lp.boundingBox.maxPoint)
                cx, cy, wide = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, max(hi[0] - lo[0], hi[1] - lo[1])
                if any(math.hypot(cx - x, cy - y) < 0.1 for x, y in allowed) and wide <= 7.0:
                    four.append("x %.1f, y %.2f" % (cx, cy))
                    continue
                q = lp.edges.item(0).pointOnEdge
                hits = c.root.findBRepUsingRay(adsk.core.Point3D.create(q.x, q.y, q.z + 0.002), adsk.core.Vector3D.create(0, 0, 1), adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False)
                if not any(hits.item(i).body.entityToken in c.solid for i in range(hits.count)):
                    sky.append("x %.1f, y %.1f" % (q.x * 10, q.y * 10))
    c.line(bool(named(c, "print_tilt_sole")) and len(four) == len(allowed) == 4 and not sky,
           "TLT-43 d the sole's top: the four pan-flange screws before the arm show in their counterbores (%s), as the owner settled; %d other holes open to the sky%s" % ("; ".join(sorted(four)) or "none found", len(sky), (": " + "; ".join(sky[:8])) if sky else ""))


def tlt_43_e_three_bodies(c):
    """e (fifth pass). the non-tilting print_tilt_ bodies that show from outside, at most three: sole, arm and back lid. A face shows when a ray from a point on it, along its outward normal, meets no other face of the
    model's own bodies. The closest possible: one sample point per face (pointOnFace), so a face that is only partly covered counts by that point."""
    shown = {}
    for n, b in c.fixed_print:
        for sh in b.shells:
            if sh.isVoid:
                continue
            for f in sh.faces:
                if shows(c, f):
                    shown.setdefault(n, 0)
                    shown[n] += 1
    c.line(0 < len(shown) <= 3 and set(shown) <= {"print_tilt_sole", "print_tilt_arm", "print_tilt_back_lid"}, "TLT-43 e %d non-tilting printed bodies show from outside (at most 3: sole, arm, back lid): %s" % (len(shown), ", ".join("%s (%d faces)" % kv for kv in sorted(shown.items())) or "none found"))


FORM_CHECKS = (tlt_43_a_nothing_overhangs, tlt_43_b_sole_disc, tlt_43_c_three_kinds_of_face, tlt_43_d_nothing_shows, tlt_43_e_three_bodies)


def tlt_43_f_form_f174s(c):
    """The built stage is form F174S (the owner, 2026-12-04): the sole's rim and the tilt axis are tilt_geom's FORMS6["F174S"]. Rim: the widest point of print_tilt_sole
    from the pan axis. Axis: the middle of print_tilt_shaft's bounding box (the shaft's flange is round about it)."""
    f = tg.FORMS6["F174S"]
    sole, shaft = named(c, "print_tilt_sole"), named(c, "print_tilt_shaft")
    if not sole or not shaft:
        return c.line(False, "TLT-43 F174S no such bodies: print_tilt_sole, print_tilt_shaft")
    r = max(math.hypot(x, y) for b in sole for x, y, z in samples(b))
    bb = shaft[0].boundingBox
    h = (bb.minPoint.z + bb.maxPoint.z) * 5 - c.z0
    c.line(abs(r - f["sole"]) <= 0.15, "TLT-43 F174S the sole reaches %.2f mm from the pan axis (form F174S: %.1f)" % (r, f["sole"]))
    c.line(abs(h - f["h"]) <= 0.05, "TLT-43 F174S the tilt axis is %.2f mm above the flange (form F174S: %.1f)" % (h, f["h"]))


FORM_CHECKS += (tlt_43_f_form_f174s,)

def check():
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    tl = d.timeline
    bad = [tl.item(i).name for i in range(tl.count) if tl.item(i).healthState in (adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState, adsk.fusion.FeatureHealthStates.WarningFeatureHealthState)]
    print("document:", app.activeDocument.name, "| timeline:", tl.count, "items, errors or warnings:", bad)
    z0 = d.userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE    # the flange's face, mm
    za, H = z0 + tg.H, tg.H
    P3, V3, M3 = adsk.core.Point3D, adsk.core.Vector3D, adsk.core.Matrix3D

    def top(o):
        n = o.fullPathName.split("+")[0].split(":")[0]
        return n if n.startswith(("print_", "koop_", "ref_")) else "ref_board_step"

    inside, loose, hidden = [], [], []
    for o in root.allOccurrences:
        for b in o.bRepBodies:
            if not b.isLightBulbOn:
                hidden.append((top(o), b))
            else:
                (loose if b.boundingBox.minPoint.x * 10 > LOOSE_FROM_X else inside).append((top(o), b))
    print("loose, outside the assembly:", sorted(set(n for n, _ in loose if "tilt" in n)))
    print("fit tests inside the assembly (must be none):", sorted(set(n for n, b in inside if n.startswith("print_tilt") and "fit" in n)))
    tilt = [(n, b) for n, b in inside if "_tilt_" in n]
    turning = [(n, b) for n, b in tilt if n.startswith(TURNING)]
    fixed = [(n, b) for n, b in inside if not n.startswith(TURNING)]
    fixed_print = [(n, b) for n, b in tilt if n.startswith("print_tilt_") and not n.startswith(TURNING)]
    below = [(n, b) for n, b in inside if "_tilt_" not in n]                   # the base and the pan stage
    pan_turns = lambda n, b: n.startswith(PAN_TURNING) or b.name.startswith("tie ")

    def line(ok, text):
        print(("ok   " if ok else "FAIL ") + text)

    # --- TLT-06, TLT-07, TLT-08, TLT-11, TLT-37: from the bodies and from tilt_geom ---
    shaft = [b for n, b in tilt if n.startswith("print_tilt_shaft")]
    if shaft:
        bb = shaft[0].boundingBox
        line(abs((bb.minPoint.z + bb.maxPoint.z) * 5 - za) < 0.05 and abs(bb.minPoint.x + bb.maxPoint.x) * 5 < 0.05 and (bb.minPoint.z + bb.maxPoint.z) * 5 - z0 <= AXIS_MAX + 0.05,
             "TLT-06 tilt axis %.1f mm above the flange (at most %.0f: R6 raised the 125 to 140; F174S stands at 130.0 by the owner's ruling of 2026-12-09), %.2f mm east of the pan axis" % ((bb.minPoint.z + bb.maxPoint.z) * 5 - z0, AXIS_MAX, (bb.minPoint.x + bb.maxPoint.x) * 5))
    cam = [b for n, b in tilt if n.startswith("ref_tilt_camera")]
    com = [w / 2 + tg.STACK5 - tg.FORM_XI for w in tg.CAMERA_W]
    near = max(b.boundingBox.maxPoint.y * 10 for b in cam) if cam else None
    line(cam and abs(near - (tg.FORM_XI - tg.STACK5)) < 0.05 and com[0] <= tg.COM_MAX4[0] and com[1] <= tg.COM_MAX4[1],
         "TLT-07 camera's near side at y %s in the model (tilt_geom: %.1f); its centre %.1f / %.1f mm off the pan axis for 125 / 150 mm wide (at most %.0f / %.0f), bracket as ASSUMED" % (near, tg.FORM_XI - tg.STACK5, *com, *tg.COM_MAX4))
    r, who = max((math.hypot(v.geometry.x * 10, v.geometry.z * 10 - za), n) for n, b in turning if not n.startswith("ref_") for v in b.vertices)
    line(r <= tg.CLAMP_R_MAX + 0.05, "TLT-08 disc, clamp and knob reach %.1f mm from the tilt axis (%s), at most %.0f" % (r, who, tg.CLAMP_R_MAX))
    f = tg.figures()
    for name in tg.SETUPS:
        line(f[name][1] >= 6.0, "TLT-11 %s: %.2f teeth in mesh without idlers (at least 6), by tilt_geom" % (name, f[name][1]))
    for name, (teeth, belt) in tg.SETUPS.items():
        line(belt - tg.over_flange(tg.SLOT5[0], teeth) >= 0, "TLT-10 (K2) %s: the belt of %d mm goes over the 16T's flange with the motor at the slot's top, by tilt_geom: it needs %.1f mm there" % (name, belt, tg.over_flange(tg.SLOT5[0], teeth)))
    print("note TLT-37 the arm is open at its back; whether it is stiff enough with the lid carrying nothing is form_e.py --back's line TLT-41, a calculation on JOINT5 as built here, not a test of this model. Its openings: "
          + "; ".join("%s (%s): %s" % o for o in tg.OPENINGS5))

    # --- TLT-43 a to e: the form, on print_tilt_sole, _arm, _back_lid (fixed) and _disc (tilting) ---
    solid = {b.entityToken for n, b in inside if n.startswith(("print_", "koop_"))}
    ctx = types.SimpleNamespace(fixed_print=fixed_print, inside=inside, root=root, z0=z0, za=za, line=line, solid=solid)
    for fn in FORM_CHECKS:
        try:
            fn(ctx)
        except Exception as e:    # say which check broke rather than stop
            line(False, f"TLT-43 {fn.__name__[7]} {fn.__name__} raised {e!r}")

    # --- interference at tilt 0 ---
    def why(a, b):
        is_ = lambda n, x: n.split("/")[0] == x[:-1] if x.endswith("$") else n.startswith(x)
        w = [t for x, y, t in EXPECTED if (is_(a, x) and is_(b, y)) or (is_(a, y) and is_(b, x))]
        return w[0] if w else ""

    col = adsk.core.ObjectCollection.create()
    for n, b in inside:
        col.add(b)
    seen = {}
    for res in d.analyzeInterference(d.createInterferenceInput(col)):
        a, b = [(top(e.assemblyContext) if e.assemblyContext else e.parentComponent.name) for e in (res.entityOne, res.entityTwo)]
        key = tuple(sorted((a, b)))
        if not any("_tilt_" in k for k in key):
            continue    # the base and pan stage among themselves: check_pan.py
        seen.setdefault((key, why(*key)), []).append((round(res.interferenceBody.volume * 1000, 1), res.entityOne.name[:28], res.entityTwo.name[:28]))
    clash = 0
    for (key, w), items in sorted(seen.items()):
        if w:
            print(f"expected {key[0]} <> {key[1]}: {len(items)} ({w})")
        elif "ref_tilt_wires" in key and sum(i[0] for i in items) <= WIRE_TOUCH:
            print(f"contact {key[0]} <> {key[1]}: {sum(i[0] for i in items):.1f} mm3, at most {WIRE_TOUCH} (a cable lying against its wall)")
        else:
            clash += 1
            line(False, f"TLT-33 CLASH at tilt 0: {key[0]} <> {key[1]}: {len(items)} pairs, {sum(i[0] for i in items):.1f} mm3; the largest {max(items)}")
    line(not clash, "TLT-33 tilt 0: %d unexpected interferences among %d bodies" % (clash, len(inside)))

    # --- everything else on temporary copies ---
    tb = adsk.fusion.TemporaryBRepManager.get()
    INTERSECT = adsk.fusion.BooleanTypes.IntersectionBooleanType

    def overlap(a, b_body):
        la, ha, lb, hb = a.boundingBox.minPoint, a.boundingBox.maxPoint, b_body.boundingBox.minPoint, b_body.boundingBox.maxPoint
        if la.x > hb.x or lb.x > ha.x or la.y > hb.y or lb.y > ha.y or la.z > hb.z or lb.z > ha.z:
            return 0.0
        c = tb.copy(a)
        try:
            tb.booleanOperation(c, tb.copy(b_body), INTERSECT)
        except RuntimeError:
            return 0.0
        return c.volume * 1000 if c.faces.count else 0.0

    def rot(ang, axis, z=0.0):
        m = M3.create()
        m.setToRotation(math.radians(ang), V3.create(*axis), P3.create(0, 0, z / 10))
        return m

    def moved(bodies, *ms):
        out = []
        for n, b in bodies:
            c = tb.copy(b)
            for m in ms:
                tb.transform(c, m)
            out.append((n if "/" in n else n + "/" + b.name, c))        # a copy has no name: keep the body's with the component's
        return out

    def hits(group, others, skip=lambda a, b: False, least=0.05):
        h = {}
        for n, c in group:
            for fn, fb in others:
                if skip(n, fn) or why(n, fn):
                    continue
                v = overlap(c, fb)
                if v > least:
                    h[(n, fn)] = round(h.get((n, fn), 0.0) + v, 1)
        return h

    say = lambda h: "no interference" if not h else h
    tilt_m = lambda ang: rot(ang, (0, 1, 0), za)
    still = [(n, b) for n, b in fixed if n.startswith(("print_tilt_", "koop_tilt_", "ref_tilt_motor", "ref_tilt_belt", "ref_tilt_wires", "print_pan_", "koop_pan_", "print_base_shell"))]
    refs_skip = lambda a, b: a.startswith("ref_") and b.startswith("ref_") and not (b.startswith("ref_tilt_wires") and not a.startswith("ref_tilt_swing"))
    live = [t for t in turning if not t[0].startswith("ref_tilt_hdmi_zone")]
    hard = lambda ts: [t for t in ts if not t[0].startswith("ref_")]
    for ang in TILTS:
        h = hits(moved(live, tilt_m(ang)), still, refs_skip)
        line(not h, "TLT-33 tilt %+d degrees: %s" % (ang, say(h)))
    lens = [t for t in live if t[0].startswith("ref_tilt_lens")]
    h = hits(lens, [t for t in live if not t[0].startswith(("ref_tilt_lens", "ref_tilt_swing", "ref_tilt_camera"))] + still)
    line(bool(lens) and not h, "TLT-24 a lens of %.0f mm, %.0f to %.0f mm ahead of the tilt axis, its side flush with the camera's near side, against disc, clamp, bracket and arm: %s" % (*tg.LENS, say(h)))

    # TLT-39, TLT-04: the plug at each station, six pairs
    plug = [t for t in inside if t[0].startswith("ref_tilt_plug")]
    h = hits(plug, [t for t in inside if not t[0].startswith("ref_")])
    line(bool(plug) and not h, "TLT-39 a plug %.1f x %.2f x %.1f mm at %d stations from the pan bore to the east bay room (the west channel mirrors it): %s" % (*tg.PLUG, len(plug), say(h)))
    pairs = [t for t in inside if t[0].startswith("ref_tilt_pairs")]
    line(not pairs and bool(plug), "TLT-04 (a harness since 2026-12-04): %d connector pairs drawn (none: every cable runs unbroken from the board to its unit), the plug passes at %d stations; a clash shows above" % (len(pairs), len(plug)))
    runs = [t for t in inside if t[0].startswith("ref_tilt_wires")]
    line(len(runs) >= 1, "TLT-42 %d body of wires drawn that lie still (the cables share one trunk, then the motor, the camera and the sensor); a clash shows above. How each is laid is in the build notes, not swept here" % len(runs))

    # TLT-11, TLT-33: each set-up in place, and the motor at both ends of its slot
    def named(comp, text):
        return [(n, b) for n, b in inside + hidden if n.startswith(comp) and text in b.name]

    drive = ("ref_tilt_motor", "ref_tilt_belt", "print_tilt_pulley", "koop_tilt_GT2_16T", "print_tilt_motor_plate")   # the plate is drawn at 7.5:1 and goes with the motor
    around = [(n, b) for n, b in inside if not n.startswith(drive) and not n.startswith("ref_") and not b.name.startswith("motor M3") and not n.startswith("print_tilt_cam")]
    # the jack is drawn on the plate at 7.5:1: with the motor at 6.5:1 or at the slot's ends the plate, and the bolt on its lug, stand elsewhere, so it is no neighbour of those
    around_at = lambda state: around if state == "7.5:1" else [t for t in around if not t[1].name.startswith("jack ")]
    back = M3.create()
    back.translation = V3.create(-LOOSE_X / 10, 0, 0)
    p104 = moved([t for t in loose if t[0].startswith("print_tilt_pulley_104T")], back)
    p120 = [t for t in inside if t[0].startswith("print_tilt_pulley_120T")]
    mm = app.measureManager
    stands = [t for t in below if not pan_turns(*t)]
    for name, pulley in (("7.5:1", p120), ("6.5:1", p104)):
        belt, motor = named("ref_tilt_belt", "belt " + name), named("ref_tilt_motor", "tilt motor " + name)
        h = hits(pulley + belt + motor, around_at(name) + runs)
        gaps = sorted((mm.measureMinimumDistance(b, fb).value * 10, fn + "/" + fb.name) for _, b in belt for fn, fb in around if fn.startswith(("print_tilt_arm", "print_tilt_back_lid", "koop_tilt_fixed")))
        ok = bool(pulley and belt and motor) and not h and bool(gaps) and gaps[0][0] >= 1.5 - 1e-6
        line(ok, "TLT-11, TLT-33 set-up %s in place (pulley, belt, motor: %d bodies): %s; belt to the nearest fixed part %s" % (name, len(pulley + belt + motor), say(h), "%.2f mm (%s), at least 1.5" % gaps[0] if gaps else "not measured"))
        body = [t for t in tilt if not t[0].startswith(TURNING) and not t[0].startswith(drive) and not t[0].startswith(("ref_tilt_plug", "ref_tilt_pairs"))] + pulley + belt + motor
        for ta in (-90, 90):
            for pa in (tg.PAN_ANGLES[0], tg.PAN_ANGLES[-1]):
                h = hits(moved(moved([t for t in live if not t[0].startswith("print_tilt_pulley")], tilt_m(ta)) + body, rot(pa, (0, 0, 1))), stands, lambda a, b: a.startswith("ref_") and b.startswith("ref_"))
                line(not h, "TLT-33 set-up %s, tilt %+d, pan %+d degrees, against %d bodies of base and pan stage: %s" % (name, ta, pa, len(stands), say(h)))
    for end in ("slot upper end", "slot lower end"):
        motor = named("ref_tilt_motor", "tilt motor " + end)
        h = hits(motor, around_at(end) + runs)
        line(bool(motor) and not h, "TLT-10, TLT-33 motor at the %s: %s" % (end, say(h)))
    # S1-32, S1-36 (R1, R2, R3, TLT-44): the motor carries its lead bushing (LEADS6) on its east face. Clear of the arm at both ends of the slot (the window) and, with its tail first from the back,
    # on its way in at the middle of the travel (the lead slot through the east rail and its thick end): swept in steps of 2.5 mm out of its place, against the arm alone
    arm_only = [t for t in inside if t[0].startswith("print_tilt_arm")]
    bush_x = tg.MOTOR_SQ / 2 + tg.LEADS6[2]
    for end in ("slot upper end", "slot lower end", "slot middle"):
        motor = named("ref_tilt_motor", "tilt motor " + end)
        has = bool(motor) and all(b.boundingBox.maxPoint.x * 10 >= bush_x - 0.01 for _, b in motor)
        h = hits(motor, arm_only)
        line(has and bool(arm_only) and not h, "R2, TLT-44 the motor with its lead bushing (%.1f x %.1f, %.1f proud of the east face) at the %s, against the arm: %s" % (tg.LEADS6[1], tg.LEADS6[1], tg.LEADS6[2], end, say(h) if has else "no such body, or no bushing on it"))

    # TLT-33, TLT-35: pan -170 and +170, and the other hand (the yoke half a turn on the flange), tilt stage against base and pan stage
    whole = [t for t in tilt if not t[0].startswith(("ref_tilt_hdmi_zone", "ref_tilt_plug", "ref_tilt_pairs"))]
    for label, ang, others in [("pan %+d" % a, a, stands) for a in tg.PAN_ANGLES if a] + [("the other hand, pan 0", 180, below)] + [("the other hand, pan %+d" % a, a + 180, stands) for a in tg.PAN_ANGLES if a]:
        h = hits(moved(whole, rot(ang, (0, 0, 1))), others, lambda a, b: a.startswith("ref_") and b.startswith("ref_"))
        line(not h, "TLT-33 %s degrees, tilt 0, against %d bodies of base and pan stage: %s" % (label, len(others), say(h)))
    h = hits(moved(plug, rot(180, (0, 0, 1))), [t for t in below if not t[0].startswith("ref_")])
    line(not h, "TLT-35, TLT-39 the other hand: the plug's stations against the pan stage: %s" % say(h))

    # --- tools and parts on their way: swept bodies, which must hit nothing. Bracket and camera out of the clamp ---
    def rod(p, q, dia):
        return tb.createCylinderOrCone(P3.create(p[0] / 10, p[1] / 10, (z0 + p[2]) / 10), dia / 20, P3.create(q[0] / 10, q[1] / 10, (z0 + q[2]) / 10), dia / 20)

    def blocked(tools, bodies):
        return sorted(set((n if "/" in n else n + "/" + b.name)[:70] for t in tools for n, b in bodies if overlap(t, b) > 0.01))

    def head(b, way):
        """Where a key enters a screw: the middle of its bounding box, on the side the key comes from, 0.05 mm off."""
        lo, hi = b.boundingBox.minPoint.asArray(), b.boundingBox.maxPoint.asArray()
        p = [(u + v) * 5 for u, v in zip(lo, hi)]
        i = [abs(w) for w in way].index(1)
        p[i] = (hi[i] if way[i] > 0 else lo[i]) * 10 + way[i] * 0.05
        p[2] -= z0
        return p

    def reach(crit, what, screws, way, base, tool="a key of 4 x 60 mm"):
        """Each screw's key, straight along `way` from its head: a straight key turns in its own cylinder, so this is its whole sweep."""
        bad = []
        for n, b in screws:
            p = head(b, way)
            hh = blocked([rod(p, [u + w * 60.0 for u, w in zip(p, way)], 4.0)], [s_ for s_ in base if s_[1] != b])
            if hh:
                bad.append("%s: %s" % (b.name or n.split("/")[-1], hh))
        line(bool(screws) and not bad, "%s %s: %s to its %d screws: %s" % (crit, what, tool, len(screws), "free" if not bad else bad))

    def slides(crit, what, movers, base, way=(0, 1, 0), dist=90.0, step=5.0):
        """A part on its way out (or in): copies of it every `step` mm along `way`, against what stays."""
        bad = set()
        for k in range(1, int(dist / step) + 1):
            m = M3.create()
            m.translation = V3.create(*[w * k * step / 10 for w in way])
            bad |= set("%s at %.0f mm" % (h, k * step) for h in blocked([c for _, c in moved(movers, m)], base))
        line(bool(movers) and not bad, "%s %s, swept %.0f mm in steps of %.0f (%d bodies): %s" % (crit, what, dist, step, len(movers), "free" if not bad else sorted(bad)[:8]))

    screws = lambda comp, text: [(n, b) for n, b in inside if n == comp and b.name.startswith(text)]
    base = hard(still) + moved(hard(live), tilt_m(0))
    no_lid = [t for t in base if not t[0].startswith("print_tilt_back_lid") and not t[1].name.startswith("lid M3")]
    no_bridge = [t for t in no_lid if not t[0].startswith("print_tilt_sensor_bridge") and not t[1].name.startswith("bridge M3")]
    both_belts = named("ref_tilt_belt", "belt 7.5:1") + named("ref_tilt_belt", "belt 6.5:1")
    foot = screws("koop_tilt_fixed", "foot M3")
    under = [t for t in foot if t[1].boundingBox.minPoint.y * 10 > tg.FORM_XI]
    reach("TLT-02", "the four foot screws before the arm, from above, disc and clamp on", [t for t in foot if t not in under], (0, 0, 1), base, "a 2.5 mm key, 4 x 60 mm")
    # the two under the arm: lid and plate with the motor out (accepted, spec: 12 screws). An L-key of 2.5 mm, 18 x 56 (ISO 2936), either way round, swept over the 60 degrees a hex needs
    gone = ("print_tilt_motor_plate", "koop_tilt_GT2_16T")
    room = [t for t in no_lid if not t[0].startswith(gone) and not t[1].name.startswith(("plate M3", "motor M3"))]
    for n, b in under:
        p, ways, widest = head(b, (0, 0, 1)), [], 0
        for label, rise, arm_len in (("its short arm in the screw, the long arm out of the back", tg.KEY_ARM, 80.0), ("its long arm in the screw, the short arm turned under the room's roof", 56.0, tg.KEY_ARM)):
            top = (p[0], p[1], p[2] + rise)
            rest = [s_ for s_ in room if s_[1] != b]
            stem = not blocked([rod(p, top, 3.0)], rest)
            free = [stem and not blocked([rod(top, (top[0] + arm_len * math.cos(math.radians(a0)), top[1] + arm_len * math.sin(math.radians(a0)), top[2]), 3.0)], rest) for a0 in range(0, 360, 2)]
            run = best = 0
            for v in free + free:                     # the longest free stretch, round the circle
                run = run + 1 if v else 0
                best = max(best, run)
            widest = max(widest, min(360, 2 * (best - 1)) if best else 0)
            ways.append("%s: free over %d degrees" % (label, min(360, 2 * (best - 1)) if best else 0))
        line(widest >= 60, "TLT-02 %s under the arm, lid, plate and motor out, the belt hanging on the 120T: a 2.5 mm L-key (drawn 3 mm thick) every 2 degrees round; a hex needs 60 free in one stretch; %s" % (b.name, "; ".join(ways)))
    reach("TLT-10", "the plate's four screws, lid off, bridge on, both belts drawn", screws("koop_tilt_fixed", "plate M3"), (0, 1, 0), no_lid + both_belts, "a 2.5 mm key, 4 x 60 mm, from the back")
    # the cam's hex is in its disc's middle and goes round the pin with it: the key at twelve places on that circle (fourth review B9: one position)
    # the jack (TLT-46) replaced the cam: a 5.5 open spanner (SPAN55: head 13 x 3, handle 80 x 6) lies on the plate's lug round the bolt's head and turns it from the open back, +-15 degrees (SPAN_SWING6)
    jack = [b for n, b in inside if n == "koop_tilt_fixed" and b.name.startswith("jack M3x")]
    there = [t for t in no_lid if not t[1].name.startswith("jack ")] + both_belts   # lid off, the bridge on: the spanner goes under it
    bad = []
    if jack:
        jb = jack[0].boundingBox
        jy, jz = (jb.minPoint.y + jb.maxPoint.y) * 5, jb.minPoint.z * 10 - z0       # the bolt's axis y and the hex head's underside (the lug's top)
        sw, st, sl, sh = tg.SPAN55
        for ang in (-tg.SPAN_SWING6 / 2, 0.0, tg.SPAN_SWING6 / 2):
            head_ = tb.createBox(adsk.core.OrientedBoundingBox3D.create(P3.create(0, jy / 10, (z0 + jz + st / 2) / 10), V3.create(1, 0, 0), V3.create(0, 1, 0), sw / 10, sw / 10, st / 10))
            tb.booleanOperation(head_, tb.createBox(adsk.core.OrientedBoundingBox3D.create(P3.create(0, (jy + sl / 2) / 10, (z0 + jz + st / 2) / 10), V3.create(1, 0, 0), V3.create(0, 1, 0), sh / 10, sl / 10, st / 10)), adsk.fusion.BooleanTypes.UnionBooleanType)
            turn = M3.create()
            turn.setToRotation(math.radians(ang), V3.create(0, 0, 1), P3.create(0, jy / 10, 0))
            tb.transform(head_, turn)
            hh = blocked([head_], there)
            if hh:
                bad.append("%+.0f degrees: %s" % (ang, hh))
    line(bool(jack) and not bad, "TLT-10 the tension jack: a 5.5 open spanner (head %.0f x %.0f, handle %.0f x %.0f, ASSUMED) on the lug round the bolt's head, from the open back, +-%.0f degrees, lid off, bridge on, both belts drawn: %s"
         % (*tg.SPAN55[:2], *tg.SPAN55[2:], tg.SPAN_SWING6 / 2, "free" if jack and not bad else (bad[:4] or "no such bolt (jack M3x...)")))
    reach("TLT-19", "the sensor's bridge, lid off", screws("koop_tilt_fixed", "bridge M3"), (0, 1, 0), no_lid + both_belts, "a 2 mm key, 4 x 60 mm, from the back")
    reach("TLT-16", "the three ties, lid and bridge off", screws("koop_tilt_turning_screws", "tie M3"), (0, 1, 0), no_bridge + both_belts, "a 2.5 mm key, 4 x 60 mm, from the back")
    reach("TLT-17", "the disc on the shaft's flange, the clamp on the disc", screws("koop_tilt_turning_screws", "disc M3"), (0, -1, 0), base, "a 2 mm key, 4 x 60 mm, from the camera's side")
    lids, bad = screws("koop_tilt_fixed", "lid M3"), []
    for n, b in lids:
        lo, hi = MM(b.boundingBox.minPoint), MM(b.boundingBox.maxPoint)
        x, z = math.copysign(abs(tg.LID_BOSS["B"][0][0]), lo[0] + hi[0]), (lo[2] + hi[2]) / 2 - z0
        u = (x / tg.R_BASE, math.sqrt(tg.R_BASE ** 2 - x * x) / tg.R_BASE)
        hh = blocked([rod((u[0] * (tg.R_BASE + 0.1), u[1] * (tg.R_BASE + 0.1), z), (u[0] * (tg.R_BASE + 60.0), u[1] * (tg.R_BASE + 60.0), z), 4.0)], [s_ for s_ in base if s_[1] != b])
        if hh:
            bad.append("%s: %s" % (b.name, hh))
    line(len(lids) == 2 and not bad, "TLT-31 the lid's two screws: a 2 mm key, 4 x 60 mm, square to the back: %s" % ("free" if not bad else bad))
    yoke = [t for t in inside if t[0].startswith(("print_tilt_sole", "print_tilt_arm", "print_tilt_joint_pin", "koop_tilt_fixed"))]
    reach("O7, TLT-42", "the joint of sole and arm, from below, before the yoke is on the flange", screws("koop_tilt_fixed", "joint M3"), (0, 0, -1), yoke, "a 2.5 mm key, 4 x 60 mm")
    # parts on their way out of the open back, each against what is still there at that step of the notes
    part = lambda *names: [t for t in inside if t[0].startswith(names)]
    slides("TLT-19", "sensor out: the bridge straight back off its posts, lid off, its two screws out", part("print_tilt_sensor_bridge"), no_bridge + both_belts)
    slides("TLT-11", "the other reduction: the 120T straight back off the shaft, lid, bridge and the three ties off (the belt comes with it, over the 16T's flange by tilt_geom)", part("print_tilt_pulley_120T", "print_tilt_magnet_plug", "koop_tilt_magnet"),
           [t for t in no_bridge if not t[0].startswith(("print_tilt_pulley", "print_tilt_magnet_plug", "koop_tilt_magnet")) and "/tie M3" not in t[0]])   # the turning bodies here are copies: their names are in t[0]
    # at the slot's top, where the belt is lifted off, the plate's lug meets the bridge's lower end on its way back (found by this sweep): the plate is let down to where it runs first
    mid_up = M3.create()                                                       # S1-36: the lead slot is at the middle of the travel, so the motor comes out and goes in there: the plate drawn at 7.5:1 is raised to it
    mid_up.translation = V3.create(0, 0, (tg.centres(*tg.SETUPS["7.5:1"]) - sum(tg.belts6(tg.FORMS6["F174S"])[1]) / 2) / 10)
    slides("TLT-10", "motor out: plate, motor and 16T straight back, at the middle of the travel where the lead slot is (%.1f mm below the axis, the lead bushing through the slot); lid off, the bridge and the 120T in place, the cam turned back and the belt lifted off (neither drawn)" % (sum(tg.belts6(tg.FORMS6["F174S"])[1]) / 2),
           moved(part("print_tilt_motor_plate", "koop_tilt_GT2_16T") + screws("koop_tilt_fixed", "motor M3") + named("ref_tilt_motor", "tilt motor 7.5:1"), mid_up),
           [t for t in no_lid if not t[0].startswith(("print_tilt_motor_plate", "koop_tilt_GT2_16T", "print_tilt_cam")) and not t[1].name.startswith(("plate M3", "motor M3", "jack "))])   # the jack's bolt stands on the lug at 7.5:1 only
    slides("R3, TLT-10", "the motor with its lead bushing in at the middle of its travel: out of its place straight to the back, the bushing through the lead slot (z %.2f .. %.2f)" % (
        (tg.FORMS6["F174S"]["h"] - sum(tg.belts6(tg.FORMS6["F174S"])[1]) / 2) - tg.LEAD_SLOT6 / 2, (tg.FORMS6["F174S"]["h"] - sum(tg.belts6(tg.FORMS6["F174S"])[1]) / 2) + tg.LEAD_SLOT6 / 2),
        named("ref_tilt_motor", "tilt motor slot middle"), arm_only, dist=60.0, step=2.5)
    # the lid's way on: leaning 15 degrees about its upper edge it goes in under the hook's lip, then swings shut (tilt_geom HOOK5)
    lid = part("print_tilt_back_lid")
    rest = [t for t in no_lid]
    bad = []
    for lean, back_ in ((15, 8.0), (15, 6.0), (15, 4.0), (15, 2.0), (15, 0.0), (10, 0.0), (5, 0.0)):
        m = M3.create()
        m.setToRotation(math.radians(lean), V3.create(1, 0, 0), P3.create(0, tg.R_BASE / 10, (za + tg.LID_W5 - tg.SEAM5) / 10))
        t = M3.create()
        t.translation = V3.create(0, back_ / 10, 0)
        hh = blocked([c for _, c in moved(lid, m, t)], rest)
        if hh:
            bad.append("leaning %d degrees, %.0f mm back: %s" % (lean, back_, hh))
    line(bool(lid) and not bad, "TLT-31 the lid's way on: leaning 15 degrees about its upper edge from 8 mm back, then swung shut in steps of 5 degrees, against arm, sole and what is inside: %s" % ("free" if not bad else bad[:4]))
    print("note TLT-15, TLT-16 pressing the two 6806 in with a draw bar and driving them out (a drift on the first one's inner ring through the other seat, then a 3 mm pin through the rib on the second one's outer ring) is not a swept body here: tests/hardware/tilt-fit-test.md")
    print("note TLT-11 belt out with the 120T left on: a slack belt lifted over the 120T's rear flange (r %.0f, %.1f over the teeth's pitch line), the 16T, the cam and the bridge's two posts, all with their free ends to the back, is not a swept body here: tests/hardware/tilt-fit-test.md" % (tg.PULLEY5_R, tg.PULLEY5_R - 120 / math.pi))
    print("note TLT-10 the motor's four screws, the 16T's grub screws and the clamp's two 1/4 inch screws are done on the bench with the part in the hand: no tool test")
    knob = [(n, b) for n, b in turning if "knob" in b.name]
    hh = []
    for n, k in knob:
        bb = k.boundingBox
        lo, hi = bb.minPoint.asArray(), bb.maxPoint.asArray()
        size = [tg.PINCH6[1] / 10, tg.PINCH6[0] / 10, tg.PINCH6[1] / 10]         # the pinch grip (the owner, 2026-12-06; tilt_geom --mount): a slab PINCH6[0] thick along the tilt axis and PINCH6[1] across,
        ax = 0 if hi[0] - lo[0] >= hi[2] - lo[2] else 2                          # over the knob's length: its long side, x or z at tilt 0
        size[ax] = hi[ax] - lo[ax]
        grip = tb.createBox(adsk.core.OrientedBoundingBox3D.create(P3.create(*[(l + h) / 2 for l, h in zip(lo, hi)]), V3.create(1, 0, 0), V3.create(0, 1, 0), *size))
        hh += ["%s %.0f mm3" % ((nn + "/" + b.name)[:50], overlap(grip, b)) for nn, b in hard(still) + turning if "knob" not in b.name and "clamp SmallRig" not in b.name and not nn.startswith(("ref_tilt_swing", "ref_tilt_lens")) and overlap(grip, b) > 0.01]
    line(bool(knob) and not hh, "TLT-23 thumb and two fingers on the clamp's knob: a slab %.0f thick along the tilt axis and %.0f across, over the knob's length, bracket and camera in the clamp (the knob's size and side are ASSUMED): %s" % (*tg.PINCH6, "free" if not hh else sorted(set(hh))))

    # --- gaps at tilt 0 ---
    for pa, pb, least, what in GAPS:
        rows = sorted((mm.measureMinimumDistance(a, b).value * 10, na, a.name, nb, b.name) for na, a in inside for nb, b in inside if na.startswith(pa) and nb.startswith(pb) and na != nb and a != b)
        if rows:
            v, na, an, nb, bn = rows[0]
            line(v >= least - 1e-6, f"gap {pa} to {pb}: {v:.2f} mm, at least {least} ({what}); nearest {na}/{an} to {nb}/{bn}")
        else:
            line(False, f"gap {pa} to {pb}: no such bodies ({what})")

    # --- TLT-03: a pan angle for each key hole, both hands. The yoke turns, the holes stay; a key is a column of 8 mm, 60 mm tall ---
    def key_free(a):
        x, y = tg.KEY_R * math.cos(math.radians(a)) / 10, tg.KEY_R * math.sin(math.radians(a)) / 10
        key = tb.createCylinderOrCone(P3.create(x, y, (z0 + tg.PAN_COVER_TOP) / 10), 0.4, P3.create(x, y, (z0 + tg.PAN_COVER_TOP + 60) / 10), 0.4)
        return not any(overlap(key, b) > 0.01 for n, b in tilt if not n.startswith("ref_"))

    free = [h for h in tg.KEY_HOLES if any(key_free(h - p) for p in range(-170, 171, 10))]
    print("note TLT-03 the pan cover's key holes at r %.0f: %d of %d can be reached at some pan angle with the tilt stage on. Settled by the block model's approval (spec, 'Block model'): the sole is a disc of 165 over them, the cover closes before the tilt stage goes on" % (tg.KEY_R, len(free), len(tg.KEY_HOLES)))

    # --- downward faces of each printed part ---
    for n, b in sorted(inside + loose, key=lambda t: t[0]):
        if not n.startswith("print_tilt_"):
            continue
        how = BED.get(n, "-z")
        axis, sign = how[1], (1 if how[0] == "+" else -1)
        box = b.boundingBox
        size = sorted(((box.maxPoint.x - box.minPoint.x) * 10, (box.maxPoint.y - box.minPoint.y) * 10, (box.maxPoint.z - box.minPoint.z) * 10))
        lo = getattr(box.maxPoint, axis) if sign > 0 else getattr(box.minPoint, axis)
        down = []
        for face in b.faces:
            ok, nrm = face.evaluator.getNormalAtPoint(face.pointOnFace)
            fb = face.boundingBox
            level = getattr(fb.maxPoint, axis) if sign > 0 else getattr(fb.minPoint, axis)
            if sign * getattr(nrm, axis) > 0.72 and abs(level - lo) > 0.001:
                ext = sorted(((fb.maxPoint.x - fb.minPoint.x) * 10, (fb.maxPoint.y - fb.minPoint.y) * 10, (fb.maxPoint.z - fb.minPoint.z) * 10))
                down.append((round(abs(level - lo) * 10, 1), round(face.area * 100, 1), round(ext[1], 1), round(ext[2], 1)))
        area = sum(a for _, a, _, _ in down)
        line(size[2] <= 180.0, f"TLT-28 print {n}: box {size[0]:.0f} x {size[1]:.0f} x {size[2]:.0f} mm, bed side {how}: {len(down)} faces look down, {area:.0f} mm2 in all; the largest: (height above bed, mm2, box) {sorted(set(down), key=lambda t: -t[1])[:6]}")
