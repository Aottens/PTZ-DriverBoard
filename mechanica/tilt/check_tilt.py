"""Checks the tilt stage on the pan stage and base in the active Fusion design (specs/modules/tilt.md, TLT-33).
Run inside Fusion: exec this file with HERE set to its folder, then call check(). Prints one line per finding,
`ok` or `FAIL` with the criterion's id; changes nothing. The pan stage's own check is check_pan.py.

What it expects of the model (build_tilt.py), third pass:
- printed parts print_tilt_*, bought parts koop_tilt_*, references ref_tilt_*; loose copies beyond x = 140 mm;
- the yoke is two prints: print_tilt_sole and print_tilt_arm, with print_tilt_joint_pin_1 and _2 between them (O7);
- everything that turns with the camera has a name starting with one of TURNING, drawn at tilt 0;
- koop_tilt_turning_clamp: the owner's clamp (body `clamp ...`) and its knob (body `knob ...`); koop_tilt_turning_clamp_screws:
  the clamp's own screws; print_tilt_clamp_plate under it, drawn in one of the two positions of A10; the check turns them a
  quarter turn about the tilt axis for the other, and half a turn for the camera facing the other way;
- ref_tilt_swing: the cylinder of TLT-08, from the clamp's face; ref_tilt_bracket: the owner's bracket, of assumed size;
  ref_tilt_camera and ref_tilt_lens: a camera of assumed size and the lens of TLT-24; ref_tilt_hdmi_zone: the free space
  of TLT-35 beside a camera of 125 mm; koop_tilt_magnet: the magnet alone;
- ref_tilt_belt: bodies `belt 7.5:1` and `belt 6.25:1`, each the widest path of its set-up; ref_tilt_motor: bodies
  `tilt motor 7.5:1`, `tilt motor 6.25:1`, `tilt motor slot upper end`, `tilt motor slot lower end`. Only the 7.5:1 ones
  are switched on; print_tilt_pulley_100T stands loose at x = +LOOSE_X on the same y and z as the 120T;
- ref_tilt_plug: a plug with the wires of five cables beside it, as one body per station from the pan bore to the bay
  (TLT-39); ref_tilt_pairs: six mated pairs in the bay (TLT-04);
- ref_tilt_wires: the wires that lie still, one body per run of tilt_geom.WIRE_RUNS (TLT-42);
- ref_tilt_loop_up and ref_tilt_loop_down: the loops of TLT-25 and TLT-36 as they lie at tilt +90 and -90 degrees,
  drawn from tilt_geom.loops();
- in koop_tilt_fixed the screws are bodies named `cover M3...`, `stop M3...`, `bay lid M3... front`, `bay lid M3... top`,
  `joint M3...` and `foot M3...`: the tool tests find them by those names.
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

LOOSE_FROM_X, LOOSE_X = 140.0, 200.0
TURNING = ("print_tilt_disc", "print_tilt_shaft","print_tilt_cap", "print_tilt_spacer", "print_tilt_pulley", "print_tilt_clamp_mount", "print_tilt_clamp_plate",
           "print_tilt_cable_clamp", "print_tilt_bracket_stop", "koop_tilt_turning", "koop_tilt_magnet", "ref_tilt_swing", "ref_tilt_hdmi_zone", "ref_tilt_bracket",
           "ref_tilt_camera", "ref_tilt_lens")
CLAMP = ("print_tilt_clamp_plate", "koop_tilt_turning_clamp", "ref_tilt_bracket")   # what goes a quarter turn round for A10
MOUNT = ("print_tilt_clamp_mount", "print_tilt_clamp_plate", "print_tilt_cable_clamp", "print_tilt_bracket_stop", "koop_tilt_turning")   # what must stay inside CLAMP_R_MAX
PAN_TURNING = ("print_pan_shaft", "print_pan_cap", "print_pan_spacer", "print_pan_stop_disc", "print_pan_pulley", "ref_pan_stop_at_limits")   # turn with the flange; so do bodies named `tie ...`
TILTS = (-90, -45, 45, 90)
TOOL_TILTS = (0, 12, -12, 90, -90)   # a screw under the mount is reached by turning the mount
LIDS = ("print_tilt_lid", "print_tilt_bay_lid")   # not on yet when a wire is laid
# pairs that are meant to touch or overlap, each named with its reason. A name ending in $ is that component alone, any other a prefix
EXPECTED = [("ref_tilt_belt", "print_tilt_pulley", "the belt lies on its pulley"), ("ref_tilt_belt", "koop_tilt_GT2_16T", "the belt lies on its pulley"),
            ("ref_tilt_belt", "ref_tilt_motor", "the belt's hull is drawn solid round the motor's pulley, where the shaft is"),
            ("ref_tilt_motor", "koop_tilt_GT2_16T", "the pulley on the motor's shaft"),
            ("ref_tilt_swing", "ref_tilt_", "references drawn through each other"),
            ("ref_tilt_swing", "print_tilt_bracket_stop", "the stop reaches under the bracket, which is in the swing"), ("ref_tilt_swing", "koop_tilt_turning_screws", "the stop's two screw heads"), ("ref_tilt_hdmi_zone", "ref_tilt_", "references drawn through each other"),
            ("ref_tilt_camera", "ref_tilt_", "references drawn through each other"), ("ref_tilt_lens", "ref_tilt_", "references drawn through each other"),
            ("ref_tilt_bracket", "koop_tilt_turning_clamp$", "the bracket's dovetail in the clamp's jaws"),
            ("koop_tilt_turning_clamp$", "koop_tilt_turning_clamp_screws", "the clamp's screws in its own threads"),
            ("ref_tilt_pairs", "ref_tilt_plug", "the last plug station is in the bay, where the pairs lie"),
            ("ref_tilt_pairs", "ref_tilt_wires", "the wires end at the pairs"),
            ("ref_tilt_wires", "ref_tilt_loop", "the loop is the same bundle, running on"),
            ("ref_tilt_plug", "ref_tilt_plug", "one plug, drawn at each station it passes")]
# how each printed part lies on the bed: which way is down. The builder fills this in; it is a statement, not a limit
BED = {"print_tilt_sole": "+z", "print_tilt_arm": "-z", "print_tilt_joint_pin_1": "-z", "print_tilt_joint_pin_2": "-z", "print_tilt_bay_lid": "-y",
       "print_tilt_lid": "+y", "print_tilt_sensor_seat": "+y", "print_tilt_sensor_shim": "+y",
       "print_tilt_belt_cover_1": "+y", "print_tilt_belt_cover_2": "+y", "print_tilt_shaft": "-y", "print_tilt_cap": "+y", "print_tilt_spacer": "+y", "print_tilt_pulley_120T": "+y",
       "print_tilt_pulley_100T": "+y", "print_tilt_clamp_mount": "-y", "print_tilt_clamp_plate": "-y", "print_tilt_cable_clamp": "-y", "print_tilt_bracket_stop": "-y",
       "print_tilt_fit_clamp": "-y", "print_tilt_stop_block_1": "+y", "print_tilt_stop_block_2": "+y"}
# smallest gaps that are a criterion: (a, b, at least, criterion)
GAPS = [("ref_tilt_swing", "print_tilt_sole", 3.0, "TLT-08"), ("ref_tilt_swing", "print_tilt_arm", 3.0, "TLT-08"), ("ref_tilt_swing", "print_tilt_bay_lid", 3.0, "TLT-08"),
        ("ref_tilt_swing", "print_tilt_belt_cover", 3.0, "TLT-08"),
        ("ref_tilt_swing", "print_tilt_stop_block", 3.0, "TLT-08"), ("ref_tilt_swing", "print_pan_cover", 3.0, "TLT-08"),
        ("ref_tilt_swing", "print_base_shell", 3.0, "TLT-08"), ("ref_tilt_swing", "koop_tilt_fixed", 3.0, "TLT-08: screw heads in the foot and the bay's lid"),
        ("ref_tilt_swing", "ref_tilt_wires", 3.0, "TLT-08: the wires that lie still"),
        ("print_tilt_sole", "print_pan_cover", 1.5, "TLT-01: the underside 3.6 mm above the flange is 1.5 mm above the pan cover"),
        ("koop_tilt_fixed", "print_pan_cover", 1.5, "O7: the joint's screw heads flush in the sole's underside"),
        ("ref_tilt_belt", "print_tilt_arm", 1.5, "TLT-11"), ("ref_tilt_belt", "print_tilt_belt_cover", 1.5, "TLT-11, TLT-31"),
        ("ref_tilt_belt", "koop_tilt_fixed", 1.5, "TLT-11: screw heads beside the belt"),
        ("print_tilt_pulley", "print_tilt_belt_cover", 1.5, "TLT-31"), ("print_tilt_pulley", "print_tilt_arm", 1.5, "TLT-31: pulley to the front wall and rim"),
        ("print_tilt_clamp_mount", "print_tilt_belt_cover", 1.5, "TLT-31: the mount over the cover"), ("print_tilt_clamp_mount", "print_tilt_arm", 1.5, "TLT-31: the finger over the stop rim"),
        ("print_tilt_clamp_mount", "print_tilt_stop_block", 1.5, "TLT-31: the mount's plate over the blocks"), ("print_tilt_clamp_mount", "koop_tilt_fixed", 1.5, "TLT-31: the mount over screw heads"),
        ("koop_tilt_GT2_16T", "print_tilt_arm", 1.5, "TLT-31: the motor's pulley in its hood"), ("koop_tilt_GT2_16T", "print_tilt_belt_cover", 1.5, "TLT-31"),
        ("ref_tilt_motor", "print_tilt_sole", 0.5, "TLT-40: the motor over the sole's pocket, at 7.5:1 as drawn; at the slot's lower end by tilt_geom"),
        ("print_tilt_shaft", "print_tilt_arm", 0.5, "shaft to the walls"), ("print_tilt_cap", "print_tilt_arm", 0.5, "cap in the well"),
        ("print_tilt_cap", "print_tilt_sensor_seat", 0.4, "cap to the sensor's seat"),
        ("koop_tilt_magnet", "koop_tilt_", 5.0, "TLT-19: steel near the magnet"), ("koop_tilt_magnet", "ref_tilt_motor", 5.0, "TLT-19: steel near the magnet"),
        ("ref_tilt_hdmi_zone", "print_tilt_", 0.0, "TLT-35"), ("ref_tilt_hdmi_zone", "koop_tilt_", 0.0, "TLT-35")]


# --- TLT-43, the fourth pass's form (written before the model exists; the builder runs it) ---
# Body names the builder must use: print_tilt_sole, print_tilt_arm, print_tilt_bay_door (fixed), print_tilt_disc (tilts), koop_tilt_* bought parts,
# ref_ references; tilt_geom.py must define FORM_XI (the arm's inner face from the pan axis) and FORM_HALF (45). Units: the API's cm, here mm.
R_BASE, EDGE_MAX = 82.5, 2.5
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
                for i in range(72):
                    ok, p = f.evaluator.getPointAtParameter(adsk.core.Point2D.create(rng.minPoint.x + (rng.maxPoint.x - rng.minPoint.x) * (i + 0.5) / 72, (rng.minPoint.y + rng.maxPoint.y) / 2))
                    if ok:
                        bins.add(int((math.degrees(math.atan2(p.y, p.x)) % 360) // 10))
    c.line(bool(rims) and all(abs(d - 165.0) <= 0.3 for d in rims) and len(bins) == 36,
           "TLT-43 b the sole's rim: %d cylinder faces about the pan axis, diameters %s (165 +- 0.3), %d of 36 ten-degree sectors covered" % (len(rims), sorted(set(round(d, 2) for d in rims)), len(bins)))
    if not cover:
        return c.line(False, "TLT-43 b no such body: print_pan_cover (the gap to the base cannot be measured)")
    tokens = {id_: k for k, bs in (("sole", sole), ("cover", cover)) for id_ in (b.entityToken for b in bs)}
    gaps = []
    for a in range(0, 360, 15):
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
    c.line(len(gaps) == 24 and max(gaps) - min(gaps) <= 0.2,
           "TLT-43 b the gap, sole's underside to the pan cover's top at r 78: %s mm over %d of 24 angles (spread at most 0.2)" % ("%.2f to %.2f" % (min(gaps), max(gaps)) if gaps else "none", len(gaps)))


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
        if width <= EDGE_MAX:
            return ("break", width, "fillet")
        return ("hole", r, "cylinder") if r <= 6.0 else ("other", r, "cylinder r %.1f" % r)
    if t == S.ConeSurfaceType and width <= EDGE_MAX:
        return ("break", width, "cone")
    if t == S.TorusSurfaceType and width <= EDGE_MAX:
        return ("break", width, "fillet")
    return ("other", width, str(t))


def tlt_43_c_three_kinds_of_face(c):
    """c. every outer face of sole and arm is a plane, the pan cylinder r 82.5, the tilt cylinder, or an edge break no wider than 2.5; all breaks one size within 0.1.
    Outer = in a non-void shell. The closest possible: a thin slanted plane counts as a break, a screw hole (cylinder r <= 6) is not judged here (d judges where holes may be)."""
    bodies = named(c, "print_tilt_sole") + named(c, "print_tilt_arm")
    if not bodies:
        return c.line(False, "TLT-43 c no such bodies: print_tilt_sole, print_tilt_arm")
    count, offenders, breaks = {}, [], []
    for b in bodies:
        for sh in b.shells:
            if sh.isVoid:
                continue
            for f in sh.faces:
                kind, size, text = face_kind(f, c.za)
                count[kind] = count.get(kind, 0) + 1
                if kind == "other":
                    offenders.append("%s: %s, %.0f mm2" % (b.name, text, f.area * 100))
                if kind == "break":
                    breaks.append(size)
    c.line(not offenders, "TLT-43 c outer faces %s; %d offenders%s" % (count, len(offenders), (": " + "; ".join(offenders[:12])) if offenders else ""))
    c.line(bool(breaks) and max(breaks) - min(breaks) <= 0.1,
           "TLT-43 c edge breaks: %d faces, width %s mm (one size within 0.1)" % (len(breaks), "%.2f to %.2f" % (min(breaks), max(breaks)) if breaks else "none"))


SHOWN = ("motor", "belt", "pulley", "gt2", "bearing", "stop", "wire")


def tlt_43_d_nothing_shows(c):
    """d. no bought motor, belt, pulley, bearing, stop or wire body (koop_tilt_ and ref_tilt_motor/belt, by name) outside the arm's envelope; the arm's back and its two flat sides
    have one outer loop each. The envelope is a box in x, z and the cylinder r 82.5 in y: by bounding box, exact for parts aligned to the axes, wider for others (so a pass is real)."""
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
            back = g.surfaceType == S.CylinderSurfaceType and abs(g.axis.z) > 0.9999 and abs(g.radius * 10 - R_BASE) < 0.05
            side = g.surfaceType == S.PlaneSurfaceType and abs(nrm.x) > 0.999 and abs(abs(f.pointOnFace.x) * 10 - half) < 0.05
            if (back or side) and f.loops.count != 1:
                bad.append("%s %s: %d loops, %.0f mm2" % (b.name, "back" if back else "side", f.loops.count, f.area * 100))
    c.line(bool(named(c, "print_tilt_arm")) and not bad, "TLT-43 d the arm's back and flat sides have no hole or pocket (one loop each)%s" % ((": " + "; ".join(bad[:10])) if bad else "" if named(c, "print_tilt_arm") else ": no such body print_tilt_arm"))


def tlt_43_e_three_bodies(c):
    """e. the non-tilting print_tilt_ bodies that show from outside, at most three. A face shows when a ray from a point on it, along its outward normal, meets no other face of the
    model's own bodies. The closest possible: one sample point per face (pointOnFace), so a face that is only partly covered counts by that point."""
    mine = {b.entityToken for n, b in c.inside}
    shown = {}
    for n, b in c.fixed_print:
        for sh in b.shells:
            if sh.isVoid:
                continue
            for f in sh.faces:
                p = f.pointOnFace
                ok, nrm = f.evaluator.getNormalAtPoint(p)
                o = adsk.core.Point3D.create(p.x + nrm.x * 0.02, p.y + nrm.y * 0.02, p.z + nrm.z * 0.02)
                hits = c.root.findBRepUsingRay(o, adsk.core.Vector3D.create(nrm.x, nrm.y, nrm.z), adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False)
                if not any(hits.item(i).body.entityToken in mine for i in range(hits.count)):
                    shown.setdefault(n, 0)
                    shown[n] += 1
    c.line(0 < len(shown) <= 3, "TLT-43 e %d non-tilting printed bodies show from outside (at most 3): %s" % (len(shown), ", ".join("%s (%d faces)" % kv for kv in sorted(shown.items())) or "none found"))


