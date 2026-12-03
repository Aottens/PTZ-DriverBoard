#!/usr/bin/env python3
"""Builds, checks and exports the tilt stage on the pan stage and base through Fusion's local MCP endpoint.

  python3 mechanica/tilt/fusion_tilt.py build    # opens a NEW document and runs build_tilt.py (base and pan stage first)
  python3 mechanica/tilt/fusion_tilt.py tilt     # only the tilt stage again, on the pan stage in the document `build` made
  python3 mechanica/tilt/fusion_tilt.py check    # check_tilt.py
  python3 mechanica/tilt/fusion_tilt.py export   # STL per printed tilt part as it stands in the model (check_print.py and the notes say which face lies on the bed), tilt.f3d and the block model's views (export/form_e5), back_straight among them

`build` takes ten minutes or more and the endpoint may time out before Fusion is done: look with `check` rather
than building again. Nothing is saved: the owner saves. The pan stage's own check is `fusion_pan.py check`.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "base"))
import fusion_base as fb  # noqa: E402

RUN = f"""
    path = os.path.join({HERE!r}, '%s.py')
    g = {{'__name__': '%s', 'HERE': {HERE!r}}}
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), g)
    g['%s']()
"""
TAG = ("ptz", "tilt_pass", "5")
# every command but `build` works in the one unsaved document that `build` tagged, and in no other: the owner's documents stay as they are
HEAD = "import adsk.core, adsk.fusion, os\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n" + f"""
    mine = None
    for doc in app.documents:
        dd = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        a = dd and dd.attributes.itemByName({TAG[0]!r}, {TAG[1]!r})
        if not doc.isSaved and a and a.value == {TAG[2]!r}:
            mine = doc
    assert mine, 'no unsaved document built by fusion_tilt.py build is open'
    if app.activeDocument != mine:
        mine.activate()
    assert app.activeDocument == mine and not app.activeDocument.isSaved
    d = adsk.fusion.Design.cast(app.activeProduct)
    root = d.rootComponent
"""
FADE = """
    for o in root.occurrences:
        if o.component.name.startswith('ref_') and o.component.name != 'ref_board_step':
            for b in o.bRepBodies:
                b.opacity = 0.2 if o.component.name in ('ref_tilt_swing', 'ref_tilt_hdmi_zone') else 0.35
"""
BUILD = "import adsk.core, adsk.fusion, os\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n" + f"""
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    assert app.activeDocument == doc and not doc.isSaved
    d = adsk.fusion.Design.cast(app.activeProduct)
    d.designType = adsk.fusion.DesignTypes.ParametricDesignType
    d.attributes.add(*{TAG!r})
    root = d.rootComponent
""" + RUN % ("build_tilt", "build_tilt", "build") + FADE
TILT = HEAD + """
    for i in range(root.occurrences.count - 1, -1, -1):
        if '_tilt_' in root.occurrences.item(i).component.name:
            root.occurrences.item(i).deleteMe()
    for i in range(d.userParameters.count - 1, -1, -1):
        if d.userParameters.item(i).comment.startswith('Tilt:'):
            d.userParameters.item(i).deleteMe()
""" + RUN % ("build_tilt", "build_tilt", "build_tilt") + FADE
# the check takes longer than the endpoint waits: it also writes what it prints to CHECK_LOG, which main() reads when the call times out
CHECK_LOG = os.path.join(HERE, "export", "check.log")
CHECK = HEAD + f"""
    import io, contextlib, traceback
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
""" + "".join("        " + line + "\n" for line in (RUN % ("check_tilt", "check_tilt", "check")).splitlines() if line.strip()) + f"""
    except Exception:
        buf.write(traceback.format_exc())
    open({CHECK_LOG!r}, 'w', encoding='utf-8').write(buf.getvalue() + 'check done\\n')
    print(buf.getvalue())
