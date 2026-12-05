#!/usr/bin/env python3
"""Block models of the sixth pass's outer forms F, G and H beside form E as built, for the owner to pick from
(specs/modules/tilt.md, "Sixth pass": R1 .. R6, TLT-43). Outer form only: no mechanism, no checks, no STL.
The numbers are tilt_geom.py's FORMS6 (`tilt_geom.py --form6` prints the room each gives); the blocks are build_form_e.py's.

  python3 mechanica/tilt/build_form6.py base6    # a NEW Fusion document with the base and the pan stage, tagged
  python3 mechanica/tilt/build_form6.py form6    # E, F, G and H in that document, each its own set of bodies form6_<form>_* (again: the old ones go first)
  python3 mechanica/tilt/build_form6.py views6   # five pictures per form into export/form6/, all from the same eye and at the same scale
  python3 mechanica/tilt/build_form6.py sweep6   # no Fusion: bracket, camera (150 wide) and lens tilted from -90 to +90 degrees against arm and sole
  python3 mechanica/tilt/build_form6.py sizes6 --flange 53.9 --h 48 --forms F174   # no Fusion: heights, camera off the axis and the printed outlines against the P1S's bed

Options after the step, all optional (without them the run is the one above, on the base as built, forms E to H):
  --od 174 --h 48.0 --flange 53.9 --cover 56.0   the base's diameter and height, the flange's face and the cover's top above the rim (pan.md, "Three outer sizes")
  --forms F174 --out form7 --prefix base48 --dz 7.1 --tag 7-base48   the forms to build, the folder under export/, a name part of each picture, a shift of eye and target in z, the tag of the document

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
KEYS = ("E", "F", "G", "H")                   # the forms drawn without --forms: the ones the sixth pass was drawn with
BED = 256.0                                   # Bambu Lab P1S
CFG = dict(od=None, h=None, flange=None, cover=None, forms=KEYS, out="form6", prefix="", dz=0.0, tag=TAG[2])


def cfg(**kw):
    """What differs from the base as built, for this run; tilt_geom's defaults are not changed for other modes."""
    CFG.update({k: v for k, v in kw.items() if v is not None})
    if CFG["flange"]:
        tg.RIM_TO_FLANGE = CFG["flange"]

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
    lx = tg.half6(f, f["top"] + 10.0) - 7.0 if f.get("waist") else f["half"] - f["rb"] - 2.0 if f.get("rb") else f["half"] - 7.0   # the lid's screws stay on the flat of the back and inside the flanks
    tg.LID_BOSS = {"B": [] if f["rc"] else [(s * lx, f["top"] + 10.0) for s in (1, -1)]}
    tg.PORT5 = (min(33.5, tg.half6(f, f["top"] + 13.0) - f["rc"] - 7.0), f["top"] + 13.0, 10.0)
    E.update(R_BASE=f["sole"], HALF=f["half"], LID_W=f["half"] - 1.4, XI=f["xi"], DISC_T=tg.DISC_T5, SUNK=tg.CLAMP_SUNK5, VARIANTS=("proud",), FIVE=("B",),
             SHAPE=column(f) if f["rc"] else waisted(f) if f.get("waist") else soft(f) if f.get("rb") else None, info=lambda: None)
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


def _fusion():
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    return adsk.fusion.TemporaryBRepManager.get(), d.userParameters.itemByName("rim_z").value * 10 + tg.RIM_TO_FLANGE


