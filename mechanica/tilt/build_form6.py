#!/usr/bin/env python3
"""Block models of the sixth pass's outer forms F, G and H beside form E as built, for the owner to pick from
(specs/modules/tilt.md, "Sixth pass": R1 .. R6, TLT-43). Outer form only: no mechanism, no checks, no STL.
The numbers are tilt_geom.py's FORMS6 (`tilt_geom.py --form6` prints the room each gives); the blocks are build_form_e.py's.

  python3 mechanica/tilt/build_form6.py base6    # a NEW Fusion document with the base and the pan stage, tagged
  python3 mechanica/tilt/build_form6.py form6    # E, F, G and H in that document, each its own set of bodies form6_<form>_* (again: the old ones go first)
  python3 mechanica/tilt/build_form6.py views6   # five pictures per form into export/form6/, all from the same eye and at the same scale
  python3 mechanica/tilt/build_form6.py sweep6   # no Fusion: bracket, camera (150 wide) and lens tilted from -90 to +90 degrees against arm and sole

Nothing is saved: the owner saves. The same file runs inside Fusion (HERE set by the caller) and as the client that sends it there.
"""
import math
import os
import sys
import types

if __name__ == "__main__":
    HERE = os.path.dirname(os.path.abspath(__file__))
try:
    import adsk.core
    import adsk.fusion
except ImportError:         # outside Fusion (sweep6, the client): build_form_e.py only needs the names
    sys.modules.update({n: types.ModuleType(n) for n in ("adsk", "adsk.core", "adsk.fusion")})
E = {"__name__": "build_form_e", "HERE": HERE}  # noqa: F821 (set by the caller inside Fusion)
exec(compile(open(os.path.join(HERE, "build_form_e.py"), encoding="utf-8").read(), os.path.join(HERE, "build_form_e.py"), "exec"), E)  # noqa: F821
tg = E["tg"]
PRE, TAG = "form6_", ("ptz", "tilt_pass", "6-block")
EXTENT = 37.0                                 # every picture: the same eye, target and view extents (cm), no fit, so sizes compare between forms
VIEWS6 = {  # eye, target (mm of the model), up, orthographic
    "34_camera_side": ((-560, -720, 520), (-10, -50, 150), (0, 0, 1), False),
    "34_arm_back": ((600, 700, 520), (-10, -50, 150), (0, 0, 1), False),
    "back_straight": ((0, 900, 140), (0, 0, 140), (0, 0, 1), True),
    "front_along_lens": ((-900, -55, 140), (0, -55, 140), (0, 0, 1), True),
    "above": ((-25, -55, 900), (-25, -55, 0), (0, 1, 0), True),
}


def use(k):
    """Sets build_form_e.py and its tilt_geom to form k's numbers, with the fifth pass's disc and a camera of 150 mm."""
    f = tg.FORMS6[k]
    tg.FORM_XI, tg.H, tg.FOOT_TOP, tg.CAMERA = f["xi"], f["h"], f["top"], (150.0,) + tg.CAMERA[1:]
    tg.LID_BOSS = {"B": [] if f["rc"] else [(s * (f["half"] - 7.0), f["top"] + 10.0) for s in (1, -1)]}
    tg.PORT5 = (min(33.5, f["half"] - f["rc"] - 7.0), f["top"] + 13.0, 10.0)
    E.update(R_BASE=f["sole"], HALF=f["half"], LID_W=f["half"] - 1.4, XI=f["xi"], DISC_T=tg.DISC_T5, SUNK=tg.CLAMP_SUNK5, VARIANTS=("proud",), FIVE=("B",),
             SHAPE=column(f) if f["rc"] else None, info=lambda: None)
    return f


def column(f):
    """Form H's arm for build_form_e.form(): the same tombstone, its front and back rims rounded with rc up the sides and over the head, so its section is a
    rounded rectangle and no crease is left; its back is a cap from where that rounding starts."""
    xi, b, rc, half, h, top = f["xi"], f["back"], f["rc"], f["half"], f["h"], f["top"]

    def arm(t, za):
        brick, rod, both, UNION, DIFF, INTER = t
        z0 = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE
        tomb = lambda w, y0, y1: both(brick(-w, y0, za, w, y1, h), rod((0, y0, h), (0, y1, h), 2 * w), UNION)
        body = both(tomb(half - rc, xi, b), tomb(half, xi + rc, b - rc), UNION)
        for y in (xi + rc, b - rc):     # the rounding: a quarter cylinder up each side, a torus about the tilt axis over the head
            for sx in (1, -1):
                body = both(body, rod((sx * (half - rc), y, za), (sx * (half - rc), y, h), 2 * rc), UNION)
            ring = adsk.fusion.TemporaryBRepManager.get().createTorus(adsk.core.Point3D.create(0, y / 10, (z0 + h) / 10), adsk.core.Vector3D.create(0, 1, 0), (half - rc) / 10, rc / 10)
            body = both(body, ring, UNION)
        return body

    def slab(t, w, zb):
        brick, rod, both, UNION, DIFF, INTER = t
        cap = brick(-half - 5, b - rc + E["LID_W"] - w, zb, half + 5, b + 5, h + half + 5)
        if w < E["LID_W"]:      # the lid itself: two countersinks low in its flat back
            for sx in (1, -1):
                cap = both(cap, rod((sx * (half - rc - 7.0), b - 1.0, top + 10.0), (sx * (half - rc - 7.0), b + 1.0, top + 10.0), 6.4), DIFF)
        return cap

    return {"arm": arm, "slab": slab, "outer": lambda x, y, z: abs(math.hypot(x, y) - f["sole"]) < 0.01 or z > top + 0.01}


