#!/usr/bin/env python3
"""Block model of the tilt stage's outer form E on the base and the pan stage, for the owner to judge (specs/modules/tilt.md, TLT-43 f).
Outer form only: no mechanism, no checks, no STL.

  python3 mechanica/tilt/build_form_e.py base    # a NEW Fusion document with the base and the pan stage (build_pan.py), tagged; lists what is in it
  python3 mechanica/tilt/build_form_e.py form    # the blocks in that document, in two variants (again: the old blocks go first)
  python3 mechanica/tilt/build_form_e.py views   # pictures into export/form_e/, a set per variant
  python3 mechanica/tilt/build_form_e.py base5 | form5 | views5   # the fifth pass: the arm's back as a lid, variants A and B, in its own new document; pictures into export/form_e5/
  python3 mechanica/tilt/build_form_e.py sweep   # no Fusion: the bracket, camera and lens tilted from -90 to +90 degrees against arm and sole

Every rotating joint is a disc with a shadow gap: the sole over the base, and the tilt axis's disc at the arm's head.
Sole and arm are one body, with one edge break on every outer edge; the fixed joint between them shows no gap.
proud:  the disc stands a shadow gap before the arm's inner face.
inlaid: the disc lies in a round pocket in the arm's head, its outer face level with the arm's face.
Nothing is saved: the owner saves. The same file runs inside Fusion (HERE set by the caller) and as the client that sends it there.
"""
import math
import os
import sys

if __name__ != "__main__":
    import adsk.core
    import adsk.fusion
else:
    HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # noqa: F821 (set by the caller inside Fusion)
import importlib
import tilt_geom as tg

tg = importlib.reload(tg)

R_BASE, XI, HALF = 82.5, 15.0, 45.0           # the base's cylinder; the arm's inner face from the pan axis (the thicker arm, tilt.md); its half width and its head's radius
GAP = 1.5                                     # the shadow gap of both rotating joints: sole over the pan cover, tilt disc at the arm (behind it and, inlaid, round it)
EDGE = 1.5                                    # the chamfer on every outer edge of sole, arm and tilt disc
DISC_T, SUNK = 16.0, 8.0                      # the tilt axis's disc of 2 * HALF: its thickness, and how deep the clamp of 14 sits in it (its jaws 6 proud)
LENS = (70.0, 75.0)                           # ASSUMED, for the picture only: a lens of 70 mm, 75 long, central on the camera
SHOWN = ("print_base_shell", "print_pan_deck", "print_pan_cover")    # what of base and pan stage stays visible: what one sees from outside
DARK = ("Plastic - Matte (Black)", "ABS (Black)", "Black")
BRACKET = ("Paint - Enamel Glossy (Black)", "Plastic - Glossy (Black)")   # black: the library has no black anodised, and a dark metal shows flat black in the viewport
VARIANTS = ("proud", "inlaid")
LIP = 22.0                                    # inlaid: the arm's face ends this far below the tilt axis, where the pocket leaves it 4 mm wide; above it the disc is the head's front
FIVE = ("A", "B")                             # the fifth pass's lid: A four countersunk screws on the back, B hooked under the head with two screws low (tilt_geom LID_BOSS)
SEAM, LID_W = 0.4, 43.6                       # the lid's seam as drawn, and the lid's half width and head radius: the seam lies on the inner edge of the arm's own chamfer
UNDER = 2.1 + GAP                             # the sole's underside: the pan cover's top is 2.1 mm above the flange's face (build_pan.py COVER, FLANGE)
SHAPE = None                                  # build_form6.py's column: its own arm(tools, za), outer(x, y, z) and slab(tools, w, zb) in place of form E's, built by form( (and, optionally, its own sole(tools))


def stack(v):
    """Along the tilt axis, y from the pan axis: the disc's outer face, the clamp's far face, the bracket's face in the jaws, the camera's near side."""
    d1 = XI if v == "inlaid" else XI - GAP - DISC_T
    far = d1 + SUNK - tg.CLAMP[2]
    by = far + tg.BRACKET_SUNK
    return d1, far, by, by - tg.BRACKET[1] - tg.BRACKET_GAP