def waisted(f):
    """Form F174T's arm: from the sole's top the flanks lean outwards in straight lines to where they are tangent to the head's circle; the lid's seam and the chamfers follow."""
    xi, b, half, h, top = f["xi"], f["back"], f["half"], f["h"], f["top"]
    zt, xt, slope = tg.waist6(f)
    al = math.atan(slope)

    def prism(t, za, delta, y0, y1):
        """From za up to the tangent point, between the two flank planes (moved inwards by delta), y0 to y1."""
        brick, rod, both, UNION, DIFF, INTER = t
        tb, z0 = _fusion()
        P3, V3 = adsk.core.Point3D, adsk.core.Vector3D
        body = brick(-60, y0, za, 60, y1, zt)
        for sx in (1, -1):      # a big box is the half space inside one flank plane
            n = (sx * math.cos(al), 0.0, -math.sin(al))
            p = (sx * (f["waist"] - delta), top)
            c = (p[0] - 100 * n[0], (y0 + y1) / 2, p[1] - 100 * n[2])
            body = both(body, tb.createBox(adsk.core.OrientedBoundingBox3D.create(P3.create(c[0] / 10, c[1] / 10, (z0 + c[2]) / 10), V3.create(*n), V3.create(0, 1, 0), 20.0, (y1 - y0) / 10 + 4, 80.0)), INTER)
        return body

    def arm(t, za):
        brick, rod, both, UNION, DIFF, INTER = t
        plan = both(brick(-half, xi, za, half, b + 5, h + half + 5), rod((0, 0, za - 5), (0, 0, h + half + 10), 2 * b), INTER)
        side = both(prism(t, za - 5, 0.0, xi - 5, b + 5), rod((0, xi - 5, h), (0, b + 5, h), 2 * half), UNION)
        return both(plan, side, INTER)

    def slab(t, w, zb):
        brick, rod, both, UNION, DIFF, INTER = t
        tomb = both(prism(t, zb, half - w, 0.0, b + 5), rod((0, 0, h), (0, b + 5, h), 2 * w), UNION)
        ring = both(rod((0, 0, 0), (0, 0, h + half + 5), 2 * b + 10), rod((0, 0, -1), (0, 0, h + half + 6), 2 * (b - tg.LID_T)), DIFF)
        return both(tomb, ring, INTER)

    return {"arm": arm, "slab": slab, "outer": lambda x, y, z: abs(math.hypot(x, y) - f["sole"]) < 0.01 or (z > top + 0.01 and (abs(abs(x) - tg.half6(f, z)) < 0.03 or abs(y - xi) < 0.01 or z > h + 0.01))}


def soft(f):
    """Form F174S: the back rim of the arm rounded (a Fusion fillet on a scratch copy), a concave fillet of the sole's top to each flank, the sole's upper edge rounded."""
    xi, b, half, h, top, rb, fil, sr = f["xi"], f["back"], f["half"], f["h"], f["top"], f["rb"], f["fil"], f["sr"]
    cache = {}

    def rounded(body, r, rr, za):
        """Fillets the edges of the back face (on the cylinder of radius rr, above za) with r; returns the filleted solid as a loose copy."""
        tb, z0 = _fusion()
        root = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        c = occ.component
        c.name = "scratch_fillet"
        bf = c.features.baseFeatures.add()
        bf.startEdit()
        c.bRepBodies.add(body, bf)
        bf.finishEdit()
        edges = adsk.core.ObjectCollection.create()
        for e in c.bRepBodies.item(0).edges:
            _, a0, a1 = e.evaluator.getParameterExtents()
            _, pt = e.evaluator.getPointAtParameter((a0 + a1) / 2)
            if abs(math.hypot(pt.x * 10, pt.y * 10) - rr) < 0.05 and pt.z * 10 - z0 > za + 0.5:
                edges.add(e)
        print("scratch fillet r %.1f on %d edges of the back" % (r, edges.count))
        fi = c.features.filletFeatures.createInput()
        fi.edgeSetInputs.addConstantRadiusEdgeSet(edges, adsk.core.ValueInput.createByReal(r / 10), True)
        c.features.filletFeatures.add(fi)
        out = tb.copy(c.bRepBodies.item(0))
        occ.deleteMe()
        return out

    def arm0(t, za, hw, rr, y0):
        brick, rod, both, UNION, DIFF, INTER = t
        plan = both(brick(-hw, y0, za, hw, rr + 5, h + hw + 5), rod((0, 0, za - 5), (0, 0, h + hw + 10), 2 * rr), INTER)
        side = both(brick(-hw, y0 - 5, za - 5, hw, rr + 5, h), rod((0, y0 - 5, h), (0, rr + 5, h), 2 * hw), UNION)
        return both(plan, side, INTER)

    def arm(t, za):
        za = top - sr - 1.0         # down to where the sole's rounding begins, so the back stays flush with the sole's cylinder
        return rounded(arm0(t, za, half, b, xi), rb, b, za)

    def slab(t, w, zb):
        """The lid: the arm less what lies inside it by one lid's thickness, bounded by the tomb of half width w and from zb up."""
        brick, rod, both, UNION, DIFF, INTER = t
        tb, z0 = _fusion()
        if "inner" not in cache:
            cache["inner"] = rounded(arm0(t, zb - 1.0, half - tg.LID_T, b - tg.LID_T, -1.0), rb - tg.LID_T, b - tg.LID_T, zb - 1.0)
        tomb = both(brick(-w, 0, zb, w, b + 5, h), rod((0, 0, h), (0, b + 5, h), 2 * w), UNION)
        return both(tomb, tb.copy(cache["inner"]), DIFF)

    def sole(t):
        brick, rod, both, UNION, DIFF, INTER = t
        tb, z0 = _fusion()
        P3, V3 = adsk.core.Point3D, adsk.core.Vector3D
        R, under = f["sole"], E["UNDER"]
        body = both(rod((0, 0, under), (0, 0, top - sr), 2 * R), rod((0, 0, top - sr), (0, 0, top), 2 * (R - sr)), UNION)
        ring = tb.createTorus(P3.create(0, 0, 0), V3.create(0, 0, 1), (R - sr) / 10, sr / 10)    # createTorus ignores its centre here: made at the origin, then moved
        move = adsk.core.Matrix3D.create()
        move.translation = V3.create(0, 0, (z0 + top - sr) / 10)
        tb.transform(ring, move)
        body = both(body, ring, UNION)
        body = both(body, rod((0, 0, 0), (0, 0, under), 62.8), UNION)
        for sx in (1, -1):     # the concave fillet along each flank: from the face to the back's cylinder, flush with both
            strip = brick(sx * (half - 0.1), xi, top - sr, sx * (half + fil), R + 5, top + fil)
            strip = both(strip, rod((sx * (half + fil), xi - 1, top + fil), (sx * (half + fil), R + 5, top + fil), 2 * fil), DIFF)
            strip = both(strip, rod((0, 0, top - sr - 1), (0, 0, top + fil + 1), 2 * R), INTER)
            body = both(body, strip, UNION)
        return body

    return {"arm": arm, "slab": slab, "sole": sole,
            "outer": lambda x, y, z: (abs(y - xi) < 0.01 and z > top + 0.01) or (abs(math.hypot(x, y) - f["sole"]) < 0.01 and z < top - sr - 1.0)}


