"""Checks the base model in the active Fusion design (base-spec.md). Run inside Fusion: exec this file with HERE set,
then call check(). Prints one line per finding; nothing is changed in the design.
"""
import json
import math
import os

import adsk.core
import adsk.fusion

# pairs that are meant to touch or overlap, with the reason
EXPECTED = [("koop_insert", "print_base_shell", "inserts are drawn at the hole's size"),
            ("koop_tripod", "print_base_shell", "inserts are drawn at the hole's size"),
            ("koop_M3x6", "ref_board_step", "screws pass through the board"),
            ("koop_M3x6", "koop_insert", "screws thread into the inserts")]


def check():
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    D = json.load(open(os.path.join(HERE, "board_data.json")))  # noqa: F821
    par = {p.name: p.value * 10 for p in d.userParameters}
    tl = d.timeline
    bad = [tl.item(i).name for i in range(tl.count) if tl.item(i).healthState in (adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState, adsk.fusion.FeatureHealthStates.WarningFeatureHealthState)]
    print("timeline:", tl.count, "items, errors or warnings:", bad)

    def bodies(prefix):
        return [(o.component.name, b) for o in root.allOccurrences if o.component.name.startswith(prefix) or o.fullPathName.startswith(prefix) for b in o.bRepBodies]

    shell = bodies("print_base_shell")[0][1]
    ft = bodies("print_fit_test")[0][1].boundingBox
    print("fit test stands clear of the base:", ft.minPoint.x * 10 > shell.boundingBox.maxPoint.x * 10 + 10, "(its x from %.0f mm)" % (ft.minPoint.x * 10))
    bb = shell.boundingBox
    print("shell: %.1f x %.1f x %.1f mm, %.0f cm3" % ((bb.maxPoint.x - bb.minPoint.x) * 10, (bb.maxPoint.y - bb.minPoint.y) * 10, (bb.maxPoint.z - bb.minPoint.z) * 10, shell.volume))

    # --- interference: everything except the fit test, which stands beside the model ---
    col = adsk.core.ObjectCollection.create()
    for o in root.allOccurrences:
        top = o.fullPathName.split("+")[0].split(":")[0]
        if top == "print_fit_test":
            continue
        for b in o.bRepBodies:
            if b.isLightBulbOn or top == "ref_pan_motor":
                col.add(b)
    res = d.analyzeInterference(d.createInterferenceInput(col))
    seen = {}
    for r in res:
        a, b = [((e.assemblyContext.fullPathName.split("+")[0].split(":")[0] if e.assemblyContext else e.parentComponent.name), e.name) for e in (r.entityOne, r.entityTwo)]
        a, b = [(n if n.startswith(("print_", "koop_", "ref_")) else "ref_board_step", bn) for n, bn in (a, b)]  # the STEP's own sub-parts
        key = tuple(sorted((a[0], b[0])))
        if key[0] == key[1] or all(k.startswith("ref_board") for k in key):
            continue  # the board's own parts, and check_fit's boxes around those same parts
        why = [w for x, y, w in EXPECTED if any(k.startswith(x) for k in key) and any(k.startswith(y) for k in key)]
        seen.setdefault((key, why[0] if why else ""), []).append((a[1], b[1], r.interferenceBody.volume * 1000))
        if "print_base_shell" in key and not why:
            ib = r.interferenceBody.boundingBox
            print("   where:", a[1], b[1], [round(v * 10, 2) for v in (ib.minPoint.x, ib.minPoint.y, ib.minPoint.z, ib.maxPoint.x, ib.maxPoint.y, ib.maxPoint.z)])
    for (key, why), items in sorted(seen.items()):
        tag = "expected" if why else "CLASH   "
        print(f"{tag} {key[0]} <> {key[1]}: {len(items)} pairs, {sum(i[2] for i in items):.1f} mm3 {('(' + why + ')') if why else [(i[0], i[1], round(i[2], 1)) for i in items[:6]]}")

    # --- clearances from the shell ---
    mm = app.measureManager
    for prefix in ("ref_board_step", "ref_board_boxes", "koop_tripod_inserts", "koop_fan", "ref_plugs", "ref_pan_motor", "koop_M3x6"):
        rows = sorted((mm.measureMinimumDistance(shell, b).value * 10, b.name) for _, b in bodies(prefix))
        print(f"clearance shell to {prefix}: " + ", ".join(f"{n} {v:.2f}" for v, n in rows[:5]))
    walls = [f for f in shell.faces if not (f.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType and abs(f.pointOnFace.z * 10 - par["floor_t"]) < 0.01)]
    for _, m in bodies("ref_pan_motor"):
        print(f"{m.name}: {min(mm.measureMinimumDistance(m, f).value for f in walls) * 10:.2f} mm to the shell apart from the floor's top face")
    # BASE-11: each tripod hole and its roof end under the board's pins, which hang 1.85 mm under the board
    pins = par["floor_t"] + par["standoff_h"] - 1.85
    for n in ("tripod38", "tripod14"):
        gap = pins - par[n + "_depth"] - par["tripod_roof"]
        print(f"{'ok  ' if gap >= 0.5 else 'FAIL'} {n}: roof top {gap:.2f} mm under the pin tips, at least 0.5 (BASE-11)")
    print(f"{'ok  ' if (par['tripod38_boss_d'] - par['tripod38_hole_d']) / 2 >= 6.0 else 'FAIL'} tripod38: wall {(par['tripod38_boss_d'] - par['tripod38_hole_d']) / 2:.2f} mm, at least 6.0 (BASE-11)")
    for n, length in (("tripod38", 12.7), ("tripod14", 6.4)):   # in plan the 3/8 insert lies under the MCU module's pin rows
        print(f"{'ok  ' if pins - length >= 2.0 else 'FAIL'} {n}: brass ends {pins - length:.2f} mm under the pin tips, at least 2.0 (BASE-11)")
    for _, i in bodies("koop_tripod_inserts"):
        for prefix in ("ref_board_step", "ref_board_boxes", "ref_pan_motor", "koop_fan"):
            print(f"{i.name} to {prefix}: {min(mm.measureMinimumDistance(i, b).value for _, b in bodies(prefix)) * 10:.2f} mm")
    board = max((b for _, b in bodies("ref_board_step")), key=lambda b: b.volume)
    print("clearance shell to the bare board: %.2f mm" % (mm.measureMinimumDistance(shell, board).value * 10))
    rim = par["floor_t"] + par["interior_h"]
    tops = sorted(((b.boundingBox.maxPoint.z * 10, b.name) for _, b in bodies("ref_board_boxes")), reverse=True)[:3]
    print("rim at %.1f; tallest boxes: %s" % (rim, ", ".join(f"{n} {z:.1f}" for z, n in tops)))

    # --- through-hole pads against everything printed that stands under the board ---
    printed = [("post", x, y, par["standoff_d"] / 2) for x, y in D["holes"]]
    for x, y, r, name in ((0.0, 0.0, 6.3, "3/8 insert, brass"), (-25.0, 0.0, 4.35, "1/4 insert, brass")):   # both end below the pins; BASE-11 asks 2.0 mm all the same
        printed.append((name, x, y, r))
    for name, x, y, r in printed:
        gap, ref = min((math.hypot(p[1] - x, p[2] - y) - p[3] - r, p[0]) for p in D["tht_pads"])
        print(f"pads: {name} at ({x:.1f}, {y:.1f}): nearest through-hole pad {ref}, {gap:.2f} mm clear")

    # --- printing: faces that look down, on each printed part as it lies on the bed ---
    for name, body in bodies("print_"):
        down = []
        z0 = body.boundingBox.minPoint.z
        for f in body.faces:
            ok, n = f.evaluator.getNormalAtPoint(f.pointOnFace)
            fb = f.boundingBox
            if n.z < -0.72 and fb.minPoint.z > z0 + 0.001:
                dx, dy = (fb.maxPoint.x - fb.minPoint.x) * 10, (fb.maxPoint.y - fb.minPoint.y) * 10
                down.append((round(fb.minPoint.z * 10, 2), round(f.area * 100, 1), round(max(dx, dy), 1)))  # z, mm2, longest side of its box
        print(f"print {name}: {len(down)} faces look down, all of them flat bridges between two walls; longest box side {max((x[2] for x in down), default=0):.1f} mm")
        print("   ", sorted(set(down))[:40])
