#!/usr/bin/env python3
"""Builds, checks and exports the pan stage on the base through Fusion's local MCP endpoint. Fusion must be running.

  python3 mechanica/pan/fusion_pan.py build    # wipes the active UNSAVED design, then runs build_pan.py (base first)
  python3 mechanica/pan/fusion_pan.py check    # check_pan.py
  python3 mechanica/pan/fusion_pan.py export   # STL per printed pan part, in print orientation, plus pan.f3d
"""
import os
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
BUILD = fb.HEAD + """
    assert not app.activeDocument.isSaved, 'refusing to wipe a saved document: open a new one'
    mine = d.attributes.itemByName('ptz', 'build') or (d.timeline.count == 0 and root.occurrences.count == 0)
    assert mine, 'refusing to wipe a document this script did not build: run `fusion_base.py new` first'
    d.attributes.add('ptz', 'build', '1')
    d.timeline.markerPosition = 0
    d.timeline.deleteAllAfterMarker()
    for i in range(d.userParameters.count - 1, -1, -1):
        d.userParameters.item(i).deleteMe()
""" + RUN % ("build_pan", "build_pan", "build") + """
    for o in root.occurrences:
        if o.component.name.startswith('ref_') and o.component.name != 'ref_board_step':
            for b in o.bRepBodies:
                b.opacity = 0.35
"""
CHECK = fb.HEAD + RUN % ("check_pan", "check_pan", "check")
EXPORT = fb.HEAD + f"""
    out = {os.path.join(HERE, 'export')!r}
    os.makedirs(out, exist_ok=True)
    em = d.exportManager
    for o in root.occurrences:
        c = o.component
        if c.name.startswith('print_pan_'):
            opt = em.createSTLExportOptions(c, os.path.join(out, c.name.replace('print_pan_', '') + '.stl'))
            opt.isBinaryFormat = True
            opt.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
            opt.sendToPrintUtility = False
            em.execute(opt)
    em.execute(em.createFusionArchiveExportOptions(os.path.join(out, 'pan.f3d')))
    print(sorted(os.listdir(out)))
"""
# how each part is turned for the bed; the rest print as drawn
TURN = {"cover": "over", "deck": "over", "frame": "over", "shaft": "over", "sensor_pulley": "over", "cap": "over", "idler_spacer_top_1": "over", "idler_spacer_top_2": "over",
        "sensor_carriage": "north", "slide_plate": "over", "pulley_120T": "over", "pulley_100T": "over"}


def to_bed(path, how):
    d = open(path, "rb").read()
    tris = [list(struct.unpack("<12fH", d[84 + 50 * i:134 + 50 * i])) for i in range(struct.unpack("<I", d[80:84])[0])]
    for t in tris:
        for k in (0, 3, 6, 9):
            x, y, z = t[k], t[k + 1], t[k + 2]
            if how == "over":      # half a turn about x
                t[k + 1], t[k + 2] = -y, -z
            elif how == "north":   # a quarter turn about x: the part's north (+y) face goes down (S1-10)
                t[k + 1], t[k + 2] = z, -y
    lo = [min(t[k + j] for t in tris for k in (3, 6, 9)) for j in range(3)]
    for t in tris:
        for k in (3, 6, 9):
            for j in range(3):
                t[k + j] -= lo[j]
    open(path, "wb").write(b"\0" * 80 + struct.pack("<I", len(tris)) + b"".join(struct.pack("<12fH", *t) for t in tris))


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step not in ("build", "check", "export"):
        sys.exit(__doc__)
    fb.run_script({"build": BUILD, "check": CHECK, "export": EXPORT}[step])
    if step == "export":
        for f in sorted(os.listdir(os.path.join(HERE, "export"))):
            if f.endswith(".stl"):
                to_bed(os.path.join(HERE, "export", f), TURN.get(f[:-4], ""))
                print("on the bed:", f, TURN.get(f[:-4], "as drawn"))
