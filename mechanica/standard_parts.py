#!/usr/bin/env python3
"""The fixed inputs of the mechanics: the design goes towards these, not they towards the design (CLAUDE.md,
"Mechanics rules"; specs/modules/head-v2.md, phase 0). Run: python3 mechanica/standard_parts.py

SHOPS: the shops the owner accepts (DECISIONS.md, 2026-12-10). A part or belt from any other shop is not a fixed input.
GT2_6: closed GT2 belts of 6 mm, by length in mm, with the accepted shop that lists it, its page and the day it was read.
  A length joins only from a shop page that was read; a search result is not enough.
PCB_*: the Rev B board, read from hardware/ptz-driver.kicad_pcb; x east and y south from its north-west corner.
PARTS: one slot per bought part's dimension, None until the owner measures it (tests/hardware/measure-sheet.md,
  same key). A design script reads a slot only through measured(), which raises Unmeasured on an empty slot.

The check prints every belt as ok or red, every empty slot, and exits 1 when a v2 geometry script
(mechanica/v2/**/*_geom.py) reads an empty slot, a counted belt is not stocked, or a slot is missing from the sheet.
"""
import glob
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path[:0] = [os.path.join(ROOT, "hardware", "tools"), HERE, os.path.join(HERE, "pan"), os.path.join(HERE, "tilt")]
import sexp  # noqa: E402

SHOPS = ("TinyTronics", "Reichelt", "Kiwi Electronics", "3DJake", "123-3D", "Amazon.nl", "Amazon.de",
         "AliExpress (long lead time)")

_TT = ("TinyTronics", "https://www.tinytronics.nl/en/mechanics-and-actuators/parts/timing-belts", "2026-12-10")
_3D = ("123-3D", "https://www.123-3d.nl/3D-printer-onderdelen/Mechanica/Riemen-p3046.html", "2026-12-10")
# a length two shops list takes the last one here
GT2_6 = {**dict.fromkeys((158, 188, 200, 280, 696, 848), _3D),
         **dict.fromkeys((110, 158, 200, 280, 300, 320, 400, 610, 852), _TT)}
assert all(s[0] in SHOPS for s in GT2_6.values()), "a belt from a shop the owner does not accept"


def _board():
    with open(os.path.join(ROOT, "hardware", "ptz-driver.kicad_pcb")) as f:
        root = sexp.parse(f.read())
    pts = [(float(p[1]), float(p[2]))
           for g in root if isinstance(g, list) and g[0].startswith("gr_") and (sexp.find(g, "layer") or [0, 0])[1] == "Edge.Cuts"
           for p in g if isinstance(p, list) and p[0] in ("start", "end")]
    x0, y0 = min(x for x, _ in pts), min(y for _, y in pts)
    size = (round(max(x for x, _ in pts) - x0, 2), round(max(y for _, y in pts) - y0, 2))
    holes, drills, conns = [], set(), {}
    for fp in sexp.find_all(root, "footprint"):
        at = sexp.find(fp, "at")
        xy = (round(float(at[1]) - x0, 2), round(float(at[2]) - y0, 2))
        ref = next(p[2] for p in fp if isinstance(p, list) and p[0] == "property" and p[1] == "Reference")
        if "MountingHole" in fp[1]:
            holes.append(xy)
            drills.add(float(sexp.find(sexp.find(fp, "pad"), "drill")[1]))
        elif ref[0] == "J" and ref[1].isdigit() or fp[1].split(":")[1] in ("ESP32-S3-DevKitC-1", "WIZ850io"):
            conns[ref] = (fp[1].split(":")[1], *xy, float(at[3]) if len(at) > 3 else 0.0)
    assert len(holes) == 4 and len(drills) == 1, "Rev B has four mounting holes of one size"
    return size, sorted(holes), drills.pop(), dict(sorted(conns.items()))


