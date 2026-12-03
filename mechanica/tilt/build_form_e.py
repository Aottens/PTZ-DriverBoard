#!/usr/bin/env python3
"""Block model of the tilt stage's outer form E on the base and the pan stage, for the owner to judge (specs/modules/tilt.md, TLT-43 f).
Outer form only: no mechanism, no checks, no STL.

  python3 mechanica/tilt/build_form_e.py base    # a NEW Fusion document with the base and the pan stage (build_pan.py), tagged; lists what is in it
  python3 mechanica/tilt/build_form_e.py form    # the blocks, in two variants, in that document (again: the old blocks go first)
  python3 mechanica/tilt/build_form_e.py views   # pictures into export/form_e/

Variant a: a 1.5 mm chamfer on every outer edge of sole and arm, the arm standing on the sole.
Variant b: a 1.0 mm chamfer, and a shadow gap between sole and arm as high as the gap between base and sole.
Nothing is saved: the owner saves. The same file runs inside Fusion (HERE set by the caller) and as the client that sends it there.
"""
import math
import os
import sys

if __name__ != "__main__":
    import adsk.core
    import adsk.fusion

    sys.path.insert(0, HERE)  # noqa: F821 (set by the caller)
    import importlib
    import tilt_geom as tg

    tg = importlib.reload(tg)
else:
    HERE = os.path.dirname(os.path.abspath(__file__))

R_BASE, XI, HALF = 82.5, 32.0, 45.0           # the base's cylinder; the arm's inner face from the pan axis (form_e.py); its half width and its head's radius
GAP = 1.5                                     # sole over the pan cover, all round; variant b repeats it between sole and arm
COVER_R, GROOVE = 39.0, 0.6                   # the belt cover: a disc about the tilt axis, shown by a groove
REVEAL = 2.0                                  # variant b: how deep the shadow gap under the arm is
LENS = (70.0, 75.0)                           # ASSUMED, for the picture only: a lens of 70 mm, 75 long, central on the camera
VARIANTS = {"a": (1.5, 0.0), "b": (1.0, GAP)}  # edge break, shadow gap under the arm
SHOWN = ("print_base_shell", "print_pan_deck", "print_pan_cover")    # what of base and pan stage stays visible: what one sees from outside
DARK, ALU = ("Plastic - Matte (Black)", "ABS (Black)", "Black"), ("Aluminum - Satin", "Aluminum")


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


