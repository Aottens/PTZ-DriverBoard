#!/usr/bin/env python3
"""Builds, checks and exports the tilt stage on the pan stage and base through Fusion's local MCP endpoint.

  python3 mechanica/tilt/fusion_tilt.py build    # opens a NEW document and runs build_tilt.py (base and pan stage first)
  python3 mechanica/tilt/fusion_tilt.py tilt     # only the tilt stage again, on the pan stage in the document `build` made
  python3 mechanica/tilt/fusion_tilt.py check    # check_tilt.py
  python3 mechanica/tilt/fusion_tilt.py export   # STL per printed tilt part, in print orientation, tilt.f3d and five views

`build` takes ten minutes or more and the endpoint may time out before Fusion is done: look with `check` rather
than building again. Nothing is saved: the owner saves. The pan stage's own check is `fusion_pan.py check`.
"""
import ast
import os
import re
import struct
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
TAG = ("ptz", "tilt_pass", "2")
# every command but `build` works in the one unsaved document that `build` tagged, and in no other: the owner's documents stay as they are
HEAD = "import adsk.core, adsk.fusion, os\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n" + f"""
    mine = None
    for doc in app.documents:
        dd = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if not doc.isSaved and dd and dd.attributes.itemByName({TAG[0]!r}, {TAG[1]!r}):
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
    tl = d.timeline
    first = [i for i in range(tl.count) if '_tilt_' in tl.item(i).name or (tl.item(i).entity and '_tilt_' in getattr(tl.item(i).entity, 'name', ''))]
    if first:
        tl.markerPosition = first[0]
        tl.deleteAllAfterMarker()
    for i in range(d.userParameters.count - 1, -1, -1):
        if d.userParameters.item(i).comment.startswith('Tilt:'):
            d.userParameters.item(i).deleteMe()
""" + RUN % ("build_tilt", "build_tilt", "build_tilt") + FADE
CHECK = HEAD + RUN % ("check_tilt", "check_tilt", "check")
VIEWS = {"view_arm_side": ((300, 420, 260), (0, 20, 110)), "view_camera_side": ((-330, -380, 250), (0, 0, 110)), "view_lens_side": ((-520, 40, 160), (0, 0, 110)),
         "view_top": ((1, -2, 640), (0, 0, 100)), "view_under_mount": ((-260, -330, 40), (0, 10, 120))}
EXPORT = HEAD + f"""
    out = {os.path.join(HERE, 'export')!r}
    os.makedirs(out, exist_ok=True)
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
    vp = app.activeViewport
    for name, (eye, target) in {VIEWS!r}.items():
        cam = vp.camera
        cam.isSmoothTransition = False
        cam.eye = adsk.core.Point3D.create(*[v / 10 for v in eye])
        cam.target = adsk.core.Point3D.create(*[v / 10 for v in target])
        cam.upVector = adsk.core.Vector3D.create(0, 0, 1)
        cam.isFitView = True
        vp.camera = cam
        vp.refresh()
        vp.saveAsImageFile(os.path.join(out, name + '.png'), 1600, 1200)
    print(sorted(os.listdir(out)))
"""


def bed():
    """BED from check_tilt.py: how each part lies on the bed. Read as text, since that file only runs inside Fusion."""
    return ast.literal_eval(re.search(r"^BED = (\{.*?\})$", open(os.path.join(HERE, "check_tilt.py"), encoding="utf-8").read(), re.S | re.M).group(1))


def to_bed(path, how):
    """Rewrites a binary STL so the face named by `how` (as in BED: '+y' is the part's north face) lies on z = 0."""
    turn = {"-z": lambda x, y, z: (x, y, z), "+z": lambda x, y, z: (x, -y, -z), "+y": lambda x, y, z: (x, z, -y), "-y": lambda x, y, z: (x, -z, y),
            "+x": lambda x, y, z: (z, y, -x), "-x": lambda x, y, z: (-z, y, x)}[how]
    d = open(path, "rb").read()
    tris = [list(struct.unpack("<12fH", d[84 + 50 * i:134 + 50 * i])) for i in range(struct.unpack("<I", d[80:84])[0])]
    for t in tris:
        for k in (0, 3, 6, 9):
            t[k], t[k + 1], t[k + 2] = turn(t[k], t[k + 1], t[k + 2])
    lo = [min(t[k + j] for t in tris for k in (3, 6, 9)) for j in range(3)]
    for t in tris:
        for k in (3, 6, 9):
            for j in range(3):
                t[k + j] -= lo[j]
    open(path, "wb").write(b"\0" * 80 + struct.pack("<I", len(tris)) + b"".join(struct.pack("<12fH", *t) for t in tris))
    return [max(t[k + j] for t in tris for k in (3, 6, 9)) for j in range(3)]


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step not in ("build", "tilt", "check", "export"):
        sys.exit(__doc__)
    fb.run_script({"build": BUILD, "tilt": TILT, "check": CHECK, "export": EXPORT}[step])
    if step == "export":
        how = bed()
        for f in sorted(os.listdir(os.path.join(HERE, "export"))):
            if f.endswith(".stl"):
                side = how.get("print_tilt_" + f[:-4], "-z")
                size = to_bed(os.path.join(HERE, "export", f), side)
                print("on the bed: %s, %s down, %.0f x %.0f x %.0f mm" % (f, side, *size))
