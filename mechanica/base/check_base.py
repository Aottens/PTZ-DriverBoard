"""Checks the base model in the active Fusion design (base-spec.md). Run inside Fusion: exec this file with HERE set,
then call check(). Prints one line per finding and then one line per criterion; nothing is changed in the design.
"""
import json
import math
import os
import sys

import adsk.core
import adsk.fusion

for _m in ("pan_geom", "pan_layout", "belts"):   # Fusion keeps modules between runs
    sys.modules.pop(_m, None)
sys.path.insert(0, os.path.join(HERE, "..", "pan"))  # noqa: F821 (HERE is set by the caller)
import pan_geom as G  # noqa: E402

L = G.L
# pairs that are meant to touch or overlap, with the reason
EXPECTED = [("koop_insert", "print_base_shell", "inserts are drawn at the hole's size"),
            ("koop_tripod", "print_base_shell", "inserts are drawn at the hole's size"),
            ("koop_M3x6", "ref_board_step", "screws pass through the board"),
            ("koop_M3x6", "koop_insert", "screws thread into the inserts"),
            ("ref_board_boxes", "ref_plugs", "a plug in its jack")]
ELSEWHERE = {"BASE-15": "by review of each screw's load path (base-spec.md)", "BASE-16": "by walk-through (base-bom-en-montage.md); blind review S1-12 (mechanica/pan/review/base-pan-blind-review.md)",
             "BASE-17": "a parameter changed in Fusion and the timeline checked (base-spec.md)", "BASE-18": "base-bom-en-montage.md",
             "BASE-19": "stiffness.py and pan_calc.py"}


