#!/usr/bin/env python3
"""Reads the Rev B board (read-only) and writes board_data.json for the base model: outline, mounting holes,
through-hole pads, and a box per module, connector with its plug, and tall part.

Run with KiCad's Python:
  /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 mechanica/base/board_data.py

Heights and their sources are the ones in hardware/check_fit.py, imported so the two cannot drift apart.
Coordinates are base coordinates in mm: origin on the pan axis, x east, y north (away from the pan motor);
z is above the board's top face.
"""
import json
import os
import sys

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
HW = os.path.join(HERE, "..", "..", "hardware")
sys.path.insert(0, HW)
import check_fit as cf  # noqa: E402

board = pcbnew.LoadBoard(os.path.join(HW, "ptz-driver.kicad_pcb"))
edge = [p for d in board.GetDrawings() if d.GetLayer() == pcbnew.Edge_Cuts for p in (d.GetStart(), d.GetEnd())]
W = (max(p.x for p in edge) - min(p.x for p in edge)) / 1e6
H = (max(p.y for p in edge) - min(p.y for p in edge)) / 1e6
NORTH = cf.MOTOR[3] + cf.GAP_TO_MOTOR + H  # base y of the board's north edge


def base(x, y):
    return round(x - cf.OX - W / 2, 3), round(NORTH - (y - cf.OY), 3)


def box(bb):
    """A KiCad bounding box as x0, y0, x1, y1 in base coordinates."""
    x0, y1 = base(bb.GetLeft() / 1e6, bb.GetTop() / 1e6)
    x1, y0 = base(bb.GetRight() / 1e6, bb.GetBottom() / 1e6)
    return [x0, y0, x1, y1]


out = {"outline": [-W / 2, NORTH - H, W / 2, NORTH], "thickness": board.GetDesignSettings().GetBoardThickness() / 1e6,
       "holes": [], "tht_pads": [], "boxes": [], "no_model": []}
for fp in board.GetFootprints():
    name, ref = fp.GetFPID().GetLibItemName().wx_str(), fp.GetReference()
    if "MountingHole" in name:
        out["holes"].append(list(base(fp.GetPosition().x / 1e6, fp.GetPosition().y / 1e6)))
        continue
    for p in fp.Pads():
        if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH:
            out["tht_pads"].append([ref, *base(p.GetPosition().x / 1e6, p.GetPosition().y / 1e6), max(p.GetSize().x, p.GetSize().y) / 2e6])
    if name in cf.MODULES:
        how, what, top, src = cf.MODULES[name]
        fab = [g.GetBoundingBox() for g in fp.GraphicalItems() if g.GetLayer() == pcbnew.F_Fab and g.GetClass() == "PCB_SHAPE"]
        bs = [box(b) for b in fab]
        b = [min(v[0] for v in bs), min(v[1] for v in bs), max(v[2] for v in bs), max(v[3] for v in bs)]
        z0 = (cf.SOCKET if how == "socket" else 0.0) + cf.SPACER
        out["boxes"].append({"ref": ref, "fp": name, "xy": b, "z": [z0, round(z0 + cf.PCB + top, 2)], "what": f"module, {how}, with its {what}", "source": src})
    else:
        for key, (top, src) in cf.PARTS.items():
            if name.startswith(key):
                out["boxes"].append({"ref": ref, "fp": name, "xy": box(fp.GetCourtyard(pcbnew.F_CrtYd).BBox()), "z": [0.0, top], "what": "part with its plug" if "JST" in key or "Header" in key else "part", "source": src})
    if not list(fp.Models()) or ref == "J101":  # J101 names a model file that KiCad 10 does not ship
        out["no_model"].append([ref, name])

json.dump(out, open(os.path.join(HERE, "board_data.json"), "w"), indent=1)
print(f"outline {W} x {H}, north edge at y = {NORTH}; {len(out['boxes'])} boxes, {len(out['tht_pads'])} through-hole pads")
for b in out["boxes"]:
    if b["fp"] in cf.MODULES or b["ref"] in ("J101", "U101"):
        print(b["ref"], b["xy"], b["z"])