PCB_SIZE, PCB_HOLES, PCB_HOLE_D, PCB_CONNECTORS = _board()   # connectors: ref -> (footprint, x, y, rotation in degrees)

# Bought parts, in mm. Key = "<part>.<dimension>", as named and drawn in tests/hardware/measure-sheet.md.
PARTS = dict.fromkeys((
    # the owner's test motors, NEMA 17 (pan and tilt)
    "motor_pan.square", "motor_pan.length", "motor_pan.boss_d", "motor_pan.boss_h", "motor_pan.shaft_d",
    "motor_pan.shaft_len", "motor_pan.hole_pitch", "motor_pan.thread_depth",
    "motor_pan.lead_w", "motor_pan.lead_h", "motor_pan.lead_out", "motor_pan.lead_from_back",
    "motor_tilt.square", "motor_tilt.length", "motor_tilt.boss_d", "motor_tilt.boss_h", "motor_tilt.shaft_d",
    "motor_tilt.shaft_len", "motor_tilt.hole_pitch", "motor_tilt.thread_depth",
    "motor_tilt.lead_w", "motor_tilt.lead_h", "motor_tilt.lead_out", "motor_tilt.lead_from_back",
    # bearings
    "bearing_pan.d", "bearing_pan.D", "bearing_pan.B",
    "bearing_tilt.d", "bearing_tilt.D", "bearing_tilt.B",
    "bearing_idler.d", "bearing_idler.D", "bearing_idler.B", "bearing_idler.flange_d", "bearing_idler.flange_t",
    # GT2 16T motor pulley
    "pulley_16t.bore", "pulley_16t.flange_d", "pulley_16t.flange_t", "pulley_16t.hub_d", "pulley_16t.hub_len",
    "pulley_16t.total_len", "pulley_16t.between_flanges",
    # angle sensor boards and their magnet
    "sensor_tilt.w", "sensor_tilt.h", "sensor_tilt.t", "sensor_tilt.chip_dx", "sensor_tilt.chip_dy",
    "sensor_tilt.pads_from_edge", "sensor_tilt.hole_d", "sensor_tilt.hole_pitch",
    "sensor_pan.w", "sensor_pan.h", "sensor_pan.t", "sensor_pan.chip_dx", "sensor_pan.chip_dy",
    "sensor_pan.pads_from_edge", "sensor_pan.hole_d", "sensor_pan.hole_pitch",
    "magnet.d", "magnet.h",
    # screws and inserts
    "insert_m3.d", "insert_m3.len", "insert_m3_short.d", "insert_m3_short.len",
    "insert_quarter.d", "insert_quarter.len", "insert_3_8.d", "insert_3_8.len",
    "screw_m3_912.head_d", "screw_m3_912.head_h", "screw_m3_7991.head_d",
    # plugs and cables of the head's harness
    "plug_xh4.w", "plug_xh4.t", "plug_xh4.len", "plug_ph4.w", "plug_ph4.t", "plug_ph4.len",
    "cable_motor.d", "cable_sensor.d",
    # camera, bracket and clamp (the owner's; the head is sized on an envelope, this is one example)
    "camera.w", "camera.h", "camera.d", "camera.thread_from_front", "camera.thread_from_side", "camera.lens_axis_h",
    "camera.lens_d", "camera.lens_len",
    "clamp.w", "clamp.l", "clamp.h", "clamp.knob_d", "clamp.knob_out",
    "bracket.leg_w", "bracket.leg_t", "bracket.len",
))


SCRIPT_WARN = 300   # lines; head-v2.md H2-07


class Unmeasured(LookupError):
    pass


def measured(key):
    """The owner's number for a slot; raises Unmeasured while the slot is empty."""
    if PARTS[key] is None:
        raise Unmeasured("Unmeasured: %s (tests/hardware/measure-sheet.md)" % key)
    return PARTS[key]