def form():
    app = adsk.core.Application.get()
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
    tb = adsk.fusion.TemporaryBRepManager.get()
    P3, V3 = adsk.core.Point3D, adsk.core.Vector3D
    UNION, DIFF, INTER = (adsk.fusion.BooleanTypes.UnionBooleanType, adsk.fusion.BooleanTypes.DifferenceBooleanType, adsk.fusion.BooleanTypes.IntersectionBooleanType)
    z0 = d.userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE
    H, TOP, UNDER = tg.H, tg.FOOT_TOP, 2.1 + GAP                               # the pan cover's top is 2.1 mm above the flange's face (build_pan.py COVER, FLANGE)

    for i in range(root.occurrences.count - 1, -1, -1):                        # the old blocks go first
        if root.occurrences.item(i).component.name.startswith("form_e_"):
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

    def arm(inset, za):
        """The arm's solid from za up, its plan moved in by `inset`: flat inner face, flat sides, the base's cylinder as its back, a half-cylinder about the tilt axis as its head."""
        plan = both(brick(-HALF + inset, XI + inset, za, HALF - inset, R_BASE + 5, H + HALF + 5), rod((0, 0, za - 5), (0, 0, H + HALF + 10), 2 * (R_BASE - inset)), INTER)
        side = both(brick(-HALF, 0, za - 5, HALF, R_BASE + 5, H), rod((0, 0, H), (0, R_BASE + 5, H), 2 * HALF), UNION)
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

    on_arm = lambda x, y, z: not (y < XI + GROOVE + 0.01 and math.hypot(x, z - H) < COVER_R + 0.1) and (abs(abs(x) - HALF) < 0.01 or abs(y - XI) < 0.01 or abs(math.hypot(x, y) - R_BASE) < 0.01 or z > H + 0.01)
    on_rim = lambda x, y, z: abs(math.hypot(x, y) - R_BASE) < 0.01
    for v, (edge, gap) in VARIANTS.items():
        sole = both(rod((0, 0, UNDER), (0, 0, TOP), 2 * R_BASE), rod((0, 0, 0), (0, 0, UNDER), 62.8), UNION)   # the disc, and its boss through the lid's hole onto the flange
        c = add(f"form_e_{v}_sole", [("sole, disc of 165", sole)])
        n_sole = break_edges(c, c.bRepBodies.item(0), edge, on_rim)
        body = arm(0.0, TOP + gap)
        if gap:
            body = both(body, both(arm(REVEAL, TOP - 0.01), brick(-HALF, 0, TOP + gap, HALF, R_BASE + 5, H + HALF + 5), DIFF), UNION)   # a neck, set back: the shadow gap
        ring = both(rod((0, XI - 1, H), (0, XI + GROOVE, H), 2 * COVER_R), rod((0, XI - 2, H), (0, XI + GROOVE + 1, H), 2 * (COVER_R - GROOVE)), DIFF)
        c = add(f"form_e_{v}_arm", [("arm", both(body, ring, DIFF))])                                # the belt cover: a groove round a disc
        n_arm = break_edges(c, c.bRepBodies.item(0), edge, on_arm)
        print(f"variant {v}: chamfer {edge} mm on {n_sole} edges of the sole and {n_arm} of the arm; shadow gap under the arm {gap} mm")

    # the 48 mm stack towards the camera, at the third pass's sizes: every t of tilt_geom moved with the inner face
    y = lambda t: XI + tg.WALL_I[1] - t
    m0, m1 = tg.MOUNT
    seat, far = tg.CLAMP_SEAT, tg.CLAMP_SEAT + tg.CLAMP[2]
    add("form_e_stack", [
        ("hub", rod((0, y(m0), H), (0, XI, H), tg.MOUNT_BOSS_D)),
        ("mount plate", brick(-46.0, y(m1), H - 34.4, 46.0, y(m0), H + 36.0)),
        ("clamp plate", brick(-tg.PLATE_SQ / 2, y(seat), H - tg.PLATE_SQ / 2, tg.PLATE_SQ / 2, y(m1), H + tg.PLATE_SQ / 2)),
        ("clamp, 68 x 50 x 14", brick(-tg.CLAMP[1] / 2, y(far), H - tg.CLAMP[0] / 2, tg.CLAMP[1] / 2, y(seat), H + tg.CLAMP[0] / 2))])
    bw, bt, bu, bl = tg.BRACKET
    by, low = y(far - tg.BRACKET_SUNK), H - 60.0 - bt                          # the bracket's face in the jaws; the camera's base 60 mm below the axis
    add("form_e_bracket", [("L-bracket, aluminium (ASSUMED size)", both(brick(-bw / 2, by - bt, low, bw / 2, by, low + bu), brick(-bw / 2, by - bl, low, bw / 2, by, low + bt), UNION))])
    cw, cl, cb, ct = tg.CAMERA
    near = y(tg.CAMERA_T)
    add("form_e_camera", [("camera envelope, 125 wide (ASSUMED size)", brick(-cl / 2, near - cw, H - cb, cl / 2, near, H + ct)),
                          ("lens (ASSUMED size)", rod((-cl / 2, near - cw / 2, H), (-cl / 2 - LENS[1], near - cw / 2, H), LENS[0]))])
    print("camera's centre %.1f mm off the pan axis; the stack from the arm's inner face to the camera's near side %.1f mm" % (abs(near - cw / 2), XI - near))

    # how it looks: printed parts dark and matte like the base, the bracket aluminium, the camera a ghost
    lib = app.materialLibraries.itemByName("Fusion Appearance Library") or app.materialLibraries.itemByName("Fusion 360 Appearance Library")

    def look(names):
        for n in names:
            a = d.appearances.itemByName(n) or (lib and lib.appearances.itemByName(n) and d.appearances.addByCopy(lib.appearances.itemByName(n), n))
            if a:
                return a
        print("no appearance found of", names)

    dark, alu = look(DARK), look(ALU)
    for o in root.occurrences:
        n = o.component.name
        o.isLightBulbOn = n.startswith(SHOWN) or n.startswith("form_e_")
        ap = alu if n == "form_e_bracket" else dark if n.startswith(("print_", "form_e_")) and n != "form_e_camera" else None
        for b in o.bRepBodies:
            if ap:
                b.appearance = ap
            if n == "form_e_camera":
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


def views():
    app = adsk.core.Application.get()
    root = adsk.fusion.Design.cast(app.activeProduct).rootComponent
    out = os.path.join(HERE, "export", "form_e")
    os.makedirs(out, exist_ok=True)
    vp = app.activeViewport
    occ = {o.component.name: o for o in root.occurrences}
    for v in VARIANTS:
        for name, o in occ.items():
            if name.startswith("form_e_") and name[7:9] in ("a_", "b_"):
                o.isLightBulbOn = name.startswith(f"form_e_{v}_")
        for name, (eye, target, up, ortho) in VIEWS.items():
            for with_camera in ((False, True) if name.startswith("34_") else (name != "side_from_camera",)):
                occ["form_e_camera"].isLightBulbOn = with_camera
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

    TAG = ("ptz", "tilt_pass", "4-block")
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step not in ("base", "form", "views"):
        sys.exit(__doc__)
    run = f"""
    g = {{'__name__': 'build_form_e', 'HERE': {HERE!r}}}
    path = os.path.join({HERE!r}, 'build_form_e.py')
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), g)
    g[{step!r}]()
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
