"""Checks the tilt stage on the pan stage and base in the active Fusion design (specs/modules/tilt.md, TLT-33).
Run inside Fusion: exec this file with HERE set to its folder, then call check(). Prints one line per finding,
`ok` or `FAIL` with the criterion's id; changes nothing. The pan stage's own check is check_pan.py.

What it expects of the model (build_tilt.py):
- printed parts print_tilt_*, bought parts koop_tilt_*, references ref_tilt_*; loose copies beyond x = 140 mm;
- everything that turns with the camera has a name starting with one of TURNING, drawn at tilt 0;
- ref_tilt_swing: the cylinder of TLT-08; ref_tilt_belt: the belt's widest path; ref_tilt_hdmi_zone: the free
  space of TLT-35 beside a camera of 125 mm; koop_tilt_magnet: the magnet alone.
"""
import math
import os
import sys

import adsk.core
import adsk.fusion

sys.path.insert(0, HERE)  # noqa: F821 (set by the caller)
import importlib  # noqa: E402
import tilt_geom as tg  # noqa: E402

tg = importlib.reload(tg)   # Fusion keeps modules between runs: read the numbers as they are now

LOOSE_FROM_X = 140.0
TURNING = ("print_tilt_shaft", "print_tilt_cap", "print_tilt_spacer", "print_tilt_pulley", "print_tilt_upright", "print_tilt_shelf",
           "print_tilt_plate", "print_tilt_camera_stop", "koop_tilt_turning", "koop_tilt_magnet", "ref_tilt_swing", "ref_tilt_hdmi_zone")
CRADLE = ("print_tilt_upright", "print_tilt_shelf", "print_tilt_plate", "print_tilt_camera_stop")
# pairs that are meant to touch or overlap, with the reason
EXPECTED = [("ref_tilt_belt", "print_tilt_pulley", "the belt lies on its pulley"), ("ref_tilt_belt", "koop_tilt_GT2_16T", "the belt lies on its pulley"),
            ("ref_tilt_swing", "print_tilt_shelf", "the cradle is inside the camera's swing"), ("ref_tilt_swing", "print_tilt_plate", "the cradle is inside the camera's swing"),
            ("ref_tilt_swing", "print_tilt_camera_stop", "the cradle is inside the camera's swing"), ("ref_tilt_swing", "koop_tilt_turning", "the camera screw"),
            ("ref_tilt_", "ref_tilt_", "references drawn through each other"), ("koop_tilt_", "koop_tilt_", "screws in their inserts and nuts"),
            ("koop_tilt_", "koop_pan_", "the yoke's screws in the flange's inserts")]
# how each printed part lies on the bed: which way is down. The builder fills this in; it is a statement, not a limit
BED = {"print_tilt_yoke": "+y", "print_tilt_bay_lid": "+y", "print_tilt_lid": "+y", "print_tilt_sensor_seat": "+y", "print_tilt_belt_cover": "+y",
       "print_tilt_shaft": "-y", "print_tilt_cap": "-y", "print_tilt_spacer": "+y", "print_tilt_pulley_120T": "+y", "print_tilt_pulley_100T": "+y",
       "print_tilt_upright": "-y", "print_tilt_shelf": "-x", "print_tilt_shelf_clamp": "-y", "print_tilt_plate": "+z", "print_tilt_camera_stop": "-z",
       "print_tilt_stop_block_1": "+y", "print_tilt_stop_block_2": "+y"}
