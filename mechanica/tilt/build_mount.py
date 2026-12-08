#!/usr/bin/env python3
"""Block model of the camera mount with the clamp on the tilt axis (S1-18; TLT-48 as S1-17 laid it out): the fingers'
recess in the disc and its four screws. Form F174S on the base and pan stage as they are now; positions U and L. Block
only: no mechanism, no checks, no STL. The numbers are tilt_geom.py's (--mount); the head's blocks are build_form6.py's.

  python3 mechanica/tilt/build_mount.py build   # a NEW Fusion document with base, pan stage, head and both positions
  python3 mechanica/tilt/build_mount.py views   # five pictures per position into export/mount/, the eyes and scale of export/form7/

Not drawn: a carrier in position L. The owner's L-bracket does not lie that way with a level camera (--mount, "balance
along the lens, position L"), and no ruling names another. Nothing is saved: the owner saves.
"""
import math
import os
import sys

if __name__ == "__main__":
    HERE = os.path.dirname(os.path.abspath(__file__))
else:
    import adsk.core
    import adsk.fusion

K, DZ = "F174S", 7.1                          # the owner's form, and export/form7's shift of eye and target in z
TAG = ("ptz", "tilt_pass", "mount-block")
OUT = "mount"
BARE = "34_camera_side"
CAPTION = {"U": "Position U: jaws upright, knob back.\nORANGE = ASSUMED, not measured.",
           "L": "Position L: knob up, no carrier drawn.\nORANGE = ASSUMED, not measured."}


def _form6():
    g = {"__name__": "build_form6", "HERE": HERE}  # noqa: F821
    path = os.path.join(HERE, "build_form6.py")  # noqa: F821
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), g)
    return g