"""
VIEWS = {  # as build_form_e.py's: eye, target (mm of the model), up, orthographic
    "34_camera_side": ((-420, -470, 400), (0, -10, 170), (0, 0, 1), False), "34_arm_back": ((430, 470, 400), (0, 10, 170), (0, 0, 1), False),
    "front_along_lens": ((-900, -10, 160), (0, -10, 160), (0, 0, 1), True), "side_from_camera": ((0, -900, 160), (0, 0, 160), (0, 0, 1), True),
    "side_from_back": ((0, 900, 160), (0, 0, 160), (0, 0, 1), True), "above": ((0, -10, 900), (0, -10, 0), (0, 1, 0), True),
    "back_straight": ((0, 900, 95), (0, 0, 95), (0, 0, 1), True)}
SHOWN = ("print_base_shell", "print_pan_deck", "print_pan_cover", "print_tilt_sole", "print_tilt_arm", "print_tilt_back_lid", "print_tilt_disc", "koop_tilt_turning_clamp", "koop_tilt_turning_screws", "koop_tilt_fixed", "ref_tilt_bracket", "ref_tilt_camera", "ref_tilt_lens")
EXPORT = HEAD + f"""
    import glob
    out = {os.path.join(HERE, 'export')!r}
    os.makedirs(out, exist_ok=True)
    for old in glob.glob(os.path.join(out, '*.stl')) + glob.glob(os.path.join(out, '*.png')):
        os.remove(old)
    em = d.exportManager
    for o in root.occurrences:
        c = o.component
        if c.name.startswith('print_tilt_'):
            opt = em.createSTLExportOptions(c, os.path.join(out, c.name.replace('print_tilt_', '') + '.stl'))
            opt.isBinaryFormat = True
            opt.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
            opt.sendToPrintUtility = False
            em.execute(opt)
    em.execute(em.createFusionArchiveExportOptions(os.path.join(out, 'tilt.f3d')))
    # the pictures: what one sees from outside, printed parts dark and matte like the base, the bracket black, the camera a ghost; then everything on again
    lib = app.materialLibraries.itemByName('Fusion Appearance Library') or app.materialLibraries.itemByName('Fusion 360 Appearance Library')
    def look(names):
        for n in names:
            try:
                a = d.appearances.itemByName(n) or d.appearances.addByCopy(lib.appearances.itemByName(n), n)
            except RuntimeError:
                continue
            if a:
                return a
    dark, black = look(('Plastic - Matte (Black)', 'ABS (Black)')), look(('Paint - Enamel Glossy (Black)', 'Plastic - Glossy (Black)'))
    was = {{o.component.name: o.isLightBulbOn for o in root.occurrences}}
    for o in root.occurrences:
        n = o.component.name
        o.isLightBulbOn = n.startswith({SHOWN!r})
        for b in o.bRepBodies:
            if n.startswith('print_') and dark:
                b.appearance = dark
            if n in ('ref_tilt_bracket', 'koop_tilt_turning_clamp') and black:
                b.appearance = black
                b.opacity = 1.0
            if n in ('ref_tilt_camera', 'ref_tilt_lens'):
                b.opacity = 0.3
    occ = {{o.component.name: o for o in root.occurrences}}
    vp = app.activeViewport
    for name, (eye, target, up, ortho) in {VIEWS!r}.items():
        for with_camera in ((False, True) if name.startswith('34_') else (name not in ('side_from_camera', 'back_straight'),)):
            for n in ('ref_tilt_camera', 'ref_tilt_lens'):
                occ[n].isLightBulbOn = with_camera
            cam = vp.camera
            cam.isSmoothTransition = False
            cam.cameraType = adsk.core.CameraTypes.OrthographicCameraType if ortho else adsk.core.CameraTypes.PerspectiveCameraType
            cam.eye = adsk.core.Point3D.create(*[v / 10 for v in eye])
            cam.target = adsk.core.Point3D.create(*[v / 10 for v in target])
            cam.upVector = adsk.core.Vector3D.create(*up)
            cam.isFitView = True
            vp.camera = cam
            vp.refresh()
            vp.saveAsImageFile(os.path.join(out, name + ('_camera' if with_camera and name.startswith('34_') else '') + '.png'), 1600, 1200)
    for o in root.occurrences:
        o.isLightBulbOn = was[o.component.name]
    print(sorted(os.listdir(out)))
"""


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step not in ("build", "tilt", "check", "export"):
        sys.exit(__doc__)
    if step == "check":
        import time
        start = time.time()
        try:
            fb.run_script(CHECK)
        except OSError:                      # timed out: Fusion works on; wait for its log, at most 100 minutes
            while time.time() - start < 6000 and not (os.path.exists(CHECK_LOG) and os.path.getmtime(CHECK_LOG) > start):
                time.sleep(15)
            print(open(CHECK_LOG, encoding="utf-8").read() if os.path.exists(CHECK_LOG) and os.path.getmtime(CHECK_LOG) > start else "the check did not finish")
        sys.exit(0)
    fb.run_script({"build": BUILD, "tilt": TILT, "check": CHECK, "export": EXPORT}[step])
