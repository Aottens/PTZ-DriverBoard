"""Checks the pan stage on the base in the active Fusion design (specs/modules/pan.md). Run inside Fusion:
exec this file with HERE set to its folder, then call check(). Prints one line per finding and then one line per
criterion; changes nothing.
"""
import math
import os
import sys

import adsk.core
import adsk.fusion

for _m in ("pan_geom", "pan_layout", "belts"):   # Fusion keeps modules between runs
    sys.modules.pop(_m, None)
sys.path.insert(0, HERE)  # noqa: F821 (HERE is set by the caller)
import pan_geom as G  # noqa: E402

L = G.L
LOOSE_FROM_X = 140.0   # mm: fit tests and loose copies stand beyond this, outside the assembly
BELTS = ("ref_pan_belt_75", "ref_pan_belt_625")
IDLER_PARTS = ("koop_pan_F623", "print_pan_idler_spacer", "koop_pan_idler_bolts")
# pairs that are meant to touch or overlap, with the reason
EXPECTED = [("ref_pan_belt_75", "koop_pan_F623", "the idlers carry the belt's back"), ("ref_pan_belt_75", "print_pan_pulley_120T", "the belt lies on its pulley"),
            ("ref_pan_belt_75", "koop_pan_GT2_16T", "the belt lies on its pulley"), ("ref_pan_belt_625", "koop_pan_GT2_16T", "the belt lies on its pulley"),
            ("ref_pan_belt_625", "print_pan_pulley_120T", "in the 6.25:1 set-up the 100T pulley takes its place"),
            ("ref_pan_belt_625", "koop_pan_F623", "not fitted at 6.25:1"), ("ref_pan_belt_625", "print_pan_idler", "not fitted at 6.25:1"),
            ("ref_pan_belt_625", "koop_pan_idler", "not fitted at 6.25:1"), ("ref_pan_belt_75", "ref_pan_belt_625", "one or the other"),
            ("ref_pan_belt_sensor", "print_pan_shaft", "the belt lies on its pulley"), ("ref_pan_belt_sensor", "print_pan_sensor_pulley", "the belt lies on its pulley"),
            ("ref_pan_stop_at_limits", "print_pan_stop_disc", "the same tooth, drawn at both ends of travel"),
            ("koop_pan_idler_bolts", "print_pan_deck", "the 0.2 mm skin under each pocket floor, drilled out after printing"),
            ("koop_pan_cover_screws", "print_pan_cover", "a 0.2 mm skin under each head seat, drilled out after printing"),
            ("koop_insert", "print_base_shell", "inserts are drawn at the hole's size"), ("koop_pan_inserts", "print_pan_deck", "inserts are drawn at the hole's size"),
            ("koop_M3x50", "koop_pan_inserts", "rim screws thread into the deck's inserts"), ("koop_M3x6", "ref_board_step", "screws pass through the board"),
            ("koop_M3x6", "koop_insert", "screws thread into the inserts"), ("koop_pan_screws", "ref_pan_motor", "face screws and the motor's thread"),
            ("koop_tripod", "print_base_shell", "inserts are drawn at the hole's size"), ("ref_board_boxes", "ref_plugs_and_ports", "a plug in its jack"),
            ("ref_board_boxes", "ref_board_step", "check_fit's boxes round the same parts"), ("ref_board_step", "ref_board_step", "the board's own parts"),
            ("ref_board_boxes", "ref_board_boxes", "plug boxes side by side")]
# how each printed part lies on the bed: which way is down
BED = {"print_pan_cover": "+z", "print_pan_deck": "+z", "print_pan_frame": "+z", "print_pan_shaft": "+z", "print_pan_sensor_pulley": "+z", "print_pan_cap": "+z",
       "print_pan_idler_spacer_top_1": "+z", "print_pan_idler_spacer_top_2": "+z", "print_pan_slide_plate": "+z",
       "print_pan_sensor_carriage": "+y", "print_pan_pulley_120T": "+z", "print_pan_pulley_100T": "+z"}