def build():
    F = _form6()
    E, tg = F["E"], F["tg"]
    s = tg.CLAMP_OFF6
    tg.RIM_TO_FLANGE = 53.9                    # pan_layout.FLANGE: the base of 174 as it is now
    tg.DISC_SCREWS = []                        # form6 draws a bare disc; the recess and the four screws are cut and added below
    E["base"]()
    F["form6"](forms=(K,))

    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    root = d.rootComponent
    tb = adsk.fusion.TemporaryBRepManager.get()
    P3, V3 = adsk.core.Point3D, adsk.core.Vector3D
    f, H = tg.FORMS6[K], tg.H
    z0 = d.userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE
    face = f["xi"] - tg.DISC_GAP - tg.DISC_T5  # the disc's face, the clamp's base
    far, yk = face - tg.CLAMP[2], face - tg.KNOB_UP6

    wp = lambda x, y, z: P3.create(x / 10, y / 10, (z0 + z) / 10)
    brick = lambda x0, x1, y0, y1, za, zb: tb.createBox(adsk.core.OrientedBoundingBox3D.create(wp((x0 + x1) / 2, (y0 + y1) / 2, (za + zb) / 2), V3.create(1, 0, 0), V3.create(0, 1, 0), (x1 - x0) / 10, (y1 - y0) / 10, (zb - za) / 10))
    rod = lambda a, b, dia: tb.createCylinderOrCone(wp(*a), dia / 20, wp(*b), dia / 20)

    def add(name, bodies):
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = name
        bf = occ.component.features.baseFeatures.add()
        bf.startEdit()
        for label, b in bodies:
            occ.component.bRepBodies.add(b, bf).name = label
        bf.finishEdit()
        return occ.component

    def quarter(body):
        """A copy a quarter turn about the tilt axis: +u (the camera's back) goes to +w (up)."""
        out, m = tb.copy(body), adsk.core.Matrix3D.create()
        m.setToRotation(-math.pi / 2, V3.create(0, 1, 0), wp(0, 0, H))
        tb.transform(out, m)
        return out

    # position U: clamp, knob, thumb space, bracket, camera and lens
    side = s + tg.CLAMP[1] / 2
    clamp = brick(s - tg.CLAMP[1] / 2, side, far, face, H - tg.CLAMP[0] / 2, H + tg.CLAMP[0] / 2)
    knob = rod((side, yk, H), (side + tg.CLAMP_KNOB[1], yk, H), tg.CLAMP_KNOB[0])
    t, a = tg.PINCH6
    slab = brick(side, side + tg.CLAMP_KNOB[1], yk - t / 2, yk + t / 2, H - a / 2, H + a / 2)
    boxes, (_, ly, (ld, ll)) = E["movers"]("proud")
    legs = [brick(b[0] + s, b[1] + s, b[2], b[3], b[4], b[5]) for n, b in boxes.items() if n.startswith("bracket")]
    tb.booleanOperation(legs[0], legs[1], adsk.fusion.BooleanTypes.UnionBooleanType)
    c, back = boxes["camera envelope"], s + tg.CAM_BACK6
    front = back - tg.CAMERA[1]
    camera = brick(front, back, c[2], c[3], c[4], c[5])
    lens = rod((front, ly, H), (front - ll, ly, H), ld)

    # the disc: the fingers' recess (RECESS6) from the clamp's side out through the rim, and the four screws, each head at its depth
    old = {o.component.name: o for o in root.occurrences}
    plain = old["form6_%s_disc" % K].bRepBodies.item(0)
    disc_u = tb.copy(plain)
    u0, wide, deep = tg.RECESS6
    cuts = [brick(u0, f["half"] + 5.0, face - 1.0, face + deep, H - wide / 2, H + wide / 2)]
    screws = []
    for x, z, under, _ in tg.disc_screws6():
        head = face + under
        cuts += [rod((x, face - 1.0, H + z), (x, head + 0.01, H + z), 6.3), tb.createCylinderOrCone(wp(x, head, H + z), 6.3 / 20, wp(x, head + 1.45, H + z), 3.4 / 20)]
        screws.append(("M3 countersunk, disc", tb.createCylinderOrCone(wp(x, head, H + z), 6.0 / 20, wp(x, head + 1.45, H + z), 3.0 / 20)))
    for c_ in cuts:
        tb.booleanOperation(disc_u, c_, adsk.fusion.BooleanTypes.DifferenceBooleanType)
    gone = plain.volume - disc_u.volume        # cm3
    assert 2.0 < gone < 3.2, "self-check: the recess and four countersinks take %.2f cm3 of the disc" % gone
    print("recess and countersinks: %.2f cm3 out of the disc" % gone)

    add("mount_U_disc", [("tilt disc with the recess", disc_u)] + screws)
    add("mount_U_clamp", [("clamp 68 x 50 x 14, on the tilt axis", clamp)])
    add("mount_U_assumed", [("knob (ASSUMED)", knob), ("thumb and two fingers, %.0f x %.0f (ASSUMED)" % (t, a), slab), ("L-bracket (ASSUMED)", legs[0])])
    add("mount_ASSUMED_camera", [("camera 150 wide (ASSUMED size and place)", camera), ("lens (ASSUMED)", lens)])

    # position L: the second print of the disc and the shaft a quarter turn further; the camera stays level, no carrier drawn
    disc = [("tilt disc, second print", quarter(disc_u))] + [(n, quarter(b)) for n, b in screws]
    add("mount_L_disc", disc)
    lc = add("mount_L_clamp", [("clamp, a quarter turn", quarter(clamp))])
    add("mount_L_assumed", [("knob (ASSUMED)", quarter(knob)), ("thumb and two fingers (ASSUMED)", quarter(slab))])
    bb = lc.bRepBodies.item(0).boundingBox
    got = (bb.minPoint.z * 10 - z0 - H, bb.maxPoint.z * 10 - z0 - H)
    assert abs(got[0] - (s - tg.CLAMP[1] / 2)) < 0.01 and abs(got[1] - side) < 0.01, "self-check: position L's clamp at w %.1f .. %.1f" % got
    assert len(disc) == 5, "self-check: the disc and its four screws"

    # looks: printed parts dark as before, the clamp bare aluminium, everything ASSUMED orange
    dark, metal = E["look"](E["DARK"]), E["look"](("Aluminum - Satin", "Aluminum - Anodized Glossy (Grey)", "Aluminum - Polished"))
    orange = E["look"](("Plastic - Matte (Orange)", "Plastic - Glossy (Orange)", "Paint - Enamel Glossy (Orange)", "Plastic - Matte (Yellow)"))
    for o in root.occurrences:
        n = o.component.name
        for b in o.bRepBodies:
            if n.startswith("mount_"):
                b.appearance = orange if "ASSUMED" in n.upper() else dark if b.name.startswith("tilt disc") else metal
            b.opacity = 0.35 if b.name.startswith(("camera", "lens", "thumb")) else b.opacity
    show("U")