# smallest gaps that are a criterion: (a, b, at least, criterion)
GAPS = [("ref_tilt_swing", "print_tilt_yoke", 3.0, "TLT-08"), ("ref_tilt_swing", "print_tilt_belt_cover", 3.0, "TLT-08"),
        ("ref_tilt_swing", "print_tilt_stop_block", 3.0, "TLT-08"), ("ref_tilt_swing", "print_pan_cover", 3.0, "TLT-08"),
        ("ref_tilt_swing", "print_base_shell", 3.0, "TLT-08"), ("ref_tilt_swing", "koop_tilt_fixed", 3.0, "TLT-08: screw heads in the foot"),
        ("print_tilt_yoke", "print_pan_cover", 1.5, "TLT-01: 3.6 mm above the flange outside the boss"),
        ("ref_tilt_belt", "print_tilt_yoke", 1.5, "TLT-11"), ("ref_tilt_belt", "print_tilt_belt_cover", 1.5, "TLT-31"),
        ("ref_tilt_belt", "koop_tilt_fixed", 0.3, "TLT-11: screw heads beside the belt"),
        ("print_tilt_pulley", "print_tilt_belt_cover", 1.5, "TLT-31"), ("print_tilt_pulley", "print_tilt_yoke", 1.0, "pulley to the inner wall and rim"),
        ("print_tilt_upright", "print_tilt_belt_cover", 1.0, "TLT-31: the cradle over the cover"), ("print_tilt_upright", "print_tilt_yoke", 0.5, "the tab over the stop rim"),
        ("print_tilt_upright", "ref_tilt_motor", 1.0, "the motor shaft's tip under the cradle"),
        ("print_tilt_shaft", "print_tilt_yoke", 0.5, "shaft to the walls"), ("print_tilt_cap", "print_tilt_yoke", 0.5, "cap in the well"),
        ("koop_tilt_magnet", "koop_tilt_", 5.0, "TLT-19: steel near the magnet"), ("koop_tilt_magnet", "ref_tilt_motor", 5.0, "TLT-19: steel near the magnet"),
        ("ref_tilt_hdmi_zone", "print_tilt_", 0.0, "TLT-35"), ("ref_tilt_hdmi_zone", "koop_tilt_", 0.0, "TLT-35")]