def board_data_matches(d):
    """True when mechanica/base/board_data.json (base coordinates, y north) still describes this board."""
    x0, y0, x1, y1 = d["outline"]
    holes = sorted((round(x - x0, 1), round(y1 - y, 1)) for x, y in d["holes"])
    return (round(x1 - x0, 2), round(y1 - y0, 2)) == PCB_SIZE and holes == [(round(x, 1), round(y, 1)) for x, y in PCB_HOLES]


def belts():
    """(name, length, counted): the first head design (head-v2.md) and the dropped rig (DECISIONS.md, 2026-12-10)
    are reference only. S1-42 and S1-43 add the v2 belts here, counted."""
    import belts as rig
    import pan_layout
    import tilt_geom
    return ([("ref pan %s (pan_layout.SETUPS)" % n, s[1], False) for n, s in pan_layout.SETUPS.items()]
            + [("ref pan sensor (pan_layout.SENSOR_BELT)", pan_layout.SENSOR_BELT, False)]
            + [("ref tilt %s (tilt_geom.SETUPS)" % n, s[1], False) for n, s in tilt_geom.SETUPS.items()]
            + [("ref rig %s (belts.RIG_BELTS)" % n, b, False) for n, b in rig.RIG_BELTS.items()])


if __name__ == "__main__":
    try:
        measured("magnet.d")
        raise AssertionError("measured() must raise on an empty slot")
    except Unmeasured:
        pass
    red = 0
    print("board %.1f x %.1f mm, holes %.1f mm at %s" % (*PCB_SIZE, PCB_HOLE_D, ", ".join("(%.1f, %.1f)" % h for h in PCB_HOLES)))
    for ref, (fp, x, y, rot) in PCB_CONNECTORS.items():
        print("     %-5s %-45s at (%5.1f, %5.1f) rot %3.0f" % (ref, fp, x, y, rot))
    print("\nbelts (accepted shops: %s)" % ", ".join(SHOPS))
    for name, length, counted in belts():
        if length in GT2_6:
            print("ok   %-42s %4d mm  %s, %s" % (name, length, GT2_6[length][0], GT2_6[length][2]))
        else:
            red += counted
            print("red  %-42s %4d mm  not stocked; nearest %s and %s%s" % (
                name, length, max((x for x in GT2_6 if x < length), default="-"),
                min((x for x in GT2_6 if x > length), default="-"), "" if counted else "  (reference, not counted)"))
    empty = [k for k, v in PARTS.items() if v is None]
    print("\n%d of %d part slots unmeasured:" % (len(empty), len(PARTS)))
    for part in dict.fromkeys(k.split(".")[0] for k in empty):
        print("     %-15s %s" % (part, ", ".join(k.split(".")[1] for k in empty if k.startswith(part + "."))))
    with open(os.path.join(ROOT, "tests", "hardware", "measure-sheet.md")) as f:
        sheet = f.read()
    for key in PARTS:
        if "`%s`" % key not in sheet:
            red += 1
            print("red  slot %s is not on tests/hardware/measure-sheet.md" % key)
    for script in sorted(glob.glob(os.path.join(HERE, "v2", "**", "*_geom.py"), recursive=True)):
        run = subprocess.run([sys.executable, script], capture_output=True, text=True)
        reads = [l for l in (run.stdout + run.stderr).splitlines() if "Unmeasured:" in l]
        red += bool(reads)
        print("%s  %s%s" % ("red" if reads else "ok ", os.path.relpath(script, ROOT), (": " + reads[-1]) if reads else ""))
    for script in sorted(glob.glob(os.path.join(HERE, "v2", "**", "*.py"), recursive=True)):
        n = sum(1 for _ in open(script))
        if n > SCRIPT_WARN:   # H2-07: a sign, not a fail
            print("warn %s has %d lines (over %d): is the design too complex?" % (os.path.relpath(script, ROOT), n, SCRIPT_WARN))
    print("%d red" % red)
    sys.exit(1 if red else 0)