def sweep6(**kw):
    cfg(**kw)
    for k in CFG["forms"]:
        f = use(k)
        print("%s, %s%s" % (k, f["name"], " (the column taken as square-cornered: the safe side)" if f["rc"] else ""))
        E["sweep"]()


def sizes6(**kw):
    """No Fusion: the head's heights above the table, the camera's centre off the pan axis, and the printed outlines against the bed."""
    cfg(**kw)
    bh = CFG["h"] or 45.0
    for k in CFG["forms"]:
        tg.form6(k)                             # fills f["box"]
        f = use(k)
        near = E["stack"]("proud")[3]
        x, y, z = f["box"]
        print("%s on a base %.1f high: axis %.1f above the table, top of the arm's head %.1f; camera (150 wide) centre %.1f mm off the pan axis; sole and arm %.0f x %.0f x %.0f mm"
              % (k, bh, bh + tg.RIM_TO_FLANGE + f["h"], bh + tg.RIM_TO_FLANGE + f["h"] + f["half"], abs(near - tg.CAMERA[0] / 2), x, y, z)
              + ("" if max(x, y) <= BED else "  EXCEEDS the %.0f bed" % BED))
        tg.form6("F174")
        print("   outer volume about %.0f cm3 = %.1f %% of F174's %.0f cm3" % (f["vol"], 100 * f["vol"] / tg.FORMS6["F174"]["vol"], tg.FORMS6["F174"]["vol"]))


def base6(**kw):
    """build_form_e.base() on the base this run asks for: diameter, height, flange face and cover top are overridden in the loaded modules only."""
    cfg(**kw)
    path = os.path.join(HERE, "..", "pan", "build_pan.py")  # noqa: F821
    m = types.ModuleType("build_pan")
    m.__dict__["HERE"] = os.path.dirname(path)
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), m.__dict__)
    over = {"base_od": CFG["od"], "interior_h": None if CFG["h"] is None else CFG["h"] - m.bb.P["floor_t"]}
    m.bb.PARAMS[:] = [(n, over.get(n) or v, c) for n, v, c in m.bb.PARAMS]
    m.bb.P.update({n: v for n, v in over.items() if v})
    if CFG["flange"]:
        m.FLANGE = (m.FLANGE[0], CFG["flange"])     # thicker, not moved up: it stays joined to the shaft's teeth below it (hidden in these pictures)
    if CFG["cover"]:
        m.COVER = (m.COVER[0], CFG["cover"] - (m.COVER[2] - m.COVER[1]), CFG["cover"])
    m.build()
    E["info"]()
    for o in adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent.occurrences:
        if o.component.name.startswith("print_") and o.isLightBulbOn:
            bb = o.boundingBox
            print("printed %-24s outline %.1f x %.1f x %.1f mm" % (o.component.name, *[(bb.maxPoint.x - bb.minPoint.x) * 10, (bb.maxPoint.y - bb.minPoint.y) * 10, (bb.maxPoint.z - bb.minPoint.z) * 10]))