def movers(v):
    """What tilts, as boxes (x0, x1, y0, y1, z0, z1; z from the flange) and the lens as a rod along -x."""
    d1, far, by, near = stack(v)
    bw, bt, bu, bl = tg.BRACKET
    cw, cl, cb, ct = tg.CAMERA
    low = tg.H - cb - bt                       # the bracket's leg under the camera's base
    return {"bracket, upright leg": (-bw / 2, bw / 2, by - bt, by, low, low + bu),
            "bracket, leg under the camera": (-bw / 2, bw / 2, by - bl, by, low, low + bt),
            "camera envelope": (-cl / 2, cl / 2, near - cw, near, tg.H - cb, tg.H + ct)}, (-cl / 2, near - cw / 2, LENS)


def sweep():
    """The smallest distance of each tilting part to the arm and to the sole over a tilt of -90 to +90 degrees, by sampled points (2 mm apart or closer)."""
    H = tg.H

    def to_fixed(x, y, z):
        sole = math.hypot(max(math.hypot(x, y) - R_BASE, 0), max(z - tg.FOOT_TOP, 0))           # the sole and the base under it
        dy = max(XI - y, 0)                                                                      # the arm: its shaft up to the axis, and its head
        shaft = math.sqrt(max(abs(x) - HALF, 0) ** 2 + dy ** 2 + max(z - H, 0) ** 2)
        return math.sqrt(dy ** 2 + max(math.hypot(x, z - H) - HALF, 0) ** 2 if z > H else shaft ** 2), sole

    def span(a, b):
        n = max(2, int(abs(b - a) / 2) + 1)
        return [a + (b - a) * i / (n - 1) for i in range(n)]

    for v in VARIANTS:
        boxes, (lx, ly, (ld, ll)) = movers(v)
        parts = {n: [(x, y, z) for x in span(b[0], b[1]) for y in span(b[2], b[3]) for z in span(b[4], b[5])
                     if x in b[:2] or y in b[2:4] or z in b[4:]] for n, b in boxes.items()}
        parts["lens (ASSUMED %d x %d)" % LENS] = [(x, ly + ld / 2 * math.cos(t), H + ld / 2 * math.sin(t)) for x in span(lx, lx - ll) for t in [math.radians(k * 5) for k in range(72)]]
        d1, far, by, near = stack(v)
        print(f"{v}: disc's outer face {XI - d1:+.1f} mm before the arm's face, bracket's face {XI - by:.1f}, camera's near side {XI - near:.1f}; camera's centre {abs(near - tg.CAMERA[0] / 2):.1f} mm off the pan axis")
        for n, pts in parts.items():
            best = {}
            for a in range(-90, 91):
                c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
                for x, y, z in pts:
                    for what, dist in zip(("arm", "sole"), to_fixed(x * c + (z - H) * s_, y, H - x * s_ + (z - H) * c)):
                        if (dist, abs(a)) < best.get(what, (1e9, 0))[:2]:
                            best[what] = (dist, abs(a), a)
            print("  %-30s" % n + ";  ".join(f"{w} {dist:5.1f} mm at {a:+d} deg" if dist > 0 else f"{w}: MEETS it from {a:+d} deg" for w, (dist, _, a) in best.items()))


def look(names):
    """An appearance of the design, copied from Fusion's library when it is not there yet: the first of `names` that exists."""
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    lib = app.materialLibraries.itemByName("Fusion Appearance Library") or app.materialLibraries.itemByName("Fusion 360 Appearance Library")
    for n in names:
        try:                                   # itemByName raises on a name it does not know
            a = d.appearances.itemByName(n) or d.appearances.addByCopy(lib.appearances.itemByName(n), n)
        except RuntimeError:
            continue
        if a:
            return a
    print("no appearance found of", names)


