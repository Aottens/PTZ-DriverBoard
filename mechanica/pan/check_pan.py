"""Checks the pan stage on the base in the active Fusion design (specs/modules/pan.md, PAN-26). Run inside Fusion:
exec this file, then call check(). Prints one line per finding; changes nothing.
"""
import adsk.core
import adsk.fusion

LOOSE_FROM_X = 140.0   # mm: fit tests and loose copies stand beyond this, outside the assembly
# pairs that are meant to touch or overlap, with the reason
EXPECTED = [("ref_pan_belt", "koop_pan_F623", "the belt is drawn as the hull of its pulleys; the idlers push it inwards"),
            ("ref_pan_belt", "print_pan_pulley_120T", "the belt lies on its pulley"), ("ref_pan_belt", "koop_pan_GT2_16T", "the belt lies on its pulley"),
            ("ref_pan_belt", "print_pan_shaft", "the belt lies on its pulley"), ("ref_pan_belt", "print_pan_sensor_pulley", "the belt lies on its pulley"),
            ("ref_pan_stop_at_limits", "print_pan_stop_disc", "the same tooth, drawn at both ends of travel"),
            ("koop_pan_screws", "ref_pan_belt_drive", "the idlers' bolts stand inside the belt path that is drawn for the set-up without idlers"),
            ("koop_pan_cover_screws", "print_pan_cover", "a 0.2 mm skin under each head seat, drilled out after printing"),
            ("koop_insert", "print_base_shell", "inserts are drawn at the hole's size"), ("koop_M3x6", "ref_board_step", "screws pass through the board"),
            ("koop_M3x6", "koop_insert", "screws thread into the inserts"), ("ref_board_boxes", "ref_plugs_and_ports", "a plug in its jack"),
            ("ref_board_boxes", "ref_board_step", "check_fit's boxes round the same parts"), ("ref_board_step", "ref_board_step", "the board's own parts"),
            ("ref_board_boxes", "ref_board_boxes", "plug boxes side by side")]
# how each printed part lies on the bed: which way is down
BED = {"print_pan_cover": "+z", "print_pan_deck": "+z", "print_pan_frame": "+z", "print_pan_shaft": "+z", "print_pan_sensor_pulley": "+z", "print_pan_cap": "+z",
       "print_pan_idler_spacer_top_1": "+z", "print_pan_idler_spacer_top_2": "+z",
       "print_pan_sensor_carriage": "-x"}