def form6(**kw):
    cfg(**kw)
    root = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
    for i in range(root.occurrences.count - 1, -1, -1):                        # the old blocks go first
        if root.occurrences.item(i).component.name.startswith(tuple(PRE + k + "_" for k in CFG["forms"])):
            root.occurrences.item(i).deleteMe()
    for k in CFG["forms"]:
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
    show(CFG["forms"][0])


def show(k):
    root = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
    for o in root.occurrences:
        n = o.component.name
        o.isLightBulbOn = n.startswith(E["SHOWN"]) or n.startswith(PRE + k + "_")


def views6(**kw):
    cfg(**kw)
    app = adsk.core.Application.get()
    out = os.path.join(HERE, "export", CFG["out"])  # noqa: F821
    os.makedirs(out, exist_ok=True)
    vp = app.activeViewport
    root = adsk.fusion.Design.cast(app.activeProduct).rootComponent
    for k in CFG["forms"]:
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
            cam.eye = adsk.core.Point3D.create(*[(c + CFG["dz"] * (i == 2)) / 10 for i, c in enumerate(eye)])
            cam.target = adsk.core.Point3D.create(*[(c + CFG["dz"] * (i == 2)) / 10 for i, c in enumerate(target)])
            cam.upVector = adsk.core.Vector3D.create(*up)
            cam.viewExtents = EXTENT
            vp.camera = cam
            vp.refresh()
            adsk.doEvents()
            vp.saveAsImageFile(os.path.join(out, "%s_%s%s.png" % (k, CFG["prefix"] + "_" if CFG["prefix"] else "", name)), 1600, 1200)
            print("%s_%s%s.png" % (k, CFG["prefix"] + "_" if CFG["prefix"] else "", name), "eye to target %.0f mm, extents %.1f, angle %.1f" % (vp.camera.eye.distanceTo(vp.camera.target) * 10, vp.camera.viewExtents, math.degrees(vp.camera.perspectiveAngle)))
    show(CFG["forms"][0])


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(HERE, "..", "base"))
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    opt = dict(zip(sys.argv[2::2], sys.argv[3::2]))
    kw = {k: float(opt["--" + k]) for k in ("od", "h", "flange", "cover", "dz") if "--" + k in opt}
    kw.update({k: opt["--" + k] for k in ("out", "prefix", "tag") if "--" + k in opt})
    if "--forms" in opt:
        kw["forms"] = tuple(opt["--forms"].split(","))
    if step in ("sweep6", "sizes6"):
        {"sweep6": sweep6, "sizes6": sizes6}[step](**kw)
        sys.exit()
    if step not in ("base6", "form6", "views6"):
        sys.exit(__doc__)
    import fusion_base as fb

    run = f"""
    g = {{'__name__': 'build_form6', 'HERE': {HERE!r}}}
    path = os.path.join({HERE!r}, 'build_form6.py')
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), g)
    g[{step!r}](**{kw!r})
"""
    head = "import adsk.core, adsk.fusion, os\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n"
    if step == "base6":     # a new document; the owner's documents are not touched
        fb.run_script(head + f"""
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    assert app.activeDocument == doc and not doc.isSaved
    d = adsk.fusion.Design.cast(app.activeProduct)
    d.designType = adsk.fusion.DesignTypes.ParametricDesignType
    d.attributes.add({TAG[0]!r}, {TAG[1]!r}, {kw.get('tag', TAG[2])!r})
""" + run)
    else:                   # only in the one unsaved document that `base6` tagged
        fb.run_script(head + f"""
    mine = None
    for doc in app.documents:
        dd = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        a = dd and dd.attributes.itemByName({TAG[0]!r}, {TAG[1]!r})
        if not doc.isSaved and a and a.value == {kw.get('tag', TAG[2])!r}:
            mine = doc
    assert mine, 'no unsaved document built by build_form6.py base6 is open'
    if app.activeDocument != mine:
        mine.activate()
    assert app.activeDocument == mine and not app.activeDocument.isSaved
""" + run)