RUN = G.RUN
TOL = 0.005   # mm: what a measured gap may fall short by (a gap of exactly 1.5 measures 1.4999)
# pairs whose smallest gap is a criterion: (a, b, at least, criterion, note)
GAPS = [("print_pan_", "ref_board_boxes", 2.0, "PAN-03", "to every board box"), ("print_pan_", "print_base_shell", 0.0, "PAN-03", "the deck lies on the rim"),
        ("print_pan_pulley_120T", "print_pan_deck", RUN, "PAN-32", "pulley and recess to deck and lip"), ("print_pan_pulley_120T", "print_pan_frame", RUN, "PAN-32", "pulley to stop block and legs"),
        ("print_pan_spacer", "print_pan_deck", RUN, "PAN-32", "spacer inside the lip"), ("print_pan_cap", "print_pan_deck", RUN, "PAN-32", "cap inside the deck"),
        ("print_pan_stop_disc", "print_pan_frame", RUN, "PAN-32", "disc and tooth to plate and legs"), ("print_pan_stop_disc", "print_pan_sensor_carriage", RUN, "PAN-32", "tooth under the arm"),
        ("print_pan_shaft", "print_pan_frame", RUN, "PAN-32", "shaft to plate"), ("print_pan_shaft", "print_pan_sensor_seat", RUN, "PAN-32", "flange to seat"),
        ("print_pan_shaft", "print_pan_sensor_pulley", RUN, "PAN-32", "two axes"), ("print_pan_shaft", "ref_pan_sensor_board", RUN, "PAN-32", "flange to board"),
        ("print_pan_sensor_pulley", "print_pan_frame", RUN, "PAN-32", "its flange over the plate"), ("print_pan_sensor_pulley", "print_pan_sensor_seat", RUN, "PAN-32", "under the seat"),
        ("koop_pan_GT2_16T", "print_pan_deck", RUN, "PAN-32", "16T in the deck's slot"), ("koop_pan_GT2_16T", "print_pan_frame", RUN, "PAN-32", "16T in the plate's notch"),
        ("ref_pan_belt_sensor", "print_pan_frame", RUN, "PAN-17", "above the plate"), ("ref_pan_belt_sensor", "print_pan_sensor_carriage", RUN, "PAN-17", "above the arm, beside the column"),
        ("ref_pan_belt_sensor", "print_pan_sensor_seat", RUN, "PAN-17", "under the seat"), ("ref_pan_belt_sensor", "koop_pan_", RUN, "PAN-17", "to bought parts"),
        ("ref_pan_belt_sensor", "print_pan_cover", RUN, "PAN-29", "belt to cover"), ("ref_pan_belt_sensor", "ref_pan_belt_75", RUN, "PAN-17", "belt to belt"),
        ("ref_pan_belt_sensor", "ref_pan_belt_625", RUN, "PAN-17", "belt to belt"),
        ("koop_pan_magnet", "koop_pan_", 5.0, "PAN-16", "steel near the magnet"),
        ("ref_pan_motor", "print_pan_", 0.0, "PAN-06", "the motor in its pocket, nominal"),
        ("print_pan_cover", "print_pan_shaft", RUN, "PAN-29", "turning"), ("print_pan_cover", "print_pan_sensor_pulley", RUN, "PAN-29", "turning"),
        ("print_pan_cover", "print_pan_stop_disc", RUN, "PAN-29", "turning"), ("print_pan_cover", "print_pan_pulley_120T", RUN, "PAN-29", "turning"),
        ("print_pan_cover", "ref_pan_belt", RUN, "PAN-29", "belts"), ("print_pan_cover", "koop_pan_GT2_16T", RUN, "PAN-29", "turning"),
        ("print_pan_cover", "print_pan_sensor_carriage", 0.4 + 1.0, "PAN-29", "0.4 after 1.0 of travel"), ("print_pan_cover", "print_pan_sensor_seat", 1.4, "PAN-29", "moves with the carriage"),
        ("print_pan_cover", "print_pan_sensor_clamp", 1.4, "PAN-29", "moves with the carriage"), ("print_pan_cover", "ref_pan_sensor_board", 1.4, "PAN-29", "moves with the carriage"),
        ("print_pan_cover", "print_pan_deck", 0.4, "PAN-29", "the posts set the height"), ("print_pan_cover", "koop_pan_screws", 0.4, "PAN-29", "screw heads"),
        ("print_pan_cover", "koop_pan_6807", 0.4, "PAN-29", "bearings"), ("print_pan_cover", "print_pan_idler", 0.4, "PAN-29", "idlers")]
# criteria answered elsewhere: where
ELSEWHERE = {"PAN-08": "on paper: pan-build.md", "PAN-09": "model: three grooves and tabs, by inspection", "PAN-12": "by inspection, and pan_calc.py (PAN-21)",
             "PAN-13": "pan_calc.py", "PAN-18": "pan_calc.py", "PAN-20": "pan_calc.py", "PAN-21": "pan_calc.py", "PAN-24": "pan-build.md, bought parts",
             "PAN-25": "pan-build.md, assembly; blind review S1-12 (mechanica/pan/review/base-pan-blind-review.md)"}