def base():
    """Base and pan stage, as build_tilt.py builds them, then a list of what is there."""
    import types
    path = os.path.join(HERE, "..", "pan", "build_pan.py")
    m = types.ModuleType("build_pan")
    m.__dict__["HERE"] = os.path.dirname(path)
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), m.__dict__)
    m.build()
    info()


def info():
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    z0 = d.userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE
    print("flange face at z %.2f mm of the model" % z0)
    for o in d.rootComponent.occurrences:
        bb = o.boundingBox
        print("%-34s x %7.1f..%6.1f  y %7.1f..%6.1f  z above the flange %7.2f..%7.2f  %s" % (
            o.component.name, bb.minPoint.x * 10, bb.maxPoint.x * 10, bb.minPoint.y * 10, bb.maxPoint.y * 10, bb.minPoint.z * 10 - z0, bb.maxPoint.z * 10 - z0,
            "shown" if o.isLightBulbOn else "hidden"))


def form(five=False):
    if five:        # the fifth pass's sizes: the fourth's arm, the thin disc with the clamp on its face
        globals().update(XI=tg.FORM_XI, DISC_T=tg.DISC_T5, SUNK=tg.CLAMP_SUNK5)
    pre = "form_e5_" if five else "form_e_"
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    tb = adsk.fusion.TemporaryBRepManager.get()
    P3, V3 = adsk.core.Point3D, adsk.core.Vector3D
    UNION, DIFF, INTER = (adsk.fusion.BooleanTypes.UnionBooleanType, adsk.fusion.BooleanTypes.DifferenceBooleanType, adsk.fusion.BooleanTypes.IntersectionBooleanType)
    z0 = d.userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE
    H, TOP = tg.H, tg.FOOT_TOP

    for i in range(root.occurrences.count - 1, -1, -1):                        # the old blocks go first
        if root.occurrences.item(i).component.name.startswith(pre):
            root.occurrences.item(i).deleteMe()

    def wp(x, y, z):
        return P3.create(x / 10, y / 10, (z0 + z) / 10)

    def brick(x0, y0, za, x1, y1, zb):
        c = wp((x0 + x1) / 2, (y0 + y1) / 2, (za + zb) / 2)
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, V3.create(1, 0, 0), V3.create(0, 1, 0), abs(x1 - x0) / 10, abs(y1 - y0) / 10, abs(zb - za) / 10))

    def rod(a, b, dia):
        return tb.createCylinderOrCone(wp(*a), dia / 20, wp(*b), dia / 20)

    def both(a, b, op):
        tb.booleanOperation(a, b, op)
        return a

    def arm(za):
        """The arm's solid from za up: flat inner face, flat sides, the base's cylinder as its back, a half-cylinder about the tilt axis as its head."""
        plan = both(brick(-HALF, XI, za, HALF, R_BASE + 5, H + HALF + 5), rod((0, 0, za - 5), (0, 0, H + HALF + 10), 2 * R_BASE), INTER)
        side = both(brick(-HALF, XI - 5, za - 5, HALF, R_BASE + 5, H), rod((0, XI - 5, H), (0, R_BASE + 5, H), 2 * HALF), UNION)   # from before the face: form G's lies south of the pan axis
        return both(plan, side, INTER)

    def add(name, bodies):
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = name
        bf = occ.component.features.baseFeatures.add()
        bf.startEdit()
        for label, b in bodies:
            occ.component.bRepBodies.add(b, bf).name = label
        bf.finishEdit()
        return occ.component

    def smooth(edge, pt):
        n = [f.evaluator.getNormalAtPoint(pt)[1] for f in edge.faces]
        return len(n) == 2 and abs(n[0].dotProduct(n[1])) > 0.999

    def break_edges(comp, body, size, outer):
        """The same chamfer on every outer edge: outer(x, y, z of the edge's middle, mm above the flange)."""
        edges = adsk.core.ObjectCollection.create()
        for e in body.edges:
            ev = e.evaluator
            _, a, b = ev.getParameterExtents()
            _, pt = ev.getPointAtParameter((a + b) / 2)
            if outer(pt.x * 10, pt.y * 10, pt.z * 10 - z0) and not smooth(e, pt):
                edges.add(e)
        ci = comp.features.chamferFeatures.createInput2()
        ci.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, adsk.core.ValueInput.createByReal(size / 10), False)
        comp.features.chamferFeatures.add(ci)
        return edges.count

    def slab(w, zb):
        """The back's shell, as thick as the lid, inside a tombstone of half width w from zb up."""
        tomb = both(brick(-w, 0, zb, w, R_BASE + 5, H), rod((0, 0, H), (0, R_BASE + 5, H), 2 * w), UNION)
        ring = both(rod((0, 0, 0), (0, 0, H + HALF + 5), 2 * R_BASE + 10), rod((0, 0, -1), (0, 0, H + HALF + 6), 2 * (R_BASE - tg.LID_T)), DIFF)
        return both(tomb, ring, INTER)

    for v in (FIVE if five else VARIANTS):
        d1, far, by, near = stack("proud" if five else v)
        screws = []
        inlaid = v == "inlaid"
        # sole and arm, one body: the disc with its boss through the lid's hole onto the flange, and the arm on it. Outer edges: the rim, and the arm's own above the sole
        tools = (brick, rod, both, UNION, DIFF, INTER)
        body = SHAPE["arm"](tools, TOP - 1.0) if SHAPE else arm(TOP - 1.0)
        if inlaid:      # the pocket: a shadow gap round the disc and behind it; it is wider than the arm, so above LIP the disc is the head's front
            deep = XI + DISC_T + GAP
            body = both(body, both(rod((0, XI - 1, H), (0, deep, H), 2 * (HALF + GAP)), brick(-HALF - 5, XI - 1, H - LIP, HALF + 5, deep, H + HALF + 5), UNION), DIFF)
        pocket = lambda x, y, z: inlaid and y < XI + DISC_T + GAP + 0.01 and abs(math.hypot(x, z - H) - HALF - GAP) < 0.01
        outer = lambda x, y, z: not pocket(x, y, z) and (abs(math.hypot(x, y) - R_BASE) < 0.01 or (z > TOP + 0.01 and (abs(abs(x) - HALF) < 0.01 or abs(y - XI) < 0.01 or z > H + 0.01)))
        outer, cut = (SHAPE["outer"], lambda w, zb: SHAPE["slab"](tools, w, zb)) if SHAPE else (outer, slab)
        sole = SHAPE["sole"](tools) if SHAPE and "sole" in SHAPE else both(rod((0, 0, UNDER), (0, 0, TOP), 2 * R_BASE), rod((0, 0, 0), (0, 0, UNDER), 62.8), UNION)
        c = add(f"{pre}{v}_{'tmp' if five else 'body'}", [("sole of 165 and arm", both(sole, body, UNION))])
        print(f"{v}: sole and arm: chamfer {EDGE} mm on {break_edges(c, c.bRepBodies.item(0), EDGE, outer)} edges")

        if five:        # the chamfered body, cut into arm and lid; the wire port in the arm's face where the bay's door was
            full = tb.copy(c.bRepBodies.item(0))
            lid = both(tb.copy(full), cut(LID_W - SEAM, TOP + SEAM), INTER)
            rest = both(both(full, cut(LID_W, TOP), DIFF), rod((tg.PORT5[0], XI - 1, tg.PORT5[1]), (tg.PORT5[0], XI + 2, tg.PORT5[1]), tg.PORT5[2]), DIFF)
            for x, z in tg.LID_BOSS[v]:
                at = lambda r: (x / R_BASE * r, math.sqrt(R_BASE ** 2 - x * x) / R_BASE * r, z)
                lid = both(lid, rod(at(R_BASE - 1.0), at(R_BASE + 1.0), 6.4), DIFF)
                screws.append(("M3 countersunk, lid", rod(at(R_BASE - 2.5), at(R_BASE - 0.4), 5.6)))
            for i in range(root.occurrences.count - 1, -1, -1):
                if root.occurrences.item(i).component.name == f"{pre}{v}_tmp":
                    root.occurrences.item(i).deleteMe()
            add(f"{pre}{v}_body", [("sole of 165 and arm", rest)])
            add(f"{pre}{v}_lid", [("back lid", lid)])
            print(f"{v}: lid {tg.LID_T} mm, seam {SEAM} mm at half width {LID_W}, {len(tg.LID_BOSS[v])} screws on the back")

        # the tilt axis: one disc as wide as the arm's head, the clamp sunk in its outer face
        clamp = lambda: brick(-tg.CLAMP[1] / 2, far, H - tg.CLAMP[0] / 2, tg.CLAMP[1] / 2, d1 + SUNK, H + tg.CLAMP[0] / 2)
        disc_b = both(rod((0, d1, H), (0, d1 + DISC_T, H), 2 * HALF), clamp(), DIFF) if SUNK else rod((0, d1, H), (0, d1 + DISC_T, H), 2 * HALF)
        if five:
            for x, z in tg.DISC_SCREWS:
                disc_b = both(disc_b, rod((x, d1 - 1, H + z), (x, d1 + 1.0, H + z), 6.4), DIFF)
                screws.append(("M3 countersunk, disc", rod((x, d1 + 0.4, H + z), (x, d1 + 2.5, H + z), 5.6)))
        c = add(f"{pre}{v}_disc", [("tilt disc of %.0f" % (2 * HALF), disc_b)])
        print(f"{v}: tilt disc {DISC_T} mm thick; chamfer {EDGE} mm on "
              f"{break_edges(c, c.bRepBodies.item(0), EDGE, lambda x, y, z: abs(math.hypot(x, z - H) - HALF) < 0.01)} edges; the clamp {SUNK} mm in it, {tg.CLAMP[2] - SUNK} proud")
        add(f"{pre}{v}_clamp", [("clamp, 68 x 50 x 14", clamp())] + ([("knob (ASSUMED size)", rod((tg.CLAMP[1] / 2, far + tg.CLAMP[2] / 2, H), (tg.CLAMP[1] / 2 + tg.CLAMP_KNOB[1], far + tg.CLAMP[2] / 2, H), tg.CLAMP_KNOB[0]))] if five else []))
        if screws:
            add(f"{pre}{v}_screws", screws)
        boxes, (lx, ly, (ld, ll)) = movers(v)
        legs = [brick(b[0], b[2], b[4], b[1], b[3], b[5]) for n, b in boxes.items() if n.startswith("bracket")]
        add(f"{pre}{v}_bracket", [("L-bracket, aluminium (ASSUMED size)", both(legs[0], legs[1], UNION))])
        b = boxes["camera envelope"]
        add(f"{pre}{v}_camera", [("camera envelope, 125 wide (ASSUMED size)", brick(b[0], b[2], b[4], b[1], b[3], b[5])), ("lens (ASSUMED size)", rod((lx, ly, H), (lx - ll, ly, H), ld))])

    # how it looks: printed parts dark and matte like the base, the bracket black, the camera a ghost
    dark, black = look(DARK), look(BRACKET)
    for o in root.occurrences:
        n = o.component.name
        o.isLightBulbOn = n.startswith(SHOWN) or n.startswith(pre)
        ap = black if n.endswith("_bracket") else dark if n.startswith(("print_", pre)) and not n.endswith(("_camera", "_screws")) else None
        for b in o.bRepBodies:
            if ap:
                b.appearance = ap
            if n.endswith("_camera"):
                b.opacity = 0.3
    info()