# pairs whose smallest gap is a criterion: (a, b, at least, criterion)
GAPS = [("print_pan_", "ref_board_boxes", 2.0, "PAN-03"), ("print_pan_", "print_base_shell", 0.0, "PAN-03, the deck lies on the rim"),
        ("ref_pan_belt_drive", "print_pan_frame", 1.5, "PAN-07"), ("ref_pan_belt_drive", "print_pan_deck", 1.5, "PAN-07"),
        ("ref_pan_belt_drive", "print_pan_stop_disc", 1.5, "PAN-07"), ("ref_pan_belt_drive", "koop_pan_screws", 0.3, "PAN-07: screw heads under the belt"),
        # the sensor belt runs 0.8 mm above the plate and the carriage's arm; its hull is drawn 0.35 mm wider than the belt
        ("ref_pan_belt_sensor", "print_pan_frame", 0.5, "PAN-17, above the plate"), ("ref_pan_belt_sensor", "print_pan_sensor_carriage", 0.5, "PAN-17, above the arm"),
        ("ref_pan_belt_sensor", "print_pan_sensor_seat", 0.4, "PAN-17, under the seat"), ("ref_pan_belt_sensor", "koop_pan_screws", 1.5, "PAN-17"),
        ("ref_pan_belt_sensor", "ref_pan_belt_drive", 1.5, "PAN-17"), ("print_pan_shaft", "print_pan_sensor_seat", 1.0, "flange to seat"),
        ("print_pan_shaft", "print_pan_frame", 0.5, "shaft to frame"), ("print_pan_stop_disc", "print_pan_frame", 0.15, "disc to plate and legs"),
        ("print_pan_stop_disc", "print_pan_sensor_carriage", 0.5, "tooth under the carriage"), ("print_pan_pulley_120T", "print_pan_frame", 0.5, "pulley to the stop block and legs"),
        ("print_pan_pulley_120T", "print_pan_deck", 1.0, "pulley to deck"), ("print_pan_cap", "print_pan_deck", 0.5, "cap to deck"),
        ("koop_pan_screws", "print_pan_pulley_120T", 0.5, "screw heads to pulley"),
        ("koop_pan_magnet", "koop_pan_", 5.0, "PAN-16: steel near the magnet"), ("ref_pan_sensor_board", "print_pan_shaft", 1.0, "board to flange"),
        ("print_pan_sensor_pulley", "print_pan_shaft", 0.8, "sensor pulley under the flange"), ("print_pan_sensor_pulley", "print_pan_frame", 0.5, "its flange over the plate"),
        ("print_pan_sensor_pulley", "print_pan_sensor_seat", 0.5, "pulley under the seat"), ("koop_pan_screws", "print_pan_sensor_carriage", 0.0, "carriage screws"),
        ("print_pan_sensor_clamp", "print_pan_shaft", 1.0, "clamp to flange"),
        ("ref_pan_motor", "print_pan_", 0.0, "the motor in its pocket"),
        # the cover: its posts stand on the frame's plate; the rest of it against the frame is measured apart, below
        ("print_pan_cover", "print_pan_shaft", 1.5, "PAN-29: turning"), ("print_pan_cover", "print_pan_sensor_pulley", 1.5, "PAN-29: turning"),
        ("print_pan_cover", "print_pan_stop_disc", 1.5, "PAN-29: turning"), ("print_pan_cover", "print_pan_pulley_120T", 1.5, "PAN-29: turning"),
        ("print_pan_cover", "ref_pan_belt", 1.5, "PAN-29: belts"), ("print_pan_cover", "koop_pan_GT2_16T", 1.5, "PAN-29: turning"),
        ("print_pan_cover", "print_pan_sensor_carriage", 1.4, "PAN-29: 0.4 mm left after 1.0 mm of travel"),
        ("print_pan_cover", "print_pan_sensor_seat", 1.4, "PAN-29: moves with the carriage"), ("print_pan_cover", "print_pan_sensor_clamp", 1.4, "PAN-29: moves with the carriage"),
        ("print_pan_cover", "ref_pan_sensor_board", 1.4, "PAN-29: moves with the carriage"),
        ("print_pan_cover", "print_pan_deck", 0.4, "PAN-29: the posts set the height, not the rim"), ("print_pan_cover", "koop_pan_screws", 0.4, "PAN-29: screw heads under the cover"),
        ("print_pan_cover", "koop_pan_6806", 0.4, "PAN-29"), ("print_pan_cover", "print_pan_idler", 0.4, "PAN-29")]