def check():
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    tl = d.timeline
    bad = [tl.item(i).name for i in range(tl.count) if tl.item(i).healthState in (adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState, adsk.fusion.FeatureHealthStates.WarningFeatureHealthState)]
    print("timeline:", tl.count, "items, errors or warnings:", bad)
    z0 = d.userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE    # the flange's face, mm
    za = z0 + tg.H

    def top(o):
        n = o.fullPathName.split("+")[0].split(":")[0]
        return n if n.startswith(("print_", "koop_", "ref_")) else "ref_board_step"

    inside, loose = [], []
    for o in root.allOccurrences:
        for b in o.bRepBodies:
            if b.isLightBulbOn:
                (loose if b.boundingBox.minPoint.x * 10 > LOOSE_FROM_X else inside).append((top(o), b))
    print("loose, outside the assembly:", sorted(set(n for n, _ in loose if "tilt" in n)))
    print("fit tests inside the assembly (must be none):", sorted(set(n for n, b in inside if n.startswith("print_tilt") and "fit" in n)))
    tilt = [(n, b) for n, b in inside if "_tilt_" in n]
    turning = [(n, b) for n, b in tilt if n.startswith(TURNING)]
    fixed = [(n, b) for n, b in inside if not n.startswith(TURNING)]
    fixed_print = [(n, b) for n, b in tilt if n.startswith("print_tilt_") and not n.startswith(TURNING)]

    def verts(bodies):
        for n, b in bodies:
            for v in b.vertices:
                p = v.geometry
                yield n, p.x * 10, p.y * 10, p.z * 10

    def line(ok, text):
        print(("ok   " if ok else "FAIL ") + text)

    # --- TLT-06, TLT-07, TLT-08: the envelope, from the bodies' vertices ---
    shaft = [b for n, b in tilt if n.startswith("print_tilt_shaft")]
    if shaft:
        bb = shaft[0].boundingBox
        line(abs((bb.minPoint.z + bb.maxPoint.z) * 5 - za) < 0.05 and abs(bb.minPoint.x + bb.maxPoint.x) * 5 < 0.05,
             "TLT-06 tilt axis %.1f mm above the flange (at most 115), %.2f mm east of the pan axis" % ((bb.minPoint.z + bb.maxPoint.z) * 5 - z0, (bb.minPoint.x + bb.maxPoint.x) * 5))
    r, who = max((math.hypot(x, y), n) for n, x, y, z in verts(fixed_print))
    line(r <= tg.ARM_R_MAX + 0.05, "TLT-07 fixed printed parts reach %.1f mm from the pan axis (%s), at most %.0f" % (r, who, tg.ARM_R_MAX))
    low = [(math.hypot(x, y), n) for n, x, y, z in verts(fixed_print) if z - z0 < 8.0]
    line(max(low)[0] <= 82.5 + 0.05, "TLT-07 the foot, below 8 mm: %.1f mm from the pan axis (%s), at most 82.5" % max(low))
    r, who = max((math.hypot(x, z - za), n) for n, x, y, z in verts([t for t in turning if t[0].startswith(CRADLE)]))
    line(r <= tg.CRADLE_R_MAX + 0.05, "TLT-08 the cradle reaches %.1f mm from the tilt axis (%s), at most %.0f" % (r, who, tg.CRADLE_R_MAX))
    f = tg.figures()
    line(f["com_off_pan"][0] <= 45 and f["com_off_pan"][1] <= 60, "TLT-07 camera's centre off the pan axis %.1f / %.1f mm for 125 / 150 mm wide (at most 45 / 60), by tilt_geom" % tuple(f["com_off_pan"]))
    for name in tg.SETUPS:
        line(f[name][1] >= 6.0, "TLT-11 %s: %.2f teeth in mesh without idlers (at least 6), by tilt_geom" % (name, f[name][1]))

    # --- interference at tilt 0 ---
    col = adsk.core.ObjectCollection.create()
    for n, b in inside:
        col.add(b)
    seen = {}
    for res in d.analyzeInterference(d.createInterferenceInput(col)):
        a, b = [(top(e.assemblyContext) if e.assemblyContext else e.parentComponent.name) for e in (res.entityOne, res.entityTwo)]
        key = tuple(sorted((a, b)))
        if not any("_tilt_" in k for k in key):
            continue    # the base and pan stage among themselves: check_pan.py
        why = [w for x, y, w in EXPECTED if (key[0].startswith(x) and key[1].startswith(y)) or (key[0].startswith(y) and key[1].startswith(x))]
        seen.setdefault((key, why[0] if why else ""), []).append(round(res.interferenceBody.volume * 1000, 1))
    for (key, why), items in sorted(seen.items()):
        if why:
            print(f"expected {key[0]} <> {key[1]}: {len(items)} ({why})")
        else:
            line(False, f"TLT-33 CLASH at tilt 0: {key[0]} <> {key[1]}: {len(items)} pairs, {sum(items):.1f} mm3")

    # --- interference with the cradle turned (TLT-33), on temporary copies ---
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

    still = [(n, b) for n, b in fixed if n.startswith(("print_tilt_", "koop_tilt_", "ref_tilt_motor", "ref_tilt_belt", "print_pan_", "koop_pan_", "print_base_shell"))]
    for ang in (-90, -45, 45, 90):
        m = adsk.core.Matrix3D.create()
        m.setToRotation(math.radians(ang), adsk.core.Vector3D.create(0, 1, 0), adsk.core.Point3D.create(0, 0, za / 10))
        hits = {}
        for n, b in turning:
            if n.startswith(("ref_tilt_hdmi_zone",)):
                continue
            c = tb.copy(b)
            tb.transform(c, m)
            for fn, fb in still:
                if n.startswith("ref_tilt_swing") and fn.startswith("ref_"):
                    continue
                v = overlap(c, fb)
                if v > 0.05:
                    hits[(n, fn)] = hits.get((n, fn), 0.0) + v
        line(not hits, "TLT-33 cradle at %+d degrees: %s" % (ang, "no interference" if not hits else {k: round(v, 1) for k, v in hits.items()}))

    # --- tools (TLT-02's kind of question for TLT-10 and TLT-21): a cylinder where the key is, which must hit nothing ---
    def rod(p, q, d):
        return tb.createCylinderOrCone(adsk.core.Point3D.create(p[0] / 10, p[1] / 10, (z0 + p[2]) / 10), d / 20, adsk.core.Point3D.create(q[0] / 10, q[1] / 10, (z0 + q[2]) / 10), d / 20)

    def turn(ang):
        m = adsk.core.Matrix3D.create()
        m.setToRotation(math.radians(ang), adsk.core.Vector3D.create(0, 1, 0), adsk.core.Point3D.create(0, 0, za / 10))
        return m

    def hit(t, bodies):
        return sorted(set(n + "/" + b.name for n, b in bodies if overlap(t, b) > 0.01))

    # the shelf's screws: a straight 2.5 mm key (a tool of 4 x 60 mm) behind the upright, cradle at SHELF_TOOL_TILT, camera off
    back = tg.y_of(tg.UPRIGHT[0])
    for depth in tg.PLATE_DEPTHS:
        hits = []
        for x, v in tg.shelf_screws(depth):
            t = rod((x, back, tg.H - v), (x, back + 60.0, tg.H - v), 4.0)
            tb.transform(t, turn(tg.SHELF_TOOL_TILT))
            hits += ["screw at %.0f, %.0f: %s" % (x, v, h) for h in hit(t, still)]
        line(not hits, "TLT-21 plate %d mm below the axis: a straight key from behind to the shelf's four screws at tilt %+d: %s" % (depth, tg.SHELF_TOOL_TILT, "free" if not hits else hits))

    # the motor's screws, belt cover off, cradle at TENSION_TILT, at both ends of the slot: the upper two with a straight 2 mm key
    # (a tool of 3 mm), the lower two with a ball-end key at KEY_ANGLE and 1 mm clear all round (a tool of 4 mm)
    cradle = []
    for n, b in turning:
        if not n.startswith(("ref_tilt_",)):
            c = tb.copy(b)
            tb.transform(c, turn(tg.TENSION_TILT))
            cradle.append((n, c))
    around = [(n, b) for n, b in still if not n.startswith("print_tilt_belt_cover") and not b.name.startswith("motor M3")]
    head, pivot, k = tg.y_of(tg.WALL_I[0] + tg.MOTOR_WALL + 1.65), tg.y_of(tg.KEY_PIVOT_T), math.radians(tg.KEY_ANGLE)
    for c in f["slot"]:
        hits = []
        for sx in (-tg.MOTOR_SCREW_X, tg.MOTOR_SCREW_X):
            zu, zl = tg.H - c + tg.MOTOR_SCREW_X, tg.H - c - tg.MOTOR_SCREW_X
            for what, t in (("upper", rod((sx, head, zu), (sx, head - 60.0, zu), 3.0)), ("lower", rod((sx, pivot, zl), (sx, pivot - 60.0 * math.cos(k), zl + 60.0 * math.sin(k)), 4.0))):
                hits += ["%s screw at x %+.1f: %s" % (what, sx, h) for h in hit(t, around) + [n for n, b in cradle if overlap(t, b) > 0.01]]
        line(not hits, "TLT-10 motor %.2f mm below the tilt axis: keys to its four screws, the lower two at %d degrees, cradle at %+d: %s" % (c, tg.KEY_ANGLE, tg.TENSION_TILT, "free" if not hits else hits))

    # --- gaps at tilt 0 ---
    mm = app.measureManager
    for pa, pb, least, what in GAPS:
        rows = sorted((mm.measureMinimumDistance(a, b).value * 10, na, a.name, nb, b.name) for na, a in inside for nb, b in inside if na.startswith(pa) and nb.startswith(pb) and na != nb and a != b)
        if rows:
            v, na, an, nb, bn = rows[0]
            line(v >= least - 1e-6, f"gap {pa} to {pb}: {v:.2f} mm, at least {least} ({what}); nearest {na}/{an} to {nb}/{bn}")
        else:
            line(False, f"gap {pa} to {pb}: no such bodies ({what})")

    # --- TLT-03: a pan angle for each key hole. The yoke turns, the holes stay; a key is a column of Ø8, 60 mm tall ---
    blocked = set()
    for a in range(0, 360, 5):
        x, y = tg.KEY_R * math.cos(math.radians(a)) / 10, tg.KEY_R * math.sin(math.radians(a)) / 10
        key = tb.createCylinderOrCone(adsk.core.Point3D.create(x, y, (z0 + tg.PAN_COVER_TOP) / 10), 0.4, adsk.core.Point3D.create(x, y, (z0 + tg.PAN_COVER_TOP + 60) / 10), 0.4)
        if any(overlap(key, b) > 0.01 for n, b in tilt if not n.startswith("ref_")):
            blocked.add(a)
    print("key columns blocked by the yoke at tilt 0, degrees in the yoke's frame:", sorted(blocked))
    for hole in tg.KEY_HOLES:
        pans = [p for p in range(-170, 171, 5) if (hole - p) % 360 not in blocked]
        best = min(pans, key=abs) if pans else None
        line(best is not None, "TLT-03 key hole at %d degrees: free at pan %s" % (hole, best))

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
        line(size[2] <= 180.0, f"TLT-28 print {n}: box {size[0]:.0f} x {size[1]:.0f} x {size[2]:.0f} mm, bed side {how}: {len(down)} faces look down: (height above bed, mm2, box) {sorted(set(down))[:8]}")