FORM_CHECKS = (tlt_43_a_nothing_overhangs, tlt_43_b_sole_disc, tlt_43_c_three_kinds_of_face, tlt_43_d_nothing_shows, tlt_43_e_three_bodies)


def check():
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    tl = d.timeline
    bad = [tl.item(i).name for i in range(tl.count) if tl.item(i).healthState in (adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState, adsk.fusion.FeatureHealthStates.WarningFeatureHealthState)]
    print("document:", app.activeDocument.name, "| timeline:", tl.count, "items, errors or warnings:", bad)
    z0 = d.userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE    # the flange's face, mm
    za = z0 + tg.H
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
    loops = [(n, b) for n, b in inside if n.startswith("ref_tilt_loop")]
    inside = [t for t in inside if not t[0].startswith("ref_tilt_loop")]
    tilt = [(n, b) for n, b in inside if "_tilt_" in n]
    turning = [(n, b) for n, b in tilt if n.startswith(TURNING)]
    fixed = [(n, b) for n, b in inside if not n.startswith(TURNING)]
    fixed_print = [(n, b) for n, b in tilt if n.startswith("print_tilt_") and not n.startswith(TURNING)]
    below = [(n, b) for n, b in inside if "_tilt_" not in n]                   # the base and the pan stage
    pan_turns = lambda n, b: n.startswith(PAN_TURNING) or b.name.startswith("tie ")

    def verts(bodies):
        for n, b in bodies:
            for v in b.vertices:
                p = v.geometry
                yield n, p.x * 10, p.y * 10, p.z * 10

    def line(ok, text):
        print(("ok   " if ok else "FAIL ") + text)

    # --- TLT-06, TLT-07, TLT-08, TLT-37: the envelope, from the bodies' vertices and from tilt_geom ---
    shaft = [b for n, b in tilt if n.startswith("print_tilt_shaft")]
    if shaft:
        bb = shaft[0].boundingBox
        line(abs((bb.minPoint.z + bb.maxPoint.z) * 5 - za) < 0.05 and abs(bb.minPoint.x + bb.maxPoint.x) * 5 < 0.05,
             "TLT-06 tilt axis %.1f mm above the flange (at most 125), %.2f mm east of the pan axis" % ((bb.minPoint.z + bb.maxPoint.z) * 5 - z0, (bb.minPoint.x + bb.maxPoint.x) * 5))
    r, who = max((math.hypot(x, y), n) for n, x, y, z in verts(fixed_print))
    line(r <= tg.ARM_R_MAX + 0.05, "TLT-07 fixed printed parts reach %.1f mm from the pan axis (%s), at most %.0f" % (r, who, tg.ARM_R_MAX))
    low = [(math.hypot(x, y), n) for n, x, y, z in verts(fixed_print) if z - z0 < tg.FOOT_Z]
    line(max(low)[0] <= tg.FOOT_R_MAX + 0.05, "TLT-07 the foot, below %.0f mm: %.1f mm from the pan axis (%s), at most %.1f" % (tg.FOOT_Z, *max(low), tg.FOOT_R_MAX))
    f = tg.figures()
    line(f["com_off_pan"][0] <= tg.COM_MAX[0] and f["com_off_pan"][1] <= tg.COM_MAX[1],
         "TLT-07 camera's centre off the pan axis %.1f / %.1f mm for 125 / 150 mm wide (at most %.0f / %.0f), by tilt_geom, with the bracket as assumed there" % (*f["com_off_pan"], *tg.COM_MAX))
    r, who = max((math.hypot(x, z - za), n) for n, x, y, z in verts([t for t in turning if t[0].startswith(MOUNT)]))
    line(r <= tg.CLAMP_R_MAX + 0.05, "TLT-08 mount, clamp plate, clamp and knob reach %.1f mm from the tilt axis (%s), at most %.0f; the same a quarter turn round" % (r, who, tg.CLAMP_R_MAX))
    for name in tg.SETUPS:
        line(f[name][1] >= 6.0, "TLT-11 %s: %.2f teeth in mesh without idlers (at least 6), by tilt_geom" % (name, f[name][1]))
    for name, j in tg.box_j().items():
        line(j >= tg.J_MIN, "TLT-37 box %s: torsion constant %.0f mm4 (at least %.0f), by tilt_geom" % (name, j, tg.J_MIN))
    line(tg.closed()[1] >= tg.CLOSED_MIN, "TLT-37 box closed over %.1f %% of the height between sole and bearings, every opening counted that is not closed by material printed with the box (at least %.0f), by tilt_geom" % (100 * tg.closed()[1], 100 * tg.CLOSED_MIN))
    lw = [[tg.length(c) for c in tg.loops(up)] for up in (True, False)]
    for i, what in enumerate(("16 wires (TLT-25)", "camera's cables (TLT-36)")):
        a, b = lw[0][i], lw[1][i]
        line(abs(a - b) <= 0.1 * min(a, b), "%s: the loop at +90 degrees is %.0f mm and at -90 degrees %.0f mm of the same cable (within 10 %%), by tilt_geom.loops(), from which the model's loops are drawn" % (what, a, b))
    line(f["clamp_port"][0] <= tg.PORT_MAX, "TLT-36 the mount's cable clamp is %.0f / %.0f mm from the port side of a camera 125 / 150 mm wide (at most %.0f), by tilt_geom" % (*f["clamp_port"], tg.PORT_MAX))

    # --- TLT-43 a to e: the fourth pass's form, on print_tilt_sole, _arm, _bay_door (fixed) and _disc (tilting) ---
    ctx = types.SimpleNamespace(fixed_print=fixed_print, inside=inside, root=root, z0=z0, za=za, line=line)
    for fn in FORM_CHECKS:
        try:
            fn(ctx)
        except Exception as e:    # written without a run in Fusion: say which check broke rather than stop
            line(False, f"TLT-43 {fn.__name__[7]} {fn.__name__} raised {e!r}")

    # --- interference at tilt 0 ---
    def why(a, b):
        is_ = lambda n, x: n.split("/")[0] == x[:-1] if x.endswith("$") else n.startswith(x)
        w = [t for x, y, t in EXPECTED if (is_(a, x) and is_(b, y)) or (is_(a, y) and is_(b, x))]
        return w[0] if w else ""

    col = adsk.core.ObjectCollection.create()
    for n, b in inside + loops:
        col.add(b)
    seen = {}
    for res in d.analyzeInterference(d.createInterferenceInput(col)):
        a, b = [(top(e.assemblyContext) if e.assemblyContext else e.parentComponent.name) for e in (res.entityOne, res.entityTwo)]
        key = tuple(sorted((a, b)))
        if not any("_tilt_" in k for k in key):
            continue    # the base and pan stage among themselves: check_pan.py
        lp = [k.startswith("ref_tilt_loop") for k in key]
        if all(lp) or (any(lp) and key[1 - lp.index(True)].startswith(TURNING)):
            continue    # the loops are drawn for +-90 degrees: against the turning parts they are tested there
        seen.setdefault((key, why(*key)), []).append(round(res.interferenceBody.volume * 1000, 1))
    for (key, w), items in sorted(seen.items()):
        if w:
            print(f"expected {key[0]} <> {key[1]}: {len(items)} ({w})")
        else:
            line(False, f"TLT-33 CLASH at tilt 0: {key[0]} <> {key[1]}: {len(items)} pairs, {sum(items):.1f} mm3")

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
    quarter = tilt_m(-90)                                   # the knob goes to the top, away from the cable clamp
    still = [(n, b) for n, b in fixed if n.startswith(("print_tilt_", "koop_tilt_", "ref_tilt_motor", "ref_tilt_belt", "ref_tilt_wires", "print_pan_", "koop_pan_", "print_base_shell"))]
    refs_skip = lambda a, b: a.startswith("ref_") and b.startswith("ref_") and not (b.startswith("ref_tilt_wires") and not a.startswith("ref_tilt_swing"))
    live = [t for t in turning if not t[0].startswith("ref_tilt_hdmi_zone")]
    clamp = [t for t in live if t[0].startswith(CLAMP)]
    rest = [t for t in live if not t[0].startswith(CLAMP)]
    # the printed stop under the bracket is for the jaws upright only (TLT-23): it is off when the clamp is a quarter turn round
    rest_q = [t for t in rest if not t[0].startswith("print_tilt_bracket_stop") and "bracket stop" not in t[1].name]

    def tube(name, pts, dia, shift=(0.0, 0.0, 0.0)):
        """A cable from point to point (mm, z above the flange), as loose bodies."""
        q = [P3.create((x + shift[0]) / 10, (y + shift[1]) / 10, (z0 + z + shift[2]) / 10) for x, y, z in pts]
        return [(name, tb.createSphere(c, dia / 20)) for c in q] + [(name, tb.createCylinderOrCone(a, dia / 20, b, dia / 20)) for a, b in zip(q, q[1:])]

    flip = lambda pts: [(-x, y, z) for x, y, z in pts]

    # TLT-33 and A10: the mount with the clamp as drawn, and with clamp plate, clamp and bracket a quarter turn round
    h = hits(moved(clamp, quarter), [t for t in rest_q if not t[0].startswith("ref_")], refs_skip)
    line(not h, "TLT-38 clamp plate and clamp a quarter turn round on the mount (A10): %s" % say(h))
    for ang in TILTS:
        h = hits(moved(live, tilt_m(ang)), still, refs_skip)
        line(not h, "TLT-33 tilt %+d degrees, clamp as drawn: %s" % (ang, say(h)))
    for ang in (0,) + TILTS:
        h = hits(moved(clamp, quarter, tilt_m(ang)), still, refs_skip)
        line(not h, "TLT-33 tilt %+d degrees, clamp a quarter turn round: %s" % (ang, say(h)))

    # TLT-25, TLT-36: the loops as they lie at +-90 degrees, against what stands still and what has turned there, both clamp positions
    attached = ("print_tilt_clamp_mount", "print_tilt_cable_clamp", "koop_tilt_turning_screws", "ref_tilt_")
    for name, ang in (("ref_tilt_loop_up", 90), ("ref_tilt_loop_down", -90)):
        mine = [t for t in loops if t[0] == name]
        there = moved([t for t in live if not t[0].startswith(attached)], tilt_m(ang)) + moved(clamp, quarter, tilt_m(ang))
        h = hits(mine, [t for t in still if not t[0].startswith("ref_")] + [t for t in there if not t[0].startswith("ref_")])
        line(bool(mine) and not h, "TLT-25, TLT-36 loops at tilt %+d degrees (%d bodies) against sole, arm, covers, clamp and clamp plate in both positions: %s" % (ang, len(mine), say(h)))

    # TLT-24: a lens of 90 mm beside the mount, the clamp in both positions; at every tilt angle it is in `live` above
    lens = [t for t in live if t[0].startswith("ref_tilt_lens")]
    for label, there in (("clamp as drawn", live), ("clamp a quarter turn round", rest_q + moved(clamp, quarter))):
        h = hits(lens, [t for t in there if not t[0].startswith(("ref_tilt_lens", "ref_tilt_swing", "ref_tilt_camera"))])
        line(bool(lens) and not h, "TLT-24 a lens of %.0f mm, %.0f to %.0f mm ahead of the tilt axis, its side flush with the camera's near side, against mount, clamp, bracket and stop, %s: %s" % (*tg.LENS, label, say(h)))

    # TLT-39: a plug with the wires of five cables beside it, at each station from the pan bore to the bay
    plug = [t for t in inside if t[0].startswith("ref_tilt_plug")]
    h = hits(plug, [t for t in inside if not t[0].startswith("ref_")])
    line(bool(plug) and not h, "TLT-39 a plug %.1f x %.2f x %.1f mm with %.1f x %.2f mm of wires beside it, at %d stations from the pan bore to the bay: %s" % (*tg.PLUG, *tg.WIRES, len(plug), say(h)))
    pairs = [t for t in inside if t[0].startswith("ref_tilt_pairs")]
    line(sum(1 for _ in pairs) >= 6, "TLT-04 %d mated pairs of %.0f x %.0f x %.0f mm drawn in the bay (at least 6); a clash with the bay shows above" % (len(pairs), *tg.PAIR))

    # TLT-42 (second review K1): each wire that lies still, brought in the way its step says, with the parts that are there at that step
    runs = [t for t in inside if t[0].startswith("ref_tilt_wires")]
    for name, dia, step, present, legs in tg.WIRE_RUNS:
        there = [(n, b) for n, b in inside if n.startswith(present) and not n.startswith(LIDS)]
        hh = []
        for a, b, way in legs:
            for k in (1, 2, 3, 4):
                sw = tube(name, [a, b], dia, tuple(w * k * dia for w in way))
                hh += [n + "/" + bb.name for _, t in sw for n, bb in there if overlap(t, bb) > 0.01]
        body = [t for t in runs if t[1].name.startswith(name)]
        line(bool(body) and not hh, "TLT-42 wires `%s`, %.1f mm, laid at %s: each leg brought in along its way, %d mm clear of the %d bodies that are there: %s" % (name, dia, step, 4 * dia, len(there), "free" if not hh else sorted(set(hh))))

    # TLT-11, TLT-33: each set-up in place, and the motor at both ends of its slot
    def named(comp, text):
        return [(n, b) for n, b in inside + hidden if n.startswith(comp) and text in b.name]

    drive = ("ref_tilt_motor", "ref_tilt_belt", "print_tilt_pulley", "koop_tilt_GT2_16T")
    around = [(n, b) for n, b in inside if not n.startswith(drive) and not n.startswith("ref_") and not b.name.startswith("motor M3")]
    back = M3.create()
    back.translation = V3.create(-LOOSE_X / 10, 0, 0)
    p100 = moved([t for t in loose if t[0].startswith("print_tilt_pulley_100T")], back)
    p120 = [t for t in inside if t[0].startswith("print_tilt_pulley_120T")]
    mm = app.measureManager
    stands = [t for t in below if not pan_turns(*t)]
    for name, pulley in (("7.5:1", p120), ("6.25:1", p100)):
        belt, motor = named("ref_tilt_belt", "belt " + name), named("ref_tilt_motor", "tilt motor " + name)
        h = hits(pulley + belt + motor, around + runs)
        gaps = sorted((mm.measureMinimumDistance(b, fb).value * 10, fn) for _, b in belt for fn, fb in around if fn.startswith(("print_tilt_arm", "print_tilt_belt_cover", "koop_tilt_fixed")))
        ok = bool(pulley and belt and motor) and not h and bool(gaps) and gaps[0][0] >= 1.5 - 1e-6
        line(ok, "TLT-11, TLT-33 set-up %s in place (pulley, belt, motor: %d bodies): %s; belt to the nearest fixed part %s" % (name, len(pulley + belt + motor), say(h), "%.2f mm (%s), at least 1.5" % gaps[0] if gaps else "not measured"))
        # TLT-33 (second review B13): the corners of tilt x pan for this set-up, the whole tilt stage against what stands still below it
        body = [t for t in tilt if not t[0].startswith(TURNING) and not t[0].startswith(drive) and not t[0].startswith(("ref_tilt_plug", "ref_tilt_pairs"))] + pulley + belt + motor
        for ta in (-90, 90):
            for pa in (tg.PAN_ANGLES[0], tg.PAN_ANGLES[-1]):
                h = hits(moved(moved([t for t in live if not t[0].startswith("print_tilt_pulley")], tilt_m(ta)) + body, rot(pa, (0, 0, 1))), stands, lambda a, b: a.startswith("ref_") and b.startswith("ref_"))
                line(not h, "TLT-33 set-up %s, tilt %+d, pan %+d degrees, against %d bodies of base and pan stage: %s" % (name, ta, pa, len(stands), say(h)))
    for end in ("slot upper end", "slot lower end"):
        motor = named("ref_tilt_motor", "tilt motor " + end)
        h = hits(motor, around + runs)
        line(bool(motor) and not h, "TLT-10, TLT-33 motor at the %s: %s" % (end, say(h)))

    # TLT-33, TLT-35: pan -170, 0 and +170, and the other hand (the yoke half a turn on the flange), tilt stage against base and pan stage
    whole = [t for t in tilt if not t[0].startswith(("ref_tilt_hdmi_zone", "ref_tilt_plug", "ref_tilt_pairs"))]
    for label, ang, others in [("pan %+d" % a, a, stands) for a in tg.PAN_ANGLES if a] + [("the other hand, pan 0", 180, below)] + [("the other hand, pan %+d" % a, a + 180, stands) for a in tg.PAN_ANGLES if a]:
        h = hits(moved(whole, rot(ang, (0, 0, 1))), others, lambda a, b: a.startswith("ref_") and b.startswith("ref_"))
        line(not h, "TLT-33 %s degrees, tilt 0, against %d bodies of base and pan stage: %s" % (label, len(others), say(h)))
    h = hits(moved([t for t in plug], rot(180, (0, 0, 1))), [t for t in below if not t[0].startswith("ref_")])
    line(not h, "TLT-35, TLT-39 the other hand: the plug's stations against the pan stage (a tie screw's pit under the channel shows here): %s" % say(h))

    # --- tools: a cylinder where the key or the hand is, which must hit nothing. Bracket and camera out of the clamp ---
    def rod(p, q, dia):
        return tb.createCylinderOrCone(P3.create(p[0] / 10, p[1] / 10, (z0 + p[2]) / 10), dia / 20, P3.create(q[0] / 10, q[1] / 10, (z0 + q[2]) / 10), dia / 20)

    def blocked(t, bodies):
        return sorted(set((n if "/" in n else n + "/" + b.name)[:70] for n, b in bodies if overlap(t, b) > 0.01))

    solid = [t for t in still if not t[0].startswith("ref_")]
    hard = lambda ts: [t for t in ts if not t[0].startswith("ref_")]
    hands = {"clamp as drawn": moved(hard(live), tilt_m(tg.TOOL_TILT)),
             "clamp a quarter turn round": moved(hard(rest_q), tilt_m(tg.TOOL_TILT)) + moved(hard(clamp), quarter, tilt_m(tg.TOOL_TILT))}
    for label, there in hands.items():
        # TLT-02: the six foot screws, from above through the assembled yoke: a 2.5 mm key (DIN 912), a tool of 4 x 55 mm. The bay's lid is off
        hh = []
        for a in tg.YOKE_ANGLES:
            x, y = tg.YOKE_R * math.cos(math.radians(a)), tg.YOKE_R * math.sin(math.radians(a))
            hh += ["screw at %d: %s" % (a, b) for b in blocked(rod((x, y, tg.FOOT_HEAD + 3.0), (x, y, tg.FOOT_HEAD + 58.0), 4.0), [t for t in solid if not t[0].startswith("print_tilt_bay_lid") and "bay lid" not in t[1].name] + there)]
        line(not hh, "TLT-02 a 2.5 mm key, 4 x 55 mm, from above to the six foot screws through the assembled yoke, the bay's lid off, mount at tilt %+d, %s: %s" % (tg.TOOL_TILT, label, "free" if not hh else hh))
        # TLT-10: the four motor screws, belt and cover on: a straight 2 mm key from the camera's side, a tool of 4 x 60 mm, wherever they are tightened:
        # with the belt on and tensioned, from each set-up's own centre distance to the end of its travel
        head = tg.y_of(tg.MOTOR_FACE + tg.MOTOR_WALL + 1.65)
        for c in f["tighten"]:
            hh = []
            for sx in (-tg.MOTOR_SCREW_X, tg.MOTOR_SCREW_X):
                for what, sz in (("upper", tg.MOTOR_SCREW_X), ("lower", -tg.MOTOR_SCREW_X)):
                    t = rod((sx, head, tg.H - c + sz), (sx, head - 60.0, tg.H - c + sz), 4.0)
                    hh += ["%s screw at x %+.1f: %s" % (what, sx, b) for b in blocked(t, [s for s in solid if not s[1].name.startswith("motor M3")] + there)]
            line(not hh, "TLT-10 motor %.2f mm below the tilt axis: a straight 2 mm key, 4 x 60 mm, to its four screws with belt, cover and the bay's lid on, %s: %s" % (c, label, "free" if not hh else hh))

    # TLT-38, TLT-23: the clamp plate's four screws from the camera's side, and a hand round the clamp's knob: both positions, and the camera
    # facing the other way (second review B6, B10). The hand is a whole ball of 36 mm round the knob; only the knob and the clamp's own body,
    # which it is screwed into, are left out. Bracket and camera are in the clamp
    half_turn = tilt_m(180)
    camera = [t for t in turning if t[0].startswith(("ref_tilt_camera", "ref_tilt_bracket"))]
    for label, ms, others in (("clamp as drawn", (tilt_m(tg.TOOL_TILT),), rest), ("clamp a quarter turn round", (quarter, tilt_m(tg.TOOL_TILT)), rest_q),
                              ("camera facing the other way: clamp half a turn round", (half_turn, tilt_m(tg.TOOL_TILT)), rest)):
        cl = [t for t in clamp if not t[0].startswith("ref_")]
        there = moved(hard(others), tilt_m(tg.TOOL_TILT)) + moved(cl, *ms)
        hh = []
        for sx in (-tg.PLATE_SCREW, tg.PLATE_SCREW):
            for sv in (-tg.PLATE_SCREW, tg.PLATE_SCREW):
                y = tg.y_of(tg.CLAMP_SEAT + 1.65)
                hh += ["screw at %+.1f, %+.1f: %s" % (sx, sv, b) for b in blocked(rod((sx, y, tg.H + sv), (sx, y - 60.0, tg.H + sv), 4.0), solid + [t for t in there if "clamp plate M3" not in t[0]])]
        line(not hh, "TLT-38 a 2 mm key, 4 x 60 mm, from the camera's side to the clamp plate's four screws, %s: %s" % (label, "free" if not hh else hh))
        knob = moved([(n, b) for n, b in clamp if "knob" in b.name], *ms)
        hh = []
        for n, k in knob:
            bb = k.boundingBox
            grip = tb.createSphere(P3.create((bb.minPoint.x + bb.maxPoint.x) / 2, (bb.minPoint.y + bb.maxPoint.y) / 2, (bb.minPoint.z + bb.maxPoint.z) / 2), 1.8)
            for nn, b in solid + there + camera:
                v = overlap(grip, b)
                if v > 0.01 and "knob" not in nn + b.name and "clamp SmallRig" not in nn + b.name:
                    hh.append("%s %.0f mm3" % ((nn if "/" in nn else nn + "/" + b.name)[:50], v))
        line(bool(knob) and not hh, "TLT-23 fingers round the clamp's knob: a whole ball of 36 mm, bracket and camera in the clamp, mount at tilt %+d, %s: %s" % (tg.TOOL_TILT, label, "free" if not hh else sorted(set(hh))))

    # TLT-35, TLT-25, TLT-36 (second review B10): the camera facing the other way on the same yoke. The clamp is half a turn round, so its knob is on
    # the other side; the lens, the 16 wires' run up the arm and both loops are mirrored; mount, bracket and what stands still are as they are
    other = moved([t for t in clamp if not t[0].startswith("ref_tilt_bracket")], half_turn) + [t for t in rest if not t[0].startswith(("ref_tilt_lens", "ref_tilt_camera"))] + [t for t in clamp if t[0].startswith("ref_tilt_bracket")]
    d90, x0, x1 = tg.LENS
    ly = tg.CAMERA_Y - d90 / 2
    lens2 = [("ref_tilt_lens", tb.createCylinderOrCone(P3.create(x0 / 10, ly / 10, za / 10), d90 / 20, P3.create(x1 / 10, ly / 10, za / 10), d90 / 20))]
    run16 = [r for r in tg.WIRE_RUNS if r[0] == "16 wires"][0]
    run2 = [t for a, b, way in run16[4] for t in tube("ref_tilt_wires (16 wires, mirrored)", flip([a, b]), run16[1])]
    h = hits(run2, [t for t in inside if not t[0].startswith("ref_tilt_") or (t[0].startswith("ref_tilt_wires") and not t[1].name.startswith("16 wires")) or t[0].startswith(("ref_tilt_motor", "ref_tilt_belt"))])
    line(not h, "TLT-25 the other way: the 16 wires' run mirrored to the east side of the arm, beside the sensor's wires: %s" % say(h))
    h = hits(lens2, hard(other) + [t for t in other if t[0].startswith("ref_tilt_bracket")])
    line(not h, "TLT-24 the other way: the lens against mount, clamp, bracket and stop: %s" % say(h))
    for ang in (0,) + TILTS:
        h = hits(moved(other + lens2, tilt_m(ang)), still + run2, refs_skip)
        line(not h, "TLT-33 the other way, tilt %+d degrees: %s" % (ang, say(h)))
    for up, ang in ((True, 90), (False, -90)):
        w, c = tg.loops(up)
        mine = tube("ref_tilt_loop (16 wires, mirrored)", flip(w), 6.0) + tube("ref_tilt_loop (camera's cables, mirrored)", flip(c), tg.CABLE_D[1])
        there = moved([t for t in other if not t[0].startswith(attached)], tilt_m(ang))
        h = hits(mine, hard(still) + hard(there))
        line(not h, "TLT-25, TLT-36 the other way: mirrored loops at tilt %+d degrees against sole, arm, covers, clamp and clamp plate: %s" % (ang, say(h)))

    # TLT-42 (second review B7, S6): every screw that comes out with the head assembled, reached with the parts that are there, the wires and both
    # loops included; the mount may be turned to one of TOOL_TILTS. Then the part itself, drawn out along its way
    fixed_screws = lambda text: [(n, b) for n, b in inside if n == "koop_tilt_fixed" and b.name.startswith(text)]

    def key(b, way, length=60.0, dia=4.0):
        lo, hi = b.boundingBox.minPoint.asArray(), b.boundingBox.maxPoint.asArray()
        p = [(a + c) / 2 for a, c in zip(lo, hi)]
        i = [abs(w) for w in way].index(1)
        p[i] = (hi[i] if way[i] > 0 else lo[i]) + way[i] * 0.005
        q = list(p)
        q[i] += way[i] * length / 10
        return tb.createCylinderOrCone(P3.create(*p), dia / 20, P3.create(*q), dia / 20)

    def reach(what, crit, screws, way, base, turn=TOOL_TILTS, tool="a 2 mm key, 4 x 60 mm"):
        worst, bad = set(), []
        for n, b in screws:
            t, free = key(b, way), None
            for a in turn:
                soft = [s for s in loops if a is not None and abs(a) == 90 and s[0] == ("ref_tilt_loop_up" if a > 0 else "ref_tilt_loop_down")]   # a loop's shape is known at the ends of travel only
                hh = blocked(t, [s for s in base if s[1] != b] + soft + (moved(hard(live), tilt_m(a)) if a is not None else []))
                if not hh:
                    free = a
                    break
            (worst.add(free) if free is not None or None in turn else bad.append("%s: %s" % (b.name, hh)))
        line(bool(screws) and not bad, "%s %s: %s to its %d screws, the wires in place, and the loop at +-90 degrees: %s" % (crit, what, tool, len(screws), ("free with the mount at tilt " + ", ".join("%+d" % a for a in sorted(w for w in worst if w is not None)) if worst - {None} else "free") if not bad else bad))

    def slides(what, crit, part, way, base, far=48.0, turn=(0,)):
        mine = [t for t in inside if t[0].startswith(part)]
        for a in turn:
            hh, there = [], [s for s in base if not s[0].startswith(part)] + moved(hard(live), tilt_m(a))
            for k in range(1, 7):
                m = M3.create()
                m.translation = V3.create(*[w * k * far / 60 for w in way])
                hh += [o for _, c in moved(mine, m) for o in blocked(c, there)]
            if not hh:
                break
        line(bool(mine) and not hh, "%s %s drawn out %.0f mm along (%+d, %+d, %+d) with its screws out and the mount on, at tilt %+d; wires and loops are pushed aside by hand and not counted: %s" % (crit, what, far, *way, a, "free" if not hh else sorted(set(hh))))

    wired = solid + runs
    reach("belt cover", "TLT-31, TLT-42", fixed_screws("cover M3"), (0, -1, 0), wired)
    unscrewed = lambda text: [t for t in solid if not t[1].name.startswith(text)]
    slides("belt cover, east half", "TLT-31, TLT-42", "print_tilt_belt_cover_1", (1, 0, 0), unscrewed("cover M3"))
    slides("belt cover, west half", "TLT-31, TLT-42", "print_tilt_belt_cover_2", (-1, 0, 0), unscrewed("cover M3"))
    reach("stop blocks", "TLT-08, TLT-42", fixed_screws("stop M3"), (0, -1, 0), wired, tool="a 2.5 mm key, 4 x 60 mm")
    slides("stop block 1", "TLT-08, TLT-42", "print_tilt_stop_block_1", (1, 0, 0), unscrewed("stop M3"), 30.0)
    slides("stop block 2", "TLT-08, TLT-42", "print_tilt_stop_block_2", (-1, 0, 0), unscrewed("stop M3"), 30.0)
    reach("bay lid, front", "TLT-04, TLT-42", [t for t in fixed_screws("bay lid M3") if "front" in t[1].name], (0, -1, 0), wired)
    reach("bay lid, top", "TLT-04, TLT-42", [t for t in fixed_screws("bay lid M3") if "top" in t[1].name], (0, 0, 1), wired)
    slides("bay lid", "TLT-04, TLT-42", "print_tilt_bay_lid", (0, -1, 0), unscrewed("bay lid M3"), 24.0, (0, 90, -90))
    # O7: the joint's eight screws from below, before the yoke is on the flange: sole, arm, motor and its wires are there
    yoke = [t for t in inside if t[0].startswith(("print_tilt_sole", "print_tilt_arm", "print_tilt_joint_pin", "koop_tilt_fixed", "ref_tilt_motor")) or t[1].name.startswith("motor")]
    reach("joint of sole and arm, from below, before the yoke is on the flange", "O7, TLT-42", fixed_screws("joint M3"), (0, 0, -1), yoke, turn=(None,))

    # --- gaps at tilt 0 ---
    for pa, pb, least, what in GAPS:
        rows = sorted((mm.measureMinimumDistance(a, b).value * 10, na, a.name, nb, b.name) for na, a in inside for nb, b in inside if na.startswith(pa) and nb.startswith(pb) and na != nb and a != b)
        if rows:
            v, na, an, nb, bn = rows[0]
            line(v >= least - 1e-6, f"gap {pa} to {pb}: {v:.2f} mm, at least {least} ({what}); nearest {na}/{an} to {nb}/{bn}")
        else:
            line(False, f"gap {pa} to {pb}: no such bodies ({what})")

    # --- TLT-03: a pan angle for each key hole, both hands. The yoke turns, the holes stay; a key is a column of Ø8, 60 mm tall ---
    blocked_at = set()
    for a in range(0, 360, 5):
        x, y = tg.KEY_R * math.cos(math.radians(a)) / 10, tg.KEY_R * math.sin(math.radians(a)) / 10
        key = tb.createCylinderOrCone(P3.create(x, y, (z0 + tg.PAN_COVER_TOP) / 10), 0.4, P3.create(x, y, (z0 + tg.PAN_COVER_TOP + 60) / 10), 0.4)
        if any(overlap(key, b) > 0.01 for n, b in tilt if not n.startswith("ref_")):
            blocked_at.add(a)
    print("key columns blocked by the yoke at tilt 0, degrees in the yoke's frame:", sorted(blocked_at))
    for hand, turn in (("this hand", 0), ("the other hand", 180)):
        for hole in tg.KEY_HOLES:
            pans = [p for p in range(-170, 171, 5) if (hole - p - turn) % 360 not in blocked_at]
            best = min(pans, key=abs) if pans else None
            line(best is not None, "TLT-03 %s, key hole at %d degrees: free at pan %s" % (hand, hole, best))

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
        line(size[2] <= 180.0, f"TLT-28 print {n}: box {size[0]:.0f} x {size[1]:.0f} x {size[2]:.0f} mm, bed side {how}: {len(down)} faces look down, {area:.0f} mm2 in all; the largest: (height above bed, mm2, box) {sorted(set(down), key=lambda t: -t[1])[:8]}")