def sweep6():
    for k in tg.FORMS6:
        f = use(k)
        print("%s, %s%s" % (k, f["name"], " (the column taken as square-cornered: the safe side)" if f["rc"] else ""))
        E["sweep"]()


def base6():
    E["base"]()


def form6():
    root = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
    for i in range(root.occurrences.count - 1, -1, -1):                        # the old blocks go first
        if root.occurrences.item(i).component.name.startswith(PRE):
            root.occurrences.item(i).deleteMe()
    for k in tg.FORMS6:
        f = use(k)
        print("--- %s, %s" % (k, f["name"]))
        E["form"](True)
        vol = 0.0
        for o in root.occurrences:
            c = o.component
            if c.name.startswith("form_e5_B_"):
                c.name = PRE + k + c.name[len("form_e5_B"):]
                for b in c.bRepBodies:
                    b.name = b.name.replace("125 wide", "150 wide").replace("165", "%.0f" % (2 * f["sole"]))
                    vol += b.volume if c.name.endswith(("_body", "_lid")) else 0.0
        print("%s: sole, arm and lid %.0f cm3 by Fusion" % (k, vol))
    show("E")


def show(k):
    root = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
    for o in root.occurrences:
        n = o.component.name
        o.isLightBulbOn = n.startswith(E["SHOWN"]) or n.startswith(PRE + k + "_")


def views6():
    app = adsk.core.Application.get()
    out = os.path.join(HERE, "export", "form6")  # noqa: F821
    os.makedirs(out, exist_ok=True)
    vp = app.activeViewport
    root = adsk.fusion.Design.cast(app.activeProduct).rootComponent
    for k in tg.FORMS6:
        show(k)
        for name, (eye, target, up, ortho) in VIEWS6.items():
            root.occurrences.itemByName(PRE + k + "_camera:1").isLightBulbOn = name != "back_straight"
            cam = vp.camera     # the kind of camera first: set together with the rest, Fusion rescales the extents
            cam.isSmoothTransition = False
            cam.cameraType = adsk.core.CameraTypes.OrthographicCameraType if ortho else adsk.core.CameraTypes.PerspectiveCameraType
            vp.camera = cam
            cam = vp.camera
            cam.isSmoothTransition = False
            cam.isFitView = False
            cam.eye = adsk.core.Point3D.create(*[c / 10 for c in eye])
            cam.target = adsk.core.Point3D.create(*[c / 10 for c in target])
            cam.upVector = adsk.core.Vector3D.create(*up)
            cam.viewExtents = EXTENT
            vp.camera = cam
            vp.refresh()
            adsk.doEvents()
            vp.saveAsImageFile(os.path.join(out, "%s_%s.png" % (k, name)), 1600, 1200)
            print("%s_%s.png" % (k, name), "eye to target %.0f mm, extents %.1f, angle %.1f" % (vp.camera.eye.distanceTo(vp.camera.target) * 10, vp.camera.viewExtents, math.degrees(vp.camera.perspectiveAngle)))
    show("E")


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(HERE, "..", "base"))
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step == "sweep6":
        sweep6()
        sys.exit()
    if step not in ("base6", "form6", "views6"):
        sys.exit(__doc__)
    import fusion_base as fb

    run = f"""
    g = {{'__name__': 'build_form6', 'HERE': {HERE!r}}}
    path = os.path.join({HERE!r}, 'build_form6.py')
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), g)
    g[{step!r}]()
"""
    head = "import adsk.core, adsk.fusion, os\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n"
    if step == "base6":     # a new document; the owner's documents are not touched
        fb.run_script(head + f"""
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    assert app.activeDocument == doc and not doc.isSaved
    d = adsk.fusion.Design.cast(app.activeProduct)
    d.designType = adsk.fusion.DesignTypes.ParametricDesignType
    d.attributes.add(*{TAG!r})
""" + run)
    else:                   # only in the one unsaved document that `base6` tagged
        fb.run_script(head + f"""
    mine = None
    for doc in app.documents:
        dd = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        a = dd and dd.attributes.itemByName({TAG[0]!r}, {TAG[1]!r})
        if not doc.isSaved and a and a.value == {TAG[2]!r}:
            mine = doc
    assert mine, 'no unsaved document built by build_form6.py base6 is open'
    if app.activeDocument != mine:
        mine.activate()
    assert app.activeDocument == mine and not app.activeDocument.isSaved
""" + run)
