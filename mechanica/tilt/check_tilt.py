"""Checks the tilt stage on the pan stage and base in the active Fusion design (specs/modules/tilt.md, TLT-33).
Run inside Fusion: exec this file with HERE set to its folder, then call check(). Prints one line per finding,
`ok` or `FAIL` with the criterion's id; changes nothing. The pan stage's own check is check_pan.py.

What it expects of the model (build_tilt.py), second pass:
- printed parts print_tilt_*, bought parts koop_tilt_*, references ref_tilt_*; loose copies beyond x = 140 mm;
- everything that turns with the camera has a name starting with one of TURNING, drawn at tilt 0;
- koop_tilt_turning_clamp*: the owner's clamp with its knob and screws, and print_tilt_clamp_plate under it, drawn in one
  of the two positions of A10; the check turns them a quarter turn about the tilt axis for the other;
- ref_tilt_swing: the cylinder of TLT-08, from the clamp's face; ref_tilt_bracket: the owner's bracket, of assumed size;
  ref_tilt_hdmi_zone: the free space of TLT-35 beside a camera of 125 mm; koop_tilt_magnet: the magnet alone;
- ref_tilt_belt: bodies `belt 7.5:1` and `belt 6.25:1`, each the widest path of its set-up; ref_tilt_motor: bodies
  `tilt motor 7.5:1`, `tilt motor 6.25:1`, `tilt motor slot upper end`, `tilt motor slot lower end`. Only the 7.5:1 ones
  are switched on; print_tilt_pulley_100T stands loose at x = +LOOSE_X on the same y and z as the 120T;
- ref_tilt_plug: a plug with the wires of five cables beside it, as one body per station from the pan bore to the bay
  (TLT-39); ref_tilt_pairs: six mated pairs in the bay (TLT-04);
- ref_tilt_loop_up and ref_tilt_loop_down: the loops of TLT-25 and TLT-36 as they lie at tilt +90 and -90 degrees.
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

LOOSE_FROM_X, LOOSE_X = 140.0, 200.0
TURNING = ("print_tilt_shaft", "print_tilt_cap", "print_tilt_spacer", "print_tilt_pulley", "print_tilt_clamp_mount", "print_tilt_clamp_plate",
           "print_tilt_cable_clamp", "koop_tilt_turning", "koop_tilt_magnet", "ref_tilt_swing", "ref_tilt_hdmi_zone", "ref_tilt_bracket")
CLAMP = ("print_tilt_clamp_plate", "koop_tilt_turning_clamp", "ref_tilt_bracket")   # what goes a quarter turn round for A10
MOUNT = ("print_tilt_clamp_mount", "print_tilt_clamp_plate", "print_tilt_cable_clamp", "koop_tilt_turning")   # what must stay inside CLAMP_R_MAX
PAN_TURNING = ("print_pan_shaft", "print_pan_cap", "print_pan_spacer", "print_pan_stop_disc", "print_pan_pulley", "ref_pan_stop_at_limits")   # turn with the flange; so do bodies named `tie ...`
TILTS = (-90, -45, 45, 90)
# pairs that are meant to touch or overlap, each named with its reason
EXPECTED = [("ref_tilt_belt", "print_tilt_pulley", "the belt lies on its pulley"), ("ref_tilt_belt", "koop_tilt_GT2_16T", "the belt lies on its pulley"),
            ("ref_tilt_belt", "ref_tilt_motor", "the belt's hull is drawn solid round the motor's pulley, where the shaft is"),
            ("ref_tilt_motor", "koop_tilt_GT2_16T", "the pulley on the motor's shaft"),
            ("ref_tilt_swing", "ref_tilt_bracket", "the owner's bracket is inside the camera's swing"), ("ref_tilt_swing", "ref_tilt_hdmi_zone", "references drawn through each other"),
            ("ref_tilt_hdmi_zone", "ref_tilt_bracket", "references drawn through each other"),
            ("ref_tilt_bracket", "koop_tilt_turning_clamp", "the bracket's dovetail in the clamp's jaws"),
            ("koop_tilt_turning_clamp", "koop_tilt_turning_clamp", "the clamp's screws in its own threads"),
            ("ref_tilt_pairs", "ref_tilt_plug", "the last plug station is in the bay, where the pairs lie"),
            ("ref_tilt_plug", "ref_tilt_plug", "one plug, drawn at each station it passes")]
# how each printed part lies on the bed: which way is down. The builder fills this in; it is a statement, not a limit
BED = {"print_tilt_yoke": "+y", "print_tilt_bay_lid": "+y", "print_tilt_lid": "+y", "print_tilt_sensor_seat": "+y", "print_tilt_sensor_shim": "+y",
       "print_tilt_belt_cover": "+y", "print_tilt_shaft": "-y", "print_tilt_cap": "+y", "print_tilt_spacer": "+y", "print_tilt_pulley_120T": "+y",
       "print_tilt_pulley_100T": "+y", "print_tilt_clamp_mount": "-y", "print_tilt_clamp_plate": "-y", "print_tilt_cable_clamp": "-y",
       "print_tilt_fit_clamp": "-y", "print_tilt_stop_block_1": "+y", "print_tilt_stop_block_2": "+y"}
# smallest gaps that are a criterion: (a, b, at least, criterion)
GAPS = [("ref_tilt_swing", "print_tilt_yoke", 3.0, "TLT-08"), ("ref_tilt_swing", "print_tilt_bay_lid", 3.0, "TLT-08"), ("ref_tilt_swing", "print_tilt_belt_cover", 3.0, "TLT-08"),
        ("ref_tilt_swing", "print_tilt_stop_block", 3.0, "TLT-08"), ("ref_tilt_swing", "print_pan_cover", 3.0, "TLT-08"),
        ("ref_tilt_swing", "print_base_shell", 3.0, "TLT-08"), ("ref_tilt_swing", "koop_tilt_fixed", 3.0, "TLT-08: screw heads in the foot and the bay's lid"),
        ("print_tilt_yoke", "print_pan_cover", 1.5, "TLT-01: the underside 3.6 mm above the flange is 1.5 mm above the pan cover"),
        ("ref_tilt_belt", "print_tilt_yoke", 1.5, "TLT-11"), ("ref_tilt_belt", "print_tilt_belt_cover", 1.5, "TLT-11, TLT-31"),
        ("ref_tilt_belt", "koop_tilt_fixed", 1.5, "TLT-11: screw heads beside the belt"),
        ("print_tilt_pulley", "print_tilt_belt_cover", 1.5, "TLT-31"), ("print_tilt_pulley", "print_tilt_yoke", 1.5, "TLT-31: pulley to the front wall and rim"),
        ("print_tilt_clamp_mount", "print_tilt_belt_cover", 1.5, "TLT-31: the mount over the cover"), ("print_tilt_clamp_mount", "print_tilt_yoke", 1.5, "TLT-31: the finger over the stop rim"),
        ("print_tilt_clamp_mount", "print_tilt_stop_block", 1.5, "TLT-31: the mount's plate over the blocks"), ("print_tilt_clamp_mount", "koop_tilt_fixed", 1.5, "TLT-31: the mount over screw heads"),
        ("koop_tilt_GT2_16T", "print_tilt_yoke", 1.5, "TLT-31: the motor's pulley in its hood"), ("koop_tilt_GT2_16T", "print_tilt_belt_cover", 1.5, "TLT-31"),
        ("print_tilt_shaft", "print_tilt_yoke", 0.5, "shaft to the walls"), ("print_tilt_cap", "print_tilt_yoke", 0.5, "cap in the well"),
        ("print_tilt_cap", "print_tilt_sensor_seat", 0.4, "cap to the sensor's seat"),
        ("koop_tilt_magnet", "koop_tilt_", 5.0, "TLT-19: steel near the magnet"), ("koop_tilt_magnet", "ref_tilt_motor", 5.0, "TLT-19: steel near the magnet"),
        ("ref_tilt_hdmi_zone", "print_tilt_", 0.0, "TLT-35"), ("ref_tilt_hdmi_zone", "koop_tilt_", 0.0, "TLT-35")]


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
             "TLT-06 tilt axis %.1f mm above the flange (at most 115), %.2f mm east of the pan axis" % ((bb.minPoint.z + bb.maxPoint.z) * 5 - z0, (bb.minPoint.x + bb.maxPoint.x) * 5))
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
    line(tg.closed()[0] >= tg.CLOSED_MIN, "TLT-37 box closed over %.0f %% of the height between foot and bearings (at least %.0f); %.0f %% if every slot counts, by tilt_geom" % (100 * tg.closed()[0], 100 * tg.CLOSED_MIN, 100 * tg.closed()[1]))
    line(f["clamp_port"][0] <= tg.PORT_MAX, "TLT-36 the mount's cable clamp is %.0f / %.0f mm from the port side of a camera 125 / 150 mm wide (at most %.0f), by tilt_geom" % (*f["clamp_port"], tg.PORT_MAX))

    # --- interference at tilt 0 ---
    def why(a, b):
        w = [t for x, y, t in EXPECTED if (a.startswith(x) and b.startswith(y)) or (a.startswith(y) and b.startswith(x))]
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
            out.append((n, c))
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
    still = [(n, b) for n, b in fixed if n.startswith(("print_tilt_", "koop_tilt_", "ref_tilt_motor", "ref_tilt_belt", "print_pan_", "koop_pan_", "print_base_shell"))]
    refs_skip = lambda a, b: a.startswith(("ref_tilt_swing", "ref_tilt_bracket")) and b.startswith("ref_")
    live = [t for t in turning if not t[0].startswith("ref_tilt_hdmi_zone")]
    clamp = [t for t in live if t[0].startswith(CLAMP)]
    rest = [t for t in live if not t[0].startswith(CLAMP)]

    # TLT-33 and A10: the mount with the clamp as drawn, and with clamp plate, clamp and bracket a quarter turn round
    h = hits(moved(clamp, quarter), [t for t in rest if not t[0].startswith("ref_")], refs_skip)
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
        line(bool(mine) and not h, "TLT-25, TLT-36 loops at tilt %+d degrees (%d bodies) against yoke, covers, belt's cover, clamp and clamp plate in both positions: %s" % (ang, len(mine), say(h)))

    # TLT-39: a plug with the wires of five cables beside it, at each station from the pan bore to the bay
    plug = [t for t in inside if t[0].startswith("ref_tilt_plug")]
    h = hits(plug, [t for t in inside if not t[0].startswith("ref_")])
    line(bool(plug) and not h, "TLT-39 a plug %.1f x %.2f x %.1f mm with %.1f x %.2f mm of wires beside it, at %d stations from the pan bore to the bay: %s" % (*tg.PLUG, *tg.WIRES, len(plug), say(h)))
    pairs = [t for t in inside if t[0].startswith("ref_tilt_pairs")]
    line(sum(1 for _ in pairs) >= 6, "TLT-04 %d mated pairs of %.0f x %.0f x %.0f mm drawn in the bay (at least 6); a clash with the bay shows above" % (len(pairs), *tg.PAIR))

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
    for name, pulley in (("7.5:1", p120), ("6.25:1", p100)):
        belt, motor = named("ref_tilt_belt", "belt " + name), named("ref_tilt_motor", "tilt motor " + name)
        h = hits(pulley + belt + motor, around)
        gaps = sorted((mm.measureMinimumDistance(b, fb).value * 10, fn) for _, b in belt for fn, fb in around if fn.startswith(("print_tilt_yoke", "print_tilt_belt_cover", "koop_tilt_fixed")))
        ok = bool(pulley and belt and motor) and not h and bool(gaps) and gaps[0][0] >= 1.5 - 1e-6
        line(ok, "TLT-11, TLT-33 set-up %s in place (pulley, belt, motor: %d bodies): %s; belt to the nearest fixed part %s" % (name, len(pulley + belt + motor), say(h), "%.2f mm (%s), at least 1.5" % gaps[0] if gaps else "not measured"))
    for end in ("slot upper end", "slot lower end"):
        motor = named("ref_tilt_motor", "tilt motor " + end)
        h = hits(motor, around)
        line(bool(motor) and not h, "TLT-10, TLT-33 motor at the %s: %s" % (end, say(h)))

    # TLT-33, TLT-35: pan -170, 0 and +170, and the other hand (the yoke half a turn on the flange), tilt stage against base and pan stage
    whole = [t for t in tilt if not t[0].startswith(("ref_tilt_hdmi_zone", "ref_tilt_plug", "ref_tilt_pairs"))]
    stands = [t for t in below if not pan_turns(*t)]
    for label, ang, others in [("pan %+d" % a, a, stands) for a in tg.PAN_ANGLES if a] + [("the other hand, pan 0", 180, below)] + [("the other hand, pan %+d" % a, a + 180, stands) for a in tg.PAN_ANGLES if a]:
        h = hits(moved(whole, rot(ang, (0, 0, 1))), others, lambda a, b: a.startswith("ref_") and b.startswith("ref_"))
        line(not h, "TLT-33 %s degrees, tilt 0, against %d bodies of base and pan stage: %s" % (label, len(others), say(h)))
    h = hits(moved([t for t in plug], rot(180, (0, 0, 1))), [t for t in below if not t[0].startswith("ref_")])
    line(not h, "TLT-35, TLT-39 the other hand: the plug's stations against the pan stage (a tie screw's pit under the channel shows here): %s" % say(h))

    # --- tools: a cylinder where the key or the hand is, which must hit nothing. Mount at TOOL_TILT, bracket out of the clamp ---
    def rod(p, q, dia):
        return tb.createCylinderOrCone(P3.create(p[0] / 10, p[1] / 10, (z0 + p[2]) / 10), dia / 20, P3.create(q[0] / 10, q[1] / 10, (z0 + q[2]) / 10), dia / 20)

    def blocked(t, bodies):
        return sorted(set(n + "/" + b.name for n, b in bodies if overlap(t, b) > 0.01))

    solid = [t for t in still if not t[0].startswith("ref_")]
    hands = {"clamp as drawn": moved([t for t in live if not t[0].startswith("ref_")], tilt_m(tg.TOOL_TILT)),
             "clamp a quarter turn round": moved([t for t in rest if not t[0].startswith("ref_")], tilt_m(tg.TOOL_TILT)) + moved([t for t in clamp if not t[0].startswith("ref_")], quarter, tilt_m(tg.TOOL_TILT))}
    for label, there in hands.items():
        # TLT-02: the six foot screws, from above: a 2 mm key (DIN 7991), a tool of 4 x 55 mm
        hh = []
        for a in tg.YOKE_ANGLES:
            x, y = tg.YOKE_R * math.cos(math.radians(a)), tg.YOKE_R * math.sin(math.radians(a))
            hh += ["screw at %d: %s" % (a, b) for b in blocked(rod((x, y, tg.FOOT_HEAD), (x, y, tg.FOOT_HEAD + 55.0), 4.0), solid + there)]
        line(not hh, "TLT-02 a 2 mm key, 4 x 55 mm, from above to the six foot screws, mount at tilt %+d, %s: %s" % (tg.TOOL_TILT, label, "free" if not hh else hh))
        # TLT-10: the four motor screws, belt and cover on: a straight 2 mm key from the camera's side, a tool of 4 x 60 mm, at both ends of the slot
        head = tg.y_of(tg.MOTOR_FACE + tg.MOTOR_WALL + 1.65)
        for c in f["slot"]:
            hh = []
            for sx in (-tg.MOTOR_SCREW_X, tg.MOTOR_SCREW_X):
                for what, sz in (("upper", tg.MOTOR_SCREW_X), ("lower", -tg.MOTOR_SCREW_X)):
                    t = rod((sx, head, tg.H - c + sz), (sx, head - 60.0, tg.H - c + sz), 4.0)
                    hh += ["%s screw at x %+.1f: %s" % (what, sx, b) for b in blocked(t, [s for s in solid if not s[1].name.startswith("motor M3")] + there)]
            line(not hh, "TLT-10 motor %.2f mm below the tilt axis: a straight 2 mm key, 4 x 60 mm, to its four screws with belt and cover on, %s: %s" % (c, label, "free" if not hh else hh))
    # TLT-38, TLT-23: the clamp plate's four screws from the camera's side, and a hand round the clamp's knob, in both positions
    for label, ms in (("clamp as drawn", (tilt_m(tg.TOOL_TILT),)), ("clamp a quarter turn round", (quarter, tilt_m(tg.TOOL_TILT)))):
        there = moved([t for t in rest if not t[0].startswith("ref_")], tilt_m(tg.TOOL_TILT)) + moved([t for t in clamp if not t[0].startswith("ref_")], *ms)
        hh = []
        for sx in (-tg.PLATE_SCREW, tg.PLATE_SCREW):
            for sv in (-tg.PLATE_SCREW, tg.PLATE_SCREW):
                y = tg.y_of(tg.CLAMP_SEAT + 1.65)
                hh += ["screw at %+.1f, %+.1f: %s" % (sx, sv, b) for b in blocked(rod((sx, y, tg.H + sv), (sx, y - 60.0, tg.H + sv), 4.0), solid + [t for t in there if "clamp plate M3" not in t[1].name])]
        line(not hh, "TLT-38 a 2 mm key, 4 x 60 mm, from the camera's side to the clamp plate's four screws, %s: %s" % (label, "free" if not hh else hh))
        knob = moved([(n, b) for n, b in clamp if "knob" in b.name], *ms)
        hh = []
        for n, k in knob:
            bb = k.boundingBox
            c = [(bb.minPoint.x + bb.maxPoint.x) * 5, (bb.minPoint.y + bb.maxPoint.y) * 5, (bb.minPoint.z + bb.maxPoint.z) * 5 - z0]
            grip = tb.createSphere(P3.create(c[0] / 10, c[1] / 10, (z0 + c[2]) / 10), 1.8)   # fingers: a ball of 36 mm round the knob, on the camera's side of
            seat = tg.y_of(tg.CLAMP_SEAT)                                                    # the clamp's seat: the knob lies within the clamp's thickness, on a plate
            half = adsk.core.OrientedBoundingBox3D.create(P3.create(c[0] / 10, (seat - 20.0) / 10, (z0 + c[2]) / 10), adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0), 4.0, 4.0, 4.0)
            tb.booleanOperation(grip, tb.createBox(half), adsk.fusion.BooleanTypes.IntersectionBooleanType)
            hh += blocked(grip, [s for s in solid + there if "knob" not in s[1].name and not s[0].startswith("koop_tilt_turning_clamp") and not s[0].startswith("print_tilt_clamp_plate")])
        line(bool(knob) and not hh, "TLT-23 fingers round the clamp's knob (a ball of 36 mm, the half on the camera's side of the clamp's seat), mount at tilt %+d, %s: %s" % (tg.TOOL_TILT, label, "free" if not hh else hh))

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
