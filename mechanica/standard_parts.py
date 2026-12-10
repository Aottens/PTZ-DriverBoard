#!/usr/bin/env python3
"""The fixed inputs of the mechanics: the design goes towards these, not they towards the design (CLAUDE.md,
"Mechanics rules"). Run: python3 mechanica/standard_parts.py - exit 1 when a belt in the design is not on the list.

GT2_6: closed GT2 belts of 6 mm, by length in mm, with a normal EU shop that lists it and the day it was read.
A length joins the list only from a shop page that was read; a search result is not enough.
PCB_*: the Rev B board, read from hardware/ptz-driver.kicad_pcb; x east and y south from its north-west corner.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "hardware", "tools"), HERE, os.path.join(HERE, "pan"), os.path.join(HERE, "tilt")]
import sexp  # noqa: E402

_HC = ("HC-Maschinentechnik", "https://hc-maschinentechnik.de/GT2-Closed-timing-belt-6mm-wide", "2026-12-10")
_TT = ("TinyTronics", "https://www.tinytronics.nl/en/mechanics-and-actuators/parts/timing-belts", "2026-12-10")
_3D = ("123-3D", "https://www.123-3d.nl/3D-printer-onderdelen/Mechanica/Riemen-p3046.html", "2026-12-10")
# a length two shops list takes the last one here
GT2_6 = {**dict.fromkeys((122, 140, 158, 180, 200, 232, 260, 320, 350, 400, 450, 500, 600, 760, 860, 976, 1220, 1360, 1524), _HC),
         **dict.fromkeys((158, 188, 200, 280, 696, 848), _3D),
         **dict.fromkeys((110, 158, 200, 280, 300, 320, 400, 610, 852), _TT)}


def _board():
    with open(os.path.join(HERE, "..", "hardware", "ptz-driver.kicad_pcb")) as f:
        root = sexp.parse(f.read())
    pts = [(float(p[1]), float(p[2]))
           for g in root if isinstance(g, list) and g[0].startswith("gr_") and (sexp.find(g, "layer") or [0, 0])[1] == "Edge.Cuts"
           for p in g if isinstance(p, list) and p[0] in ("start", "end")]
    x0, y0 = min(x for x, _ in pts), min(y for _, y in pts)
    size = (round(max(x for x, _ in pts) - x0, 2), round(max(y for _, y in pts) - y0, 2))
    holes, drills = [], set()
    for fp in sexp.find_all(root, "footprint"):
        if "MountingHole" in fp[1]:
            at = sexp.find(fp, "at")
            holes.append((round(float(at[1]) - x0, 2), round(float(at[2]) - y0, 2)))
            drills.add(float(sexp.find(sexp.find(fp, "pad"), "drill")[1]))
    assert len(holes) == 4 and len(drills) == 1, "Rev B has four mounting holes of one size"
    return size, sorted(holes), drills.pop()


PCB_SIZE, PCB_HOLES, PCB_HOLE_D = _board()


def board_data_matches(d):
    """True when mechanica/base/board_data.json (base coordinates, y north) still describes this board."""
    x0, y0, x1, y1 = d["outline"]
    holes = sorted((round(x - x0, 1), round(y1 - y, 1)) for x, y in d["holes"])
    return (round(x1 - x0, 2), round(y1 - y0, 2)) == PCB_SIZE and holes == [(round(x, 1), round(y, 1)) for x, y in PCB_HOLES]


def belts_in_design():
    import belts
    import pan_layout
    import tilt_geom
    return ([("pan %s (pan_layout.SETUPS)" % n, s[1]) for n, s in pan_layout.SETUPS.items()]
            + [("pan sensor (pan_layout.SENSOR_BELT)", pan_layout.SENSOR_BELT)]
            + [("tilt %s (tilt_geom.SETUPS)" % n, s[1]) for n, s in tilt_geom.SETUPS.items()]
            + [("rig %s (belts.RIG_BELTS)" % n, b) for n, b in belts.RIG_BELTS.items()])


if __name__ == "__main__":
    print("board %.1f x %.1f mm, holes %.1f mm at %s" % (*PCB_SIZE, PCB_HOLE_D, ", ".join("(%.1f, %.1f)" % h for h in PCB_HOLES)))
    red = 0
    for name, length in belts_in_design():
        if length in GT2_6:
            print("ok   %-40s %4d mm  %s, %s" % (name, length, GT2_6[length][0], GT2_6[length][2]))
        else:
            red += 1
            print("red  %-40s %4d mm  not stocked; nearest %d and %d" % (name, length, max(x for x in GT2_6 if x < length), min(x for x in GT2_6 if x > length)))
    print("%d red" % red)
    sys.exit(1 if red else 0)