def show(pos):
    F = _form6()
    root = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
    keep = {"form6_%s_%s" % (K, n) for n in ("body", "lid", "screws")}
    for o in root.occurrences:
        n = o.component.name
        o.isLightBulbOn = n.startswith(F["E"]["SHOWN"]) or n in keep or n.startswith(("mount_%s_" % pos, "mount_ASSUMED_"))


def views():
    F = _form6()
    app = adsk.core.Application.get()
    root = adsk.fusion.Design.cast(app.activeProduct).rootComponent
    out = os.path.join(HERE, "export", OUT)  # noqa: F821
    os.makedirs(out, exist_ok=True)
    vp = app.activeViewport
    for pos in ("U", "L"):
        show(pos)
        for name, (eye, target, up, ortho) in F["VIEWS6"].items():
            bare = name == BARE                # this one view shows the disc's face: the clamp on the axis and the recess
            root.occurrences.itemByName("mount_ASSUMED_camera:1").isLightBulbOn = not bare and name != "back_straight"   # back_straight as in export/form7
            for body in root.occurrences.itemByName("mount_%s_assumed:1" % pos).component.bRepBodies:
                body.isLightBulbOn = not (bare and body.name.startswith(("L-bracket", "thumb")))
            while root.customGraphicsGroups.count:
                root.customGraphicsGroups.item(0).deleteMe()
            text = root.customGraphicsGroups.add().addText(CAPTION[pos] + ("\nCamera, bracket and thumb space hidden." if bare else ""), "Arial", 18, adsk.core.Matrix3D.create())
            text.viewScale = adsk.fusion.CustomGraphicsViewScale.create(1, adsk.core.Point3D.create(0, 0, 0))   # the size in pixels, not in the model
            text.billBoarding = adsk.fusion.CustomGraphicsBillBoard.create(adsk.core.Point3D.create(0, 0, 0))   # flat to the eye
            text.color = adsk.fusion.CustomGraphicsSolidColorEffect.create(adsk.core.Color.create(0, 0, 0, 255))
            text.viewPlacement = adsk.fusion.CustomGraphicsViewPlacement.create(adsk.core.Point3D.create(0, 0, 0), adsk.fusion.ViewCorners.upperLeftViewCorner, adsk.core.Point2D.create(20, 20))
            cam = vp.camera
            cam.isSmoothTransition = False
            cam.cameraType = adsk.core.CameraTypes.OrthographicCameraType if ortho else adsk.core.CameraTypes.PerspectiveCameraType
            vp.camera = cam
            cam = vp.camera
            cam.isSmoothTransition = False
            cam.isFitView = False
            cam.eye = adsk.core.Point3D.create(*[(c + DZ * (i == 2)) / 10 for i, c in enumerate(eye)])
            cam.target = adsk.core.Point3D.create(*[(c + DZ * (i == 2)) / 10 for i, c in enumerate(target)])
            cam.upVector = adsk.core.Vector3D.create(*up)
            cam.viewExtents = F["EXTENT"]
            vp.camera = cam
            vp.refresh()
            adsk.doEvents()
            png = "%s_%s.png" % (pos, name)
            vp.saveAsImageFile(os.path.join(out, png), 1600, 1200)
            print(png)
    show("U")


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(HERE, "..", "base"))
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step not in ("build", "views"):
        sys.exit(__doc__)
    import fusion_base as fb

    run = f"""
    g = {{'__name__': 'build_mount', 'HERE': {HERE!r}}}
    path = os.path.join({HERE!r}, 'build_mount.py')
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), g)
    g[{step!r}]()
"""
    head = "import adsk.core, adsk.fusion, os\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n"
    if step == "build":     # a new document; the owner's documents are not touched
        fb.run_script(head + f"""
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    assert app.activeDocument == doc and not doc.isSaved
    d = adsk.fusion.Design.cast(app.activeProduct)
    d.designType = adsk.fusion.DesignTypes.ParametricDesignType
    d.attributes.add(*{TAG!r})
""" + run)
    else:                   # only in the one unsaved document that `build` tagged
        fb.run_script(head + f"""
    mine = None
    for doc in app.documents:
        dd = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        a = dd and dd.attributes.itemByName({TAG[0]!r}, {TAG[1]!r})
        if not doc.isSaved and a and a.value == {TAG[2]!r}:
            mine = doc
    assert mine, 'no unsaved document built by build_mount.py build is open'
    if app.activeDocument != mine:
        mine.activate()
    assert app.activeDocument == mine and not app.activeDocument.isSaved
""" + run)