def check():
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    tl = d.timeline
    bad = [tl.item(i).name for i in range(tl.count) if tl.item(i).healthState in (adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState, adsk.fusion.FeatureHealthStates.WarningFeatureHealthState)]
    print("timeline:", tl.count, "items, errors or warnings:", bad)

    def top(o):
        n = o.fullPathName.split("+")[0].split(":")[0]
        return n if n.startswith(("print_", "koop_", "ref_")) else "ref_board_step"

    inside, loose = [], []
    for o in root.allOccurrences:
        for b in o.bRepBodies:
            if b.isLightBulbOn:
                (loose if b.boundingBox.minPoint.x * 10 > LOOSE_FROM_X else inside).append((top(o), b))
    print("loose, outside the assembly:", sorted(set(n for n, _ in loose)))
    print("fit tests inside the assembly (must be none):", sorted(set(n for n, b in inside if n.startswith("print_") and "fit" in n)))
    rim = d.userParameters.itemByName("rim_z").value * 10
    pan = [b for n, b in inside if n.startswith("print_pan_")]
    r = max(max(abs(v) for v in (b.boundingBox.minPoint.x, b.boundingBox.maxPoint.x, b.boundingBox.minPoint.y, b.boundingBox.maxPoint.y)) for b in pan) * 10
    print("pan stage: top at %.1f mm above the rim, lowest printed point %.1f, widest half-extent %.1f mm" % (
        max(b.boundingBox.maxPoint.z for b in pan) * 10 - rim, min(b.boundingBox.minPoint.z for b in pan) * 10 - rim, r))

    col = adsk.core.ObjectCollection.create()
    for n, b in inside:
        col.add(b)
    seen = {}
    for res in d.analyzeInterference(d.createInterferenceInput(col)):
        a, b = [(top(e.assemblyContext) if e.assemblyContext else e.parentComponent.name, e.name) for e in (res.entityOne, res.entityTwo)]
        a, b = [(n if n.startswith(("print_", "koop_", "ref_")) else "ref_board_step", bn) for n, bn in (a, b)]   # the STEP's own sub-parts
        key = tuple(sorted((a[0], b[0])))
        why = [w for x, y, w in EXPECTED if (key[0].startswith(x) and key[1].startswith(y)) or (key[0].startswith(y) and key[1].startswith(x))]
        if key[0] == key[1] and not key[0].startswith("print_"):
            why = why or ["bodies of one reference"]
        ib = res.interferenceBody.boundingBox
        seen.setdefault((key, why[0] if why else ""), []).append((a[1], b[1], round(res.interferenceBody.volume * 1000, 1), [round(v, 1) for v in (
            ib.minPoint.x * 10, ib.minPoint.y * 10, ib.minPoint.z * 10 - rim, ib.maxPoint.x * 10, ib.maxPoint.y * 10, ib.maxPoint.z * 10 - rim)]))
    for (key, why), items in sorted(seen.items()):
        if why:
            print(f"expected {key[0]} <> {key[1]}: {len(items)} ({why})")
        else:
            print(f"CLASH    {key[0]} <> {key[1]}: {len(items)} pairs, {sum(i[2] for i in items):.1f} mm3", items[:4])

    mm = app.measureManager
    for pa, pb, least, what in GAPS:
        rows = sorted((mm.measureMinimumDistance(a, b).value * 10, na, a.name, nb, b.name) for na, a in inside for nb, b in inside if na.startswith(pa) and nb.startswith(pb) and na != nb)
        if rows:
            v, na, an, nb, bn = rows[0]
            print(f"{'ok  ' if v >= least - 1e-6 else 'FAIL'} gap {pa} to {pb}: {v:.2f} mm, at least {least} ({what}); nearest {na}/{an} to {nb}/{bn}")

    # the cover against the frame, without the four posts that stand on it (r 47 at 45, 135, 225, 315 degrees)
    cover, frame = [[b for n, b in inside if n == name][0] for name in ("print_pan_cover", "print_pan_frame")]
    k = 4.7 / 2 ** 0.5   # cm
    def post(f):
        lo, hi = f.boundingBox.minPoint, f.boundingBox.maxPoint
        return any(max(abs(lo.x - sx * k), abs(hi.x - sx * k), abs(lo.y - sy * k), abs(hi.y - sy * k)) < 0.5 for sx in (-1, 1) for sy in (-1, 1))
    v = min(mm.measureMinimumDistance(f, frame).value * 10 for f in cover.faces if not post(f))
    print(f"{'ok  ' if v >= 0.4 - 1e-6 else 'FAIL'} gap print_pan_cover without its posts to print_pan_frame: {v:.2f} mm, at least 0.4 (PAN-29)")

    for n, b in sorted(inside + loose, key=lambda t: t[0]):
        if not n.startswith("print_pan_"):
            continue
        axis, sign = BED.get(n, "-z")[1], (1 if BED.get(n, "-z")[0] == "+" else -1)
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
        print(f"print {n}, bed side {BED.get(n, '-z')}: {len(down)} faces look down: (height above bed, mm2, box) {sorted(set(down))[:8]}")