def check():
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    mm = app.measureManager
    tb = adsk.fusion.TemporaryBRepManager.get()
    D = json.load(open(os.path.join(HERE, "board_data.json")))  # noqa: F821
    holes = [G.to_base(*h) for h in D["holes"]]
    pads = [[p[0], *G.to_base(p[1], p[2]), p[3]] for p in D["tht_pads"]]
    par = {p.name: p.value * 10 for p in d.userParameters}
    R = {}

    def res(crit, good, text):
        R.setdefault(crit, []).append((good, text))
        print(f"{'ok  ' if good else 'FAIL'} {crit} {text}")

    tl = d.timeline
    bad = [tl.item(i).name for i in range(tl.count) if tl.item(i).healthState in (adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState, adsk.fusion.FeatureHealthStates.WarningFeatureHealthState)]
    res("BASE-17", not bad, f"timeline: {tl.count} items, errors or warnings: {bad}") if bad else print("timeline:", tl.count, "items, no errors or warnings")

    def bodies(prefix):
        return [(o.component.name, b) for o in root.allOccurrences if o.component.name.startswith(prefix) or o.fullPathName.startswith(prefix) for b in o.bRepBodies]

    def dist(a, b):
        return mm.measureMinimumDistance(a, b).value * 10

    def box(x0, y0, x1, y1, z0, z1):
        c = adsk.core.Point3D.create((x0 + x1) / 20, (y0 + y1) / 20, (z0 + z1) / 20)
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0), (x1 - x0) / 10, (y1 - y0) / 10, (z1 - z0) / 10))

    def inter(a, b):
        t = tb.copy(a)
        tb.booleanOperation(t, tb.copy(b), adsk.fusion.BooleanTypes.IntersectionBooleanType)
        return t.volume * 1000

    def inside_at(b, x, y, z):
        return b.pointContainment(adsk.core.Point3D.create(x / 10, y / 10, z / 10)) == adsk.fusion.PointContainment.PointInsidePointContainment

    shell = bodies("print_base_shell")[0][1]
    ft = bodies("print_fit_test")[0][1].boundingBox
    print("fit test stands clear of the base:", ft.minPoint.x * 10 > shell.boundingBox.maxPoint.x * 10 + 10, "(its x from %.0f mm)" % (ft.minPoint.x * 10))
    bb = shell.boundingBox
    size = [(bb.maxPoint.x - bb.minPoint.x) * 10, (bb.maxPoint.y - bb.minPoint.y) * 10, (bb.maxPoint.z - bb.minPoint.z) * 10]
    fl, rim = par["floor_t"], par["floor_t"] + par["interior_h"]
    r_in = par["base_od"] / 2 - par["wall_t"]
    board_top = fl + par["standoff_h"] + par["pcb_t"]
    res("BASE-01", abs(size[0] - L.BASE_OD) < 0.01 and abs(size[1] - L.BASE_OD) < 0.01 and abs(r_in - 84.0) < 0.01,
        "bounding box %.1f x %.1f x %.1f mm, %.0f cm3 of plastic if solid; inner radius %.1f" % (*size, shell.volume, r_in))
    res("BASE-02", abs(par["interior_h"] - L.INTERIOR_H) < 1e-3 and rim - board_top >= 25, f"interior_h {par['interior_h']:.1f}, base {size[2]:.1f} tall; board's top face to the rim {rim - board_top:.1f}, at least 25")

    # --- interference: everything except the fit test, which stands beside the model ---
    col = adsk.core.ObjectCollection.create()
    for o in root.allOccurrences:
        top = o.fullPathName.split("+")[0].split(":")[0]
        if top == "print_fit_test":
            continue
        for b in o.bRepBodies:
            if b.isLightBulbOn:
                col.add(b)
    seen = {}
    for r in d.analyzeInterference(d.createInterferenceInput(col)):
        a, b = [((e.assemblyContext.fullPathName.split("+")[0].split(":")[0] if e.assemblyContext else e.parentComponent.name), e.name) for e in (r.entityOne, r.entityTwo)]
        a, b = [(n if n.startswith(("print_", "koop_", "ref_")) else "ref_board_step", bn) for n, bn in (a, b)]  # the STEP's own sub-parts
        key = tuple(sorted((a[0], b[0])))
        if key[0] == key[1] or all(k.startswith("ref_board") for k in key):
            continue  # the board's own parts, and check_fit's boxes around those same parts
        why = [w for x, y, w in EXPECTED if any(k.startswith(x) for k in key) and any(k.startswith(y) for k in key)]
        seen.setdefault((key, why[0] if why else ""), []).append((a[1], b[1], r.interferenceBody.volume * 1000))
    for (key, why), items in sorted(seen.items()):
        print(f"{'expected' if why else 'CLASH   '} {key[0]} <> {key[1]}: {len(items)} pairs, {sum(i[2] for i in items):.1f} mm3 {('(' + why + ')') if why else [(i[0], i[1], round(i[2], 1)) for i in items[:6]]}")

    def clashes(*needles):
        return [(k, round(sum(i[2] for i in v), 1)) for (k, why), v in seen.items() if not why and all(any(x.startswith(n) for x in k) for n in needles)]

    other = clashes()
    res("BASE-04", not clashes("print_base_shell", "ref_board"), f"shell against the board's STEP and boxes: {clashes('print_base_shell', 'ref_board') or 'no interference'}; all unexpected pairs: {other or 'none'}")

    # --- clearances ---
    for prefix in ("ref_board_step", "ref_board_boxes", "koop_tripod_inserts", "koop_fan", "ref_plugs", "ref_pan_motor", "koop_M3x6", "koop_M3x50"):
        rows = sorted((dist(shell, b), b.name) for _, b in bodies(prefix))
        print(f"clearance shell to {prefix}: " + ", ".join(f"{n} {v:.2f}" for v, n in rows[:5]))
    x0, y0, x1, y1 = G.BOARD_RECT
    g = par["pcb_gap"] - 0.01
    v = inter(shell, box(x0 - g, y0 - g, x1 + g, y1 + g, board_top - par["pcb_t"] + 0.02, board_top))
    res("BASE-04", v < 0.01, f"nothing of the shell within {par['pcb_gap']} mm of the board's edge: {v:.2f} mm3")
    v = inter(shell, box(x0, y0, x1, y1, board_top + 0.01, rim))
    res("BASE-10", v < 0.01, f"shell above the board inside its outline: {v:.2f} mm3")

    # BASE-03: the posts, and the through-hole pads against everything printed that stands under the board
    for x, y in holes:
        res("BASE-03", inside_at(shell, x + 2.8, y, board_top - par["pcb_t"] - 0.5) and par["standoff_h"] >= 5, f"post under the board's hole ({x:.1f}, {y:.1f}), {par['standoff_h']:.0f} mm tall")
    stand = [("post", x, y, par["standoff_d"] / 2, "BASE-03") for x, y in holes] + [("3/8 insert, brass", 0.0, 0.0, 6.3, "BASE-11"), ("1/4 insert, brass", -25.0, 0.0, 4.35, "BASE-11")]
    for name, x, y, r, crit in stand:
        gap, ref = min((math.hypot(p[1] - x, p[2] - y) - p[3] - r, p[0]) for p in pads)
        least = 0.5 if crit == "BASE-03" else None
        if least:
            res(crit, gap >= least, f"{name} at ({x:.1f}, {y:.1f}): nearest through-hole pad {ref}, {gap:.2f} mm clear in plan")
        else:
            print(f"pads: {name}: nearest through-hole pad {ref}, {gap:.2f} mm in plan (it ends under the pins, below)")

    # BASE-05, 06: the two windows
    bx = {b["ref"]: b for b in G.BOXES}
    face = par["board_half_w"] + par["pcb_gap"] + par["recess_wall_t"]
    deep = face - abs(bx["A202"]["xy"][0])
    w = G.recess("west")
    res("BASE-05", deep <= 4.0 and w[1] - w[0] >= 30 and not clashes("print_base_shell", "ref_plugs"), f"jack face {deep:.2f} mm behind the outer face of its wall (4), recess {w[1] - w[0]:.1f} wide (30), plug and boot: {clashes('print_base_shell', 'ref_plugs') or 'clear'}")
    uz = bx["A201"]["z"][0] + 3.2
    tall = rim - (board_top + uz - 3.5 - par["window_clr"])
    res("BASE-06", tall >= 9 and not clashes("print_base_shell", "ref_plugs"), f"USB slot {tall:.1f} mm tall, open to the rim (9), over the module's whole width")
    res("BASE-08", abs(par["sma_hole_d"] - 6.6) < 0.01 and par["wall_t"] <= 3.0 + 1e-6, f"SMA hole {par['sma_hole_d']:.1f} in a wall of {par['wall_t']:.1f}, at {L.SMA_ANGLE} degrees")
    res("BASE-09", not clashes("koop_fan"), f"fan in its seat: {clashes('koop_fan') or 'no interference'}")

    # BASE-11: each tripod hole and its roof end under the board's pins, which hang 1.85 mm under the board
    pins = fl + par["standoff_h"] - 1.85
    for n in ("tripod38", "tripod14"):
        gap = pins - par[n + "_depth"] - par["tripod_roof"]
        res("BASE-11", gap >= 0.5, f"{n}: roof top {gap:.2f} mm under the pin tips, at least 0.5")
    res("BASE-11", (par["tripod38_boss_d"] - par["tripod38_hole_d"]) / 2 >= 6.0, f"tripod38: wall {(par['tripod38_boss_d'] - par['tripod38_hole_d']) / 2:.2f} mm, at least 6.0")
    for n, length in (("tripod38", 12.7), ("tripod14", 6.4)):
        res("BASE-11", pins - length >= 2.0, f"{n}: brass ends {pins - length:.2f} mm under the pin tips, at least 2.0")
    for _, i in bodies("koop_tripod_inserts"):
        for prefix in ("ref_board_step", "ref_board_boxes", "ref_pan_motor", "koop_fan"):
            print(f"{i.name} to {prefix}: {min(dist(i, b) for _, b in bodies(prefix)):.2f} mm")
    board = max((b for _, b in bodies("ref_board_step")), key=lambda b: b.volume)
    print("clearance shell to the bare board: %.2f mm (the posts touch it)" % dist(shell, board))

    # BASE-12: the motor against the shell, in the layout's travel and as the criterion words it (38 mm long, +-2 mm)
    walls = [f for f in shell.faces if not (f.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType and abs(f.pointOnFace.z * 10 - fl) < 0.01)]
    for _, m in bodies("ref_pan_motor"):
        res("BASE-12", inter(shell, m) < 0.01, f"{m.name} (40 mm): {min(dist(m, f) for f in walls):.2f} mm to the shell apart from the floor's top face")
    face_z = rim + L.MOTOR_FACE
    # S1-12, K2: the lead housing (MOTOR_LEADS) over the same travel; the shell keeps `lead_room()` free of ribs
    houses = [b for _, b in bodies("ref_pan_motor") if b.name.startswith("lead housing")]
    res("BASE-12", len(houses) == 3, f"motor's lead housing in the model: {len(houses)} bodies (3 wanted: nominal, out, in)")
    for h in houses:
        res("BASE-12", inter(shell, h) < 0.01, f"{h.name}: {inter(shell, h):.2f} mm3 in the shell, {min(dist(h, f) for f in walls):.2f} mm to it apart from the floor's top face (at least {G.MOTOR_WALL})")
    h_wall = min([dist(h, f) for h in houses for f in walls], default=-1.0)
    res("BASE-12", h_wall >= G.MOTOR_WALL - 0.005, f"lead housing over its travel to the nearest floor rib, rim boss and wall: {h_wall:.2f} mm, at least {G.MOTOR_WALL}")
    rx0, ry0, rx1, ry1 = G.lead_room()
    v = inter(shell, box(rx0, ry0, rx1, ry1, fl + 0.01, fl + G.BASE["RIB_H"] + 0.5))
    res("BASE-12", v < 0.01, f"shell's ribs in the lead room x {rx0:.1f}..{rx1:.1f}, y {ry0:.1f}..{ry1:.1f}: {v:.2f} mm3 (none wanted)")
    for dy in (-2.0, 2.0):
        c = L.BELT_C - dy
        m = box(-G.A, -c - G.A, G.A, -c + G.A, face_z - 38.0, face_z)
        v = inter(shell, m)
        res("BASE-12", v < 0.01, f"as written, 38 mm motor slid {dy:+.0f} mm: {v:.2f} mm3 in the shell")

    # BASE-13: through holes and counterbores in six full-height bosses
    def count(dia):
        n = set()
        for f in shell.faces:
            g = f.geometry
            if g.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(g.radius * 20 - dia) < 0.02:
                for a in L.RIM_ANGLES:
                    x, y = G.polar(L.RIM_R, a)
                    if math.hypot(g.origin.x * 10 - x, g.origin.y * 10 - y) < 0.05:
                        n.add(a)
        return len(n)

    full = sum(1 for a in L.RIM_ANGLES if inside_at(shell, *G.polar(L.RIM_R - 3.0, a), rim - 0.1))
    res("BASE-13", count(par["m3_clear_d"]) == 6 and count(par["m3_head_d"]) == 6 and full == 6,
        f"{count(par['m3_clear_d'])} through holes and {count(par['m3_head_d'])} head counterbores on r {L.RIM_R} at {L.RIM_ANGLES}; {full} bosses reach the rim")

    top = rim - bb.maxPoint.z * 10
    print("rim at %.1f (shell's highest point %.1f); tallest boxes end %.1f above the board" % (rim, rim - top, max(b["z"][1] for b in G.BOXES)))

    # pan_geom's lines for the base
    for lines in (G.base_lines(),):
        for crit, text, v, least, _ in lines:
            if crit.startswith("BASE") or "key on a rim" in text:
                c = crit if crit.startswith("BASE") else "BASE-16"
                R.setdefault(c, []).append((v >= least - 1e-6, f"pan_geom: {text} {v:.2f} (>= {least})"))

    # --- printing: faces that look down, on each printed part as it lies on the bed ---
    for name, body in bodies("print_"):
        down = []
        z0 = body.boundingBox.minPoint.z
        for f in body.faces:
            ok, n = f.evaluator.getNormalAtPoint(f.pointOnFace)
            fb = f.boundingBox
            if n.z < -0.72 and fb.minPoint.z > z0 + 0.001:
                dx, dy = (fb.maxPoint.x - fb.minPoint.x) * 10, (fb.maxPoint.y - fb.minPoint.y) * 10
                flat = f.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType
                down.append((round(fb.minPoint.z * 10, 2), round(f.area * 100, 1), round(max(dx, dy), 1), flat))  # z, mm2, longest side of its box, flat
        print(f"print {name}: {len(down)} faces look down, longest box side {max((x[2] for x in down), default=0):.1f} mm, not flat: {sum(1 for x in down if not x[3])}")
        print("   ", sorted(set(down))[:40])
        if name == "print_base_shell":
            res("BASE-14", all(x[3] for x in down) and max((x[2] for x in down), default=0) <= 26.0, f"{len(down)} faces look down, longest {max((x[2] for x in down), default=0):.1f} mm (26)")

    print("\n=== result per criterion ===")
    for i in range(1, 20):
        c = f"BASE-{i:02d}"
        rows = R.get(c, [])
        fails = [t for g_, t in rows if g_ is False]
        oks = sum(1 for g_, t in rows if g_)
        if fails:
            print(f"{c} FAIL ({len(fails)} of {len(fails) + oks} lines): " + " | ".join(fails))
        elif oks:
            print(f"{c} ok ({oks} lines)" + (f"; also {ELSEWHERE[c]}" if c in ELSEWHERE else ""))
        else:
            print(f"{c} -- not decided by this check: " + ELSEWHERE.get(c, "no line"))