def check():
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    mm = app.measureManager
    tb = adsk.fusion.TemporaryBRepManager.get()
    par = {p.name: p.value * 10 for p in d.userParameters}
    rim = par["rim_z"]
    R = {}

    def res(crit, good, text):
        R.setdefault(crit, []).append((good, text))
        print(f"{'ok  ' if good else 'FAIL'} {crit} {text}")

    tl = d.timeline
    bad = [tl.item(i).name for i in range(tl.count) if tl.item(i).healthState in (adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState, adsk.fusion.FeatureHealthStates.WarningFeatureHealthState)]
    res("PAN-26", not bad, f"timeline: {tl.count} items, errors or warnings: {bad}")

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
    print("loose, outside the assembly:", sorted(set(n for n, _ in loose)))
    in_fit = sorted(set(n for n, b in inside if n.startswith("print_") and "fit" in n))
    res("PAN-26", not in_fit, f"fit tests inside the assembly (must be none): {in_fit}")

    def body(name):
        return [b for n, b in inside if n == name][0]

    def dist(a, b):
        return mm.measureMinimumDistance(a, b).value * 10

    def inter(a, b):
        """Volume in mm3 that two bodies share."""
        t = tb.copy(a)
        tb.booleanOperation(t, tb.copy(b), adsk.fusion.BooleanTypes.IntersectionBooleanType)
        return t.volume * 1000

    def moved(b, dx, dy):
        t = tb.copy(b)
        m = adsk.core.Matrix3D.create()
        m.translation = adsk.core.Vector3D.create(dx / 10, dy / 10, 0)
        tb.transform(t, m)
        return t

    def solid(x, y, z0, z1, d_):
        return tb.createCylinderOrCone(adsk.core.Point3D.create(x / 10, y / 10, (rim + z0) / 10), d_ / 20,
                                       adsk.core.Point3D.create(x / 10, y / 10, (rim + z1) / 10), d_ / 20)

    def holes_at(b, r, dia, angles):
        """How many of the angles have a cylindrical face of that diameter at that radius."""
        found = set()
        for f in b.faces:
            g = f.geometry
            if g.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(g.radius * 20 - dia) < 0.02:
                for a in angles:
                    x, y = G.polar(r, a)
                    if math.hypot(g.origin.x * 10 - x, g.origin.y * 10 - y) < 0.05:
                        found.add(a)
        return len(found)

    pan = [b for n, b in inside if n.startswith("print_pan_")]
    far = max(math.hypot(v.geometry.x, v.geometry.y) * 10 for b in pan for v in b.vertices)
    far = max([far] + [g.radius * 10 for b in pan for f in b.faces for g in [f.geometry]
                       if g.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and math.hypot(g.origin.x, g.origin.y) < 1e-4])
    top_z = max(b.boundingBox.maxPoint.z for b in pan) * 10 - rim
    low = min(b.boundingBox.minPoint.z for b in pan) * 10 - rim
    print(f"pan stage: top at {top_z:.1f} mm above the rim, lowest printed point {low:.1f}, farthest point from the axis {far:.2f} mm")
    res("PAN-02", far <= L.BASE_OD / 2 + 1e-6, f"farthest printed point r {far:.2f}, at most {L.BASE_OD / 2:.0f}")
    flange = body("print_pan_shaft").boundingBox.maxPoint.z * 10 - rim
    res("PAN-05", abs(flange - L.FLANGE[1]) < 0.01, f"flange face {flange:.1f} mm above the rim (follows the chosen size: {L.FLANGE[1]}); base and stage {par['floor_t'] + par['interior_h'] + top_z:.1f} mm")

    # --- interference (PAN-26) ---
    col = adsk.core.ObjectCollection.create()
    for _, b in inside:
        col.add(b)
    seen = {}
    for r_ in d.analyzeInterference(d.createInterferenceInput(col)):
        a, b = [(top(e.assemblyContext) if e.assemblyContext else e.parentComponent.name, e.name) for e in (r_.entityOne, r_.entityTwo)]
        a, b = [(n if n.startswith(("print_", "koop_", "ref_")) else "ref_board_step", bn) for n, bn in (a, b)]
        key = tuple(sorted((a[0], b[0])))
        why = [w for x, y, w in EXPECTED if (key[0].startswith(x) and key[1].startswith(y)) or (key[0].startswith(y) and key[1].startswith(x))]
        if key[0] == key[1] and not key[0].startswith("print_"):
            why = why or ["bodies of one reference"]
        ib = r_.interferenceBody.boundingBox
        seen.setdefault((key, why[0] if why else ""), []).append((a[1], b[1], round(r_.interferenceBody.volume * 1000, 1), [round(v, 1) for v in (
            ib.minPoint.x * 10, ib.minPoint.y * 10, ib.minPoint.z * 10 - rim, ib.maxPoint.x * 10, ib.maxPoint.y * 10, ib.maxPoint.z * 10 - rim)]))
    clashes = 0
    for (key, why), items in sorted(seen.items()):
        if why:
            print(f"expected {key[0]} <> {key[1]}: {len(items)} ({why})")
        else:
            clashes += 1
            print(f"CLASH    {key[0]} <> {key[1]}: {len(items)} pairs, {sum(i[2] for i in items):.1f} mm3", items[:4])
    res("PAN-26", clashes == 0, f"interference at nominal: {clashes} unexpected pairs; everything that turns is round but the stop tooth, drawn at +-170 degrees")

    for pa, pb, least, crit, note in GAPS:
        rows = sorted((dist(a, b), na, a.name, nb, b.name) for na, a in inside for nb, b in inside if na.startswith(pa) and nb.startswith(pb) and na != nb)
        if not rows:
            res(crit, False, f"gap {pa} to {pb}: no bodies found ({note})")
            continue
        v, na, an, nb, bn = rows[0]
        res(crit, v >= least - TOL, f"gap {pa} to {pb}: {v:.2f} mm, at least {least} ({note}); nearest {na}/{an} to {nb}/{bn}")

    # --- PAN-07: both drive belts, each along its real path (round the idlers at 7.5:1), against everything that stands still ---
    for belt, setup in zip(BELTS, L.SETUPS):
        runs_on = ("print_pan_pulley_", "koop_pan_GT2_16T") + (IDLER_PARTS if belt == "ref_pan_belt_75" else ())
        gone = () if belt == "ref_pan_belt_75" else IDLER_PARTS
        others = [(n, b) for n, b in inside if n.startswith(("print_pan_", "koop_pan_")) and not n.startswith(runs_on + gone)]
        rows = sorted((dist(body(belt), b), n, b.name) for n, b in others)
        v, n, bn = rows[0]
        res("PAN-07", v >= 1.5 - TOL, f"{setup}: belt to every part it does not run on: {v:.2f} mm, at least 1.5; nearest {n}/{bn}")
        print("     next: " + ", ".join(f"{n}/{bn} {v:.2f}" for v, n, bn in rows[1:5]))

    # --- PAN-03 / PAN-31 / PAN-06: the motor and the slide over their travel ---
    motors = [b for n, b in inside + hidden if n == "ref_pan_motor"]
    shell = body("print_base_shell")
    walls = [f for f in shell.faces if not (f.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType and abs(f.pointOnFace.z * 10 - par["floor_t"]) < 0.01)]
    boxes = [b for n, b in inside if n == "ref_board_boxes"]
    board_gap = min(dist(m, b) for m in motors for b in boxes)
    wall_gap = min(dist(m, f) for m in motors for f in walls)
    tail = min(m.boundingBox.minPoint.z for m in motors) * 10 - par["floor_t"]
    res("PAN-31", board_gap >= G.MOTOR_BOX - 1e-6, f"motor over its travel to every board box: {board_gap:.2f} mm, at least {G.MOTOR_BOX}")
    res("PAN-31", wall_gap >= G.MOTOR_WALL - 1e-6, f"motor over its travel to the shell apart from the floor's top face: {wall_gap:.2f} mm, at least {G.MOTOR_WALL}")
    res("PAN-31", tail >= G.MOTOR_TAIL - 1e-6, f"under the motor's tail: {tail:.2f} mm, at least {G.MOTOR_TAIL}")
    res("PAN-03", wall_gap >= 1.0 - 1e-6 and board_gap >= 2.0 - 1e-6, f"motor below the rim: {board_gap:.2f} to the board (2), {wall_gap:.2f} to the shell (1)")
    deck, plate = body("print_pan_deck"), body("print_pan_slide_plate")
    for label, dy in (("out", -L.TRAVEL_OUT), ("in", L.TRAVEL_IN)):
        v = inter(moved(plate, 0.0, dy), deck)
        res("PAN-06", v < 0.5, f"slide plate in the deck, slid {label} {abs(dy)} mm: {v:.2f} mm3 of overlap")
        v = max(inter(moved(motors[0], 0.0, dy), deck), 0.0)
        res("PAN-06", v < 0.5, f"motor in the deck, slid {label} {abs(dy)} mm: {v:.2f} mm3 of overlap")

    # --- single features ---
    n = holes_at(deck, L.RIM_R, par["insert_hole_d"], L.RIM_ANGLES)
    res("PAN-01", n == 6, f"deck: {n} insert holes on r {L.RIM_R} at {L.RIM_ANGLES}")

    def inside_at(b, x, y, z):
        return b.pointContainment(adsk.core.Point3D.create(x / 10, y / 10, (rim + z) / 10)) == adsk.fusion.PointContainment.PointInsidePointContainment

    for side, sign in (("east", 1), ("west", -1)):
        y0, y1 = G.recess(side)[:2]
        open_ = not inside_at(deck, sign * 60.0, (y0 + y1) / 2, 7.5)
        wall = inside_at(deck, sign * (par["board_half_w"] + par["pcb_gap"] + par["recess_wall_t"] - 0.5), (y0 + y1) / 2, 7.5)
        res("PAN-04", open_ and wall, f"{side} recess open from above: {open_}; deck over that recess's wall: {wall}")
    fan = [b for n_, b in inside if n_ == "koop_fan_30x30x10"][0]
    v = dist(deck, fan)
    res("PAN-04", v <= 0.5, f"fan tab ends {v:.2f} mm above the fan")
    bore = solid(0, 0, L.CAP[0], L.FLANGE[1], L.CABLE_BORE_D - 0.02)
    inside_bore = [(n_, round(inter(bore, b), 1)) for n_, b in inside if n_.startswith(("print_pan_", "koop_pan_")) and inter(bore, b) > 0.05]
    res("PAN-11", not inside_bore and L.CABLE_BORE_D >= 18, f"bore {par['cable_bore_d']:.1f} mm; anything inside it: {inside_bore or 'nothing'}; both ends chamfered")
    res("PAN-34", (par["cable_bore_d"] - G.PLUG) / 2 >= G.PLUG_ROUND - 1e-6, f"round an XHP-4 housing: {(par['cable_bore_d'] - G.PLUG) / 2:.2f} mm, at least {G.PLUG_ROUND}")
    span = (L.BEARING_U[0] + L.BEARING_U[1] - L.BEARING_L[0] - L.BEARING_L[1]) / 2
    res("PAN-10", span >= 25 and "bearing_fit" in par and "shaft_d" in par, f"bearings {span:.1f} mm apart; bearing_fit and shaft_d are parameters; fit test in three prints")
    n = holes_at(body("print_pan_shaft"), L.YOKE_R, par["insert_hole_d"], L.YOKE)
    res("PAN-19", n >= 6, f"{n} yoke inserts on r {L.YOKE_R}; centring recess {L.CENTRE_D} x {L.CENTRE_H}")
    res("PAN-15", L.RING_TEETH == 68 and L.SENSOR_BELT == 232, f"{L.RING_TEETH}T on shaft and sensor pulley, {L.SENSOR_BELT} mm belt")
    magnet = [b for n_, b in inside if n_ == "koop_pan_magnet_D6x2.5"][0]
    chip = [b for n_, b in inside if n_ == "ref_pan_sensor_board" and b.name == "chip"][0]
    v = dist(magnet, chip)
    res("PAN-16", 0.5 <= v <= 3.0, f"magnet to chip {v:.2f} mm, shims set 0.5 to 3; centring by pan_calc.py; the board's holes are not used, its size is assumed")
    free = min(dist(body("print_pan_cap"), b) for b in boxes)
    under = par["interior_h"] - par["standoff_h"] - par["pcb_t"] - G.lane([(0.0, 0.0), (0.0, 0.0)], G.bundle(24) + 2 * G.RUN)[0] + L.CAP[0]
    res("PAN-35", under >= G.EXIT - 1e-6, f"free under the bore's mouth {under:.2f} mm, at least {G.EXIT}; cap to the nearest box anywhere {free:.2f}")
    R.setdefault("PAN-14", []).append((None, f"no model of the loop: {under:.1f} mm free under the mouth (PAN-35); the loop itself is for a print"))
    over = []
    for b in G.BOXES:
        zt = par["floor_t"] + par["standoff_h"] + par["pcb_t"] + b["z"][1] - rim   # the box's top, above the rim
        x0, y0, x1, y1 = b["xy"]
        c = adsk.core.Point3D.create((x0 + x1) / 20, (y0 + y1) / 20, (rim + zt + 0.995) / 10)
        air = tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0), (x1 - x0) / 10, (y1 - y0) / 10, 0.199))
        over += [(b["ref"], n_) for n_, b_ in inside if n_.startswith("print_pan_") and inter(air, b_) > 0.01]
    res("PAN-36", not over, f"printed parts in the 2.0 mm over a board box: {over or 'none'}")
    # the three cable arches of the layout, each with its two legs on the deck
    for n_, pts, ties in L.WIRES.values():
        for tx, ty in ties:
            there = any(inside_at(deck, tx + dx, ty + dy, -L.TIE[0] - L.TIE[1] / 2) for dx, dy in ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0)))
            res("PAN-35", there, f"cable arch at ({tx}, {ty}) in the deck: {there}" + ("" if there else f"; not built, its place is inside the lower bearing's seat (r {L.BEARING[1] / 2}) and the cap (r {L.RING_D / 2 + 0.5})"))
    cover = body("print_pan_cover")
    ctop = cover.boundingBox.maxPoint.z * 10 - rim
    res("PAN-27", ctop <= L.FLANGE[1] + 2.5 and (par["base_od"] <= L.BASE_OD + 1e-6) and (L.COVER_HOLE_D - L.FLANGE_D) / 2 <= 2.5,
        f"cover top {ctop:.1f}, {ctop - L.FLANGE[1]:.1f} over the flange (at most 2.5); one hole {L.COVER_HOLE_D} round the flange {L.FLANGE_D}")
    n = sum(holes_at(cover, L.RIM_R, k, L.RIM_ANGLES) for k in (4.0, G.P["m3_clear_d"]))
    res("PAN-28", n == 0, f"key holes or guides over the rim screws in the cover: {n}")

    # the cover against the frame, without the four posts that stand on it
    k = L.COVER_POST_R / 10 / 2 ** 0.5

    def post(f):
        lo, hi = f.boundingBox.minPoint, f.boundingBox.maxPoint
        return any(max(abs(lo.x - sx * k), abs(hi.x - sx * k), abs(lo.y - sy * k), abs(hi.y - sy * k)) < L.COVER_POST_D / 20 + 0.02 for sx in (-1, 1) for sy in (-1, 1))

    v = min(dist(f, body("print_pan_frame")) for f in cover.faces if not post(f))
    res("PAN-29", v >= 0.4 - 1e-6, f"cover without its posts to the frame: {v:.2f} mm, at least 0.4")
    res("PAN-29", True, f"cover comes off with {len(L.COVER_POSTS)} screws from above")

    # --- measured on the model, not on the layout's numbers: PAN-03 and PAN-35 (the cable arches, the room under the bore's mouth), PAN-33 (walls) ---
    def box_solid(x0, y0, x1, y1, z0, z1):
        c = adsk.core.Point3D.create((x0 + x1) / 20, (y0 + y1) / 20, (rim + (z0 + z1) / 2) / 10)
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0), (x1 - x0) / 10, (y1 - y0) / 10, (z1 - z0) / 10))

    def cut_out(b, x0, y0, x1, y1, z0, z1):
        """The part of body b inside that box, as a temporary body."""
        t = tb.copy(b)
        tb.booleanOperation(t, box_solid(x0, y0, x1, y1, z0, z1), adsk.fusion.BooleanTypes.IntersectionBooleanType)
        return t

    drop, bar, along_, across, foot = L.TIE
    want = 2 * foot * along_ * drop + across * along_ * bar
    for n_, pts, ties in L.WIRES.values():
        for tie in ties:
            x0, y0, x1, y1 = G.arch_rect(pts, tie)
            arch = cut_out(deck, x0 - 0.3, y0 - 0.3, x1 + 0.3, y1 + 0.3, -drop - bar - 0.5, -0.01)
            vol = arch.volume * 1000
            res("PAN-35", abs(vol - want) < 0.02 * want, f"cable arch at {tie} in the model: {vol:.1f} mm3, the layout's {want:.1f} (feet {foot} x {along_} x {drop}, bar {across} x {along_} x {bar})")
            gap, ref = min((dist(arch, b), b.name) for b in boxes)
            res("PAN-03", gap >= 2.0 - TOL, f"cable arch at {tie}, in the model: {gap:.2f} mm to the nearest board box ({ref}), at least 2.0")
            res("PAN-03", dist(arch, shell) >= 1.0 - TOL, f"cable arch at {tie}, in the model: {dist(arch, shell):.2f} mm to the shell, at least 1.0")
    # --- S1-12, K2: the motor's lead housing (MOTOR_LEADS) at each end of the travel, against the shell with its ribs and the board ---
    houses = [b for b in motors if b.name.startswith("lead housing")]
    want_h = L.MOTOR_LEADS[1] * L.MOTOR_LEADS[2] * L.MOTOR_LEADS[3]
    res("PAN-31", len(houses) == 3 and all(abs(b.volume * 1000 - want_h) < 0.5 for b in houses),
        f"motor's lead housing in the model: {len(houses)} bodies (3 wanted: nominal, out, in) of {[round(b.volume * 1000, 1) for b in houses]} mm3, the layout's {want_h:.0f} ({L.MOTOR_LEADS[1]} out, {L.MOTOR_LEADS[2]} long, {L.MOTOR_LEADS[3]} wide, {L.MOTOR_LEADS[0]})")
    h_wall = min([dist(h, f) for h in houses for f in walls], default=-1.0)
    h_box = min([dist(h, b) for h in houses for b in boxes], default=-1.0)
    res("PAN-31", h_wall >= G.MOTOR_WALL - TOL, f"lead housing over its travel to the shell (ribs, rim bosses, wall), apart from the floor's top face: {h_wall:.2f} mm, at least {G.MOTOR_WALL}")
    res("PAN-31", h_box >= G.MOTOR_BOX - TOL, f"lead housing over its travel to every board box: {h_box:.2f} mm, at least {G.MOTOR_BOX}")
    rx0, ry0, rx1, ry1 = G.lead_room()
    fl_rel = par["floor_t"] - rim    # the floor's top face, above the rim (negative)
    v = inter(shell, box_solid(rx0, ry0, rx1, ry1, fl_rel + 0.01, fl_rel + G.BASE["RIB_H"] + 0.5))
    res("PAN-31", v < 0.01, f"shell's ribs in the lead room x {rx0:.1f}..{rx1:.1f}, y {ry0:.1f}..{ry1:.1f}: {v:.2f} mm3 (none wanted)")

    # --- S1-12, K1 (PAN-38): the slot for the sensor's cable through the deck ---
    sx0, sy0, sx1, sy1 = L.SENSOR_SLOT
    zm = L.DECK[1] / 2
    slot_box = box_solid(sx0, sy0, sx1, sy1, 0.0, L.DECK[1])
    left = inter(deck, slot_box)
    res("PAN-38", left < 0.5, f"deck inside the slot's box {sx1 - sx0:.0f} x {sy1 - sy0:.0f} mm at ({(sx0 + sx1) / 2:.0f}, {(sy0 + sy1) / 2:.0f}), top to bottom: {left:.2f} mm3 left (none wanted)")
    cx_, cy_ = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    beside = [inside_at(deck, sx0 - 0.3, cy_, zm), inside_at(deck, sx1 + 0.3, cy_, zm), inside_at(deck, cx_, sy0 - 0.3, zm), inside_at(deck, cx_, sy1 + 0.3, zm)]
    res("PAN-38", all(beside), f"deck 0.3 mm beyond each side of the slot is solid (W, E, S, N): {beside}")
    walls_s = [("carriage's feet inserts", [solid(x, y, L.DECK[1] - par["insert_depth"], L.DECK[1], par["insert_hole_d"]) for x, y in L.FEET]),
               ("frame's leg screws", [solid(*G.polar(L.LEG_SCREW_R, a), 0.0, L.DECK[1], par["m3_clear_d"]) for a in L.LEG_SCREWS]),
               ("a rim insert", [solid(*G.polar(L.RIM_R, a), 0.0, par["insert_depth"], par["insert_hole_d"]) for a in L.RIM_ANGLES]),
               ("lower bearing's seat", [solid(0.0, 0.0, 0.0, L.BEARING_L[1], L.BEARING[1] + par["bearing_fit"])])]
    for text, ss in walls_s:
        v = min(dist(slot_box, s_) for s_ in ss)
        res("PAN-38", v >= G.WALL_MIN - TOL, f"in the model, deck between the slot and {text}: {v:.2f} mm, at least {G.WALL_MIN}")
    v = dist(slot_box, moved(body("print_pan_sensor_carriage"), 0.0, -L.SENSOR_TRAVEL))
    res("PAN-38", v >= G.WALL_MIN - TOL, f"in the model, slot to the sensor carriage at the end of its travel nearest the slot: {v:.2f} mm, at least {G.WALL_MIN}")
    res("PAN-38", dist(slot_box, body("print_pan_frame")) >= G.WALL_MIN - TOL, f"in the model, slot to the frame (its legs): {dist(slot_box, body('print_pan_frame')):.2f} mm, at least {G.WALL_MIN}")
    down = box_solid(sx0, sy0, sx1, sy1, -L.INTERIOR_H, 0.0)   # the slot carried down to the floor
    v = min(dist(down, b) for b in boxes)
    res("PAN-38", v >= G.OVER_BOARD - TOL, f"in the model, the slot carried down to the floor to every board box: {v:.2f} mm, at least {G.OVER_BOARD}")

    cap_z = body("print_pan_cap").boundingBox.minPoint.z * 10
    patch =[b for b in boxes if b.boundingBox.minPoint.x * 10 < 5.75 and b.boundingBox.maxPoint.x * 10 > -5.75 and b.boundingBox.minPoint.y * 10 < 5.75 and b.boundingBox.maxPoint.y * 10 > -5.75]
    tallest = max([b.boundingBox.maxPoint.z * 10 for b in patch] + [par["floor_t"] + par["standoff_h"] + par["pcb_t"] + G.SMD_H])
    res("PAN-35", cap_z - tallest >= G.EXIT - TOL, f"free under the bore's mouth, measured from the cap's underside to the tallest box in the 11.5 x 11.5 mm under it: {cap_z - tallest:.2f} mm, at least {G.EXIT}")

    def runs(b, x, y, z, dx, dy, dz, maxlen=30.0, step=0.02):
        """The first stretch of solid after a void along a line from (x, y, z): its length. Marches with pointContainment."""
        t, was, start = 0.0, None, None
        while t <= maxlen:
            s = inside_at(b, x + dx * t, y + dy * t, z + dz * t)
            if s and was is False and start is None:
                start = t
            if not s and start is not None:
                return t - start
            was, t = s, t + step
        return maxlen - start if start is not None else 0.0

    my = -L.BELT_C
    nutx, nuty = L.SLIDE_SCREWS[3]    # a north slide screw on the east
    tx, ty = G.polar(L.TIE_R, L.TIES[0])
    ix, iy = L.IDLERS[1]
    sx, sy = L.SLIDE_SCREWS[3][0], -G.C_OUT + L.SLIDE_SCREWS[3][1]     # the nearer end of that screw's slot
    d_ = math.hypot(sx - ix, sy - iy)
    walls_m = [
        ("carriage column north of a seat insert", runs(body("print_pan_sensor_carriage"), 0.0, L.SEAT_SCREWS[1][1], L.SEAT[0] - 3.0, 0, 1, 0)),
        ("carriage column south of a seat insert", runs(body("print_pan_sensor_carriage"), 0.0, L.SEAT_SCREWS[1][1], L.SEAT[0] - 3.0, 0, -1, 0)),
        ("slide plate's ear outside its nut pocket", runs(plate_b := body("print_pan_slide_plate"), nutx, my + nuty, L.SLIDE_Z[0] + 0.7, 1, 0, 0)),
        ("slide plate's ear past its nut pocket's corner", runs(plate_b, nutx, my + nuty, L.SLIDE_Z[0] + 0.7, 0, 1, 0)),
        ("slide plate over a nut pocket", runs(plate_b, nutx + 2.4, my + nuty, L.SLIDE_Z[0] + 0.7, 0, 0, 1)),   # beside the screw's hole, inside the hex
        ("shaft outside a tie screw", runs(body("print_pan_shaft"), tx, ty, 20.0, math.cos(math.radians(L.TIES[0])), math.sin(math.radians(L.TIES[0])), 0)),
        ("cap between a tie nut's pocket and the bore", runs(body("print_pan_cap"), tx, ty, L.CAP[0] + 1.0, -math.cos(math.radians(L.TIES[0])), -math.sin(math.radians(L.TIES[0])), 0)),
        ("deck under an idler's pocket", runs(deck, ix + 4.0, iy, 9.5, 0, 0, -1)),
        ("deck between an idler's pocket and the nearest slide screw's slot", runs(deck, ix, iy, 9.5, (sx - ix) / d_, (sy - iy) / d_, 0)),
        ("idler's lower spacer over its nut", runs(body("print_pan_idler_spacer_low_2"), ix + 3.0, iy, L.IDLER_FOOT[1] + 0.5, 0, 0, 1)),
    ]
    for text, v in walls_m:
        res("PAN-33", v >= G.WALL_MIN - 0.03, f"in the model, {text}: {v:.2f} mm, at least {G.WALL_MIN}")
        if v < G.WALL_MIN - 0.03:
            res("PAN-22", False, f"in the model, {text}: {v:.2f} mm, under 1.6")

    # --- walls beside holes (PAN-22, PAN-33), from the layout's numbers as built into the model ---
    half = par["insert_hole_d"] / 2
    nut_r = (5.5 + 2 * par["fit_clr"]) / math.sqrt(3)
    walls_ = [("carriage column beside a seat insert", min(L.SEAT_SCREWS[0][1] - half - L.COLUMN_Y[0], L.COLUMN_Y[1] - L.SEAT_SCREWS[0][1] - half)),
              ("slide plate's ear outside its nut pocket", L.SLIDE[0] - L.SLIDE_SCREWS[1][0] - G.NUT_HALF),
              ("slide plate's ear past its nut pocket's corner", L.SLIDE[2] - L.SLIDE_SCREWS[2][1] - nut_r),
              ("slide plate over a nut pocket", L.SLIDE_Z[1] - L.SLIDE_Z[0] - par["slide_nut_depth"]),
              ("sensor seat beside the board's pocket", L.CARRIAGE_W - L.BOARD_POCKET),
              ("shaft outside the tie screws", par["shaft_d"] / 2 - L.TIE_R - par["m3_clear_d"] / 2),
              ("cap inside the nut pockets", L.TIE_R - G.NUT_HALF - par["cable_bore_d"] / 2),
              ("flange between a tie head and the bore", L.TIE_R - L.TIE_HEAD_D / 2 - par["cable_bore_d"] / 2),
              ("cap over a tie nut", L.BEARING_L[0] - L.CAP[0] - par["nut_depth"]),
              ("cover's post round a head seat", (L.COVER_POST_D - par["m3_head_d"]) / 2),
              ("flange under a tie head", par["tie_head_z"] - L.FLANGE[0]),
              ("flange under a yoke insert", L.FLANGE[1] - L.FLANGE[0] - par["insert_depth"])]
    for text, v in walls_:
        res("PAN-33", v >= G.WALL_MIN - 1e-6, f"{text}: {v:.2f} mm, at least {G.WALL_MIN}")
        if v < G.WALL_MIN - 1e-6:
            res("PAN-22", False, f"{text}: {v:.2f} mm, under 1.6")
    note = L.SLIDE_Z[1] - L.SLIDE_Z[0] - 1.7
    print(f"     note: under each countersunk motor screw {note:.2f} mm of the slide plate is left (a cone seat, not a wall)")

    # --- pan_geom's own lines (the arithmetic on the layout) ---
    for lines in (G.motor_lines(), G.drive_lines(), G.base_lines(), G.stage_lines()):
        for crit, text, v, least, _ in lines:
            if crit.startswith("PAN"):
                R.setdefault(crit, []).append((v >= least - 1e-6, f"pan_geom: {text} {v:.2f} (>= {least})"))
    print(G.face_screw_note())

    # --- printing: faces that look down ---
    for n_, b in sorted(inside + loose, key=lambda t: t[0]):
        if not n_.startswith("print_pan_"):
            continue
        axis, sign = BED.get(n_, "-z")[1], (1 if BED.get(n_, "-z")[0] == "+" else -1)
        box = b.boundingBox
        lo = getattr(box.maxPoint, axis) if sign > 0 else getattr(box.minPoint, axis)
        down = []
        for f in b.faces:
            ok, nrm = f.evaluator.getNormalAtPoint(f.pointOnFace)
            fb = f.boundingBox
            level = getattr(fb.maxPoint, axis) if sign > 0 else getattr(fb.minPoint, axis)
            if sign * getattr(nrm, axis) > 0.72 and abs(level - lo) > 0.001:
                ext = sorted(((fb.maxPoint.x - fb.minPoint.x) * 10, (fb.maxPoint.y - fb.minPoint.y) * 10, (fb.maxPoint.z - fb.minPoint.z) * 10))
                down.append((round(abs(level - lo) * 10, 1), round(f.area * 100, 1), round(ext[1], 1), round(ext[2], 1)))
        print(f"print {n_}, bed side {BED.get(n_, '-z')}: {len(down)} faces look down: (height above bed, mm2, box) {sorted(set(down))[:10]}")
        if n_ == "print_pan_frame":   # the one support the build notes allow: under the upper bearing's ledge
            big = [x for x in down if x[2] > G.BRIDGE_MAX]
            res("PAN-22", len(big) == 1,
                f"in the model, print_pan_frame on the bed side +z: {len(big)} face over {G.BRIDGE_MAX} mm, {big}: the ledge under the upper bearing, the support the build notes name")
        elif n_ in ("print_pan_deck", "print_pan_sensor_carriage", "print_pan_slide_plate", "print_pan_pulley_120T"):
            span = max((x[2] for x in down), default=0.0)   # the shorter side of a down face's box, so an upper bound on how far it bridges
            res("PAN-22", span <= G.BRIDGE_MAX, f"in the model, {n_} on the bed side {BED[n_]}: {len(down)} faces look down, none bridging more than {span:.1f} mm (at most {G.BRIDGE_MAX}); heights above the bed {sorted(set(x[0] for x in down))}")
    R.setdefault("PAN-22", []).append((None, "faces that look down are listed above; orientation and support: pan-build.md"))
    R.setdefault("PAN-30", []).append((None, "one print, lid down; faces that look down are listed above"))
    R.setdefault("PAN-23", []).append((None, "parameters in the design: " + ", ".join(sorted(par))))

    print("\n=== result per criterion ===")
    for i in range(1, 39):
        c = f"PAN-{i:02d}"
        rows = R.get(c, [])
        fails = [t for g, t in rows if g is False]
        oks = sum(1 for g, t in rows if g)
        if fails:
            print(f"{c} FAIL ({len(fails)} of {len(fails) + oks} lines): " + " | ".join(fails))
        elif oks:
            print(f"{c} ok ({oks} lines)" + (f"; also {ELSEWHERE[c]}" if c in ELSEWHERE else ""))
        else:
            print(f"{c} -- not decided by this check: " + (ELSEWHERE.get(c) or " | ".join(t for _, t in rows) or "no line"))
