#!/usr/bin/env python3
"""Builds, checks and exports the base through Fusion's local MCP endpoint. Fusion must be running.

  python3 mechanica/base/fusion_base.py new      # opens a new, unsaved Fusion document to build in
  python3 mechanica/base/fusion_base.py build    # wipes the active UNSAVED design, then runs build_base.py
  python3 mechanica/base/fusion_base.py check    # check_base.py: interference, clearances, overhangs
  python3 mechanica/base/fusion_base.py export   # STL per printed part, in print orientation, plus base.f3d

After changing a user parameter in Fusion itself (Modify > Change Parameters), only `check` and `export` are
needed. `build` starts again from the values in build_base.py.

`build` reads the board from board_data.json and ref/ptz-driver.step, neither of them hand-made:
  <KiCad python> mechanica/base/board_data.py
  kicad-cli pcb export step --user-origin 100x100mm --subst-models --force -o mechanica/base/ref/ptz-driver.step hardware/ptz-driver.kicad_pcb
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "rig"))
from fusion_rebuild import run_script  # noqa: E402  (the rig's MCP client)

HEAD = "import adsk.core, adsk.fusion, os\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n    d = adsk.fusion.Design.cast(app.activeProduct)\n    root = d.rootComponent\n"
EXEC = f"""
    path = os.path.join({HERE!r}, '%s.py')
    g = {{'__name__': '%s', 'HERE': {HERE!r}}}
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), g)
    g['%s']()
"""
BUILD = HEAD + """
    assert not app.activeDocument.isSaved, 'refusing to wipe a saved document: open a new one'
    mine = d.attributes.itemByName('ptz', 'build') or (d.timeline.count == 0 and root.occurrences.count == 0)
    assert mine, 'refusing to wipe a document this script did not build: run `fusion_base.py new` first'
    d.attributes.add('ptz', 'build', '1')
    d.timeline.markerPosition = 0
    d.timeline.deleteAllAfterMarker()
    for i in range(d.userParameters.count - 1, -1, -1):
        d.userParameters.item(i).deleteMe()
""" + EXEC % ("build_base", "build_base", "build") + """
    for o in root.occurrences:
        if o.component.name in ('ref_board_boxes', 'ref_pan_motor', 'ref_plugs_and_ports'):
            for b in o.bRepBodies:
                b.opacity = 0.35
"""
NEW = HEAD + """
    app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    print('active:', app.activeDocument.name, 'saved:', app.activeDocument.isSaved)
"""
CHECK = HEAD + EXEC % ("check_base", "check_base", "check")
EXPORT = HEAD + f"""
    out = {os.path.join(HERE, 'export')!r}
    os.makedirs(out, exist_ok=True)
    em = d.exportManager
    for o in root.occurrences:
        c = o.component
        if c.name.startswith('print_'):
            opt = em.createSTLExportOptions(c, os.path.join(out, c.name.replace('print_', '') + '.stl'))
            opt.isBinaryFormat = True
            opt.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
            opt.sendToPrintUtility = False
            em.execute(opt)
    em.execute(em.createFusionArchiveExportOptions(os.path.join(out, 'base.f3d')))
    print(sorted(os.listdir(out)))
"""
TURN_OVER = set()  # every part prints as drawn


def to_bed(path, flip):
    """Rewrites a binary STL so the part lies on z = 0, turned over about x when asked."""
    d = open(path, "rb").read()
    tris = [list(struct.unpack("<12fH", d[84 + 50 * i:134 + 50 * i])) for i in range(struct.unpack("<I", d[80:84])[0])]
    for t in tris:
        if flip:
            for k in (0, 3, 6, 9):
                t[k + 1], t[k + 2] = -t[k + 1], -t[k + 2]
    z0 = min(t[k + 2] for t in tris for k in (3, 6, 9))
    for t in tris:
        for k in (3, 6, 9):
            t[k + 2] -= z0
    open(path, "wb").write(b"\0" * 80 + struct.pack("<I", len(tris)) + b"".join(struct.pack("<12fH", *t) for t in tris))


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step not in ("new", "build", "check", "export"):
        sys.exit(__doc__)
    run_script({"new": NEW, "build": BUILD, "check": CHECK, "export": EXPORT}[step])
    if step == "export":
        for f in sorted(os.listdir(os.path.join(HERE, "export"))):
            if f.endswith(".stl"):
                to_bed(os.path.join(HERE, "export", f), f[:-4] in TURN_OVER)
                print("on the bed:", f)