VIEWS = {  # eye, target (mm of the model), up, orthographic
    "34_camera_side": ((-420, -470, 400), (0, -10, 170), (0, 0, 1), False),
    "34_arm_back": ((430, 470, 400), (0, 10, 170), (0, 0, 1), False),
    "front_along_lens": ((-900, -10, 160), (0, -10, 160), (0, 0, 1), True),
    "side_from_camera": ((0, -900, 160), (0, 0, 160), (0, 0, 1), True),
    "side_from_back": ((0, 900, 160), (0, 0, 160), (0, 0, 1), True),
    "above": ((0, -10, 900), (0, -10, 0), (0, 1, 0), True),
}


def views(five=False):
    pre = "form_e5_" if five else "form_e_"
    app = adsk.core.Application.get()
    root = adsk.fusion.Design.cast(app.activeProduct).rootComponent
    out = os.path.join(HERE, "export", "form_e5" if five else "form_e")
    os.makedirs(out, exist_ok=True)
    vp = app.activeViewport
    occ = {o.component.name: o for o in root.occurrences}
    for v in (FIVE if five else VARIANTS):
        for n, o in occ.items():
            if n.startswith(pre):
                o.isLightBulbOn = n.startswith(f"{pre}{v}_")
        for name, (eye, target, up, ortho) in list(VIEWS.items()) + ([("back_straight", ((0, 900, 95), (0, 0, 95), (0, 0, 1), True))] if five else []):
            for with_camera in ((False, True) if name.startswith("34_") else (name not in ("side_from_camera", "back_straight"),)):
                occ[f"{pre}{v}_camera"].isLightBulbOn = with_camera
                cam = vp.camera
                cam.isSmoothTransition = False
                cam.cameraType = adsk.core.CameraTypes.OrthographicCameraType if ortho else adsk.core.CameraTypes.PerspectiveCameraType
                cam.eye = adsk.core.Point3D.create(*[c / 10 for c in eye])
                cam.target = adsk.core.Point3D.create(*[c / 10 for c in target])
                cam.upVector = adsk.core.Vector3D.create(*up)
                cam.isFitView = True
                vp.camera = cam
                vp.refresh()
                f = f"{v}_{name}" + ("_camera" if with_camera and name.startswith("34_") else "") + ".png"
                vp.saveAsImageFile(os.path.join(out, f), 1600, 1200)
                print(f)


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(HERE, "..", "base"))
    import fusion_base as fb

    step = sys.argv[1] if len(sys.argv) > 1 else ""
    five = step.endswith("5")
    step = step.rstrip("5")
    TAG = ("ptz", "tilt_pass", "5-block" if five else "4-block")
    if step == "sweep":
        sweep()
        sys.exit()
    if step not in ("base", "form", "views"):
        sys.exit(__doc__)
    run = f"""
    g = {{'__name__': 'build_form_e', 'HERE': {HERE!r}}}
    path = os.path.join({HERE!r}, 'build_form_e.py')
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), g)
    g[{step!r}](*{() if step == "base" else (five,)!r})
"""
    head = "import adsk.core, adsk.fusion, os\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n"
    if step == "base":      # a new document; the owner's documents are not touched
        fb.run_script(head + f"""
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    assert app.activeDocument == doc and not doc.isSaved
    d = adsk.fusion.Design.cast(app.activeProduct)
    d.designType = adsk.fusion.DesignTypes.ParametricDesignType
    d.attributes.add(*{TAG!r})
""" + run)
    else:                   # only in the one unsaved document that `base` tagged
        fb.run_script(head + f"""
    mine = None
    for doc in app.documents:
        dd = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        a = dd and dd.attributes.itemByName({TAG[0]!r}, {TAG[1]!r})
        if not doc.isSaved and a and a.value == {TAG[2]!r}:
            mine = doc
    assert mine, 'no unsaved document built by build_form_e.py base is open'
    if app.activeDocument != mine:
        mine.activate()
    assert app.activeDocument == mine and not app.activeDocument.isSaved
""" + run)
