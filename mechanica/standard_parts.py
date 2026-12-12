#!/usr/bin/env python3
"""The fixed inputs of the mechanics: the design goes towards these, not they towards the design (CLAUDE.md,
"Mechanics rules"; specs/modules/head-v2.md, phase 0). Run: python3 mechanica/standard_parts.py

SHOPS: the shops the owner accepts (DECISIONS.md, 2026-12-10). A part or belt from any other shop is not a fixed input.
GT2_6: closed GT2 belts of 6 mm, by length in mm, with the accepted shop that lists it, its page and the day it was read.
  A length joins only from a shop page that was read; a search result is not enough.
PCB_*: the Rev B board, read from hardware/ptz-driver.kicad_pcb; x east and y south from its north-west corner.
PARTS: one slot per bought part's dimension, in mm. CATALOGUE fills every slot a maker, standard or datasheet fixes,
  each with its source (marked `catalogue`); the rest is None until the owner measures it
  (tests/hardware/measure-sheet.md, same key). A design script reads a slot only through measured(), which raises
  Unmeasured on an empty slot.

The check prints every belt as ok or red, every catalogue source and empty slot, and exits 1 when a v2 geometry script
(mechanica/v2/**/*_geom.py) reads an empty slot, a counted belt is not stocked, an owner's slot is missing from the
sheet or a catalogue slot is still on it.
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

# The owner's slots: nothing published fixes them. Key = "<part>.<dimension>", as named and drawn in
# tests/hardware/measure-sheet.md. A number he reports replaces its None.
PARTS = dict.fromkeys((
    # 17HS15-1504S-X1 (both axes, DECISIONS.md 2026-12-11): the drawing gives the plug's width and how far it stands
    # out, not its height along the motor or its distance from the back
    "motor_pan.lead_h", "motor_pan.lead_from_back", "motor_tilt.lead_h", "motor_tilt.lead_from_back",
    # GT2 16T motor pulley: no accepted shop publishes a drawing, and makers differ
    "pulley_16t.flange_d", "pulley_16t.flange_t", "pulley_16t.hub_d", "pulley_16t.hub_len",
    "pulley_16t.total_len", "pulley_16t.between_flanges",
    # clone angle sensor boards and their magnet: the same white AS5600 board on both axes (owner, 2026-12-10), measured
    # once; the owner's number goes into both keys
    "sensor_tilt.w", "sensor_tilt.h", "sensor_tilt.t", "sensor_tilt.chip_dx", "sensor_tilt.chip_dy",
    "sensor_tilt.pads_from_edge", "sensor_tilt.hole_d", "sensor_tilt.hole_pitch",
    "sensor_pan.w", "sensor_pan.h", "sensor_pan.t", "sensor_pan.chip_dx", "sensor_pan.chip_dy",
    "sensor_pan.pads_from_edge", "sensor_pan.hole_d", "sensor_pan.hole_pitch",
    "magnet.d", "magnet.h",
    # camera, bracket and clamp (the owner's; the head is sized on an envelope, this is one example)
    "camera.w", "camera.h", "camera.d", "camera.thread_from_front", "camera.thread_from_side", "camera.lens_axis_h",
    "camera.lens_d", "camera.lens_len",
    "clamp.w", "clamp.l", "clamp.h", "clamp.knob_d", "clamp.knob_out",
    "bracket.leg_w", "bracket.leg_t", "bracket.len",
))

# `catalogue` slots: source (with the day it was read) -> values. Bearing seats and insert holes are printed at these
# sizes and the part is pressed in (specs/modules/head-v2.md, "Fits").
CATALOGUE = {
    # insert: d = d1, the knurl's outside; hole = d3; len = L. Ruthex's minimum wall W round the hole: M3 1.6,
    # 1/4" 3.3, 3/8" 6.0; hole depth L + 1 minimum.
    "Ruthex size table on ruthex.de (RX-M3x5.7, RX-M3Sx4.0, RX-1/4x6.4, RX-3/8x12.7), 2026-12-10": {
        "insert_m3.d": 4.6, "insert_m3.len": 5.7, "insert_m3.hole": 4.0,
        "insert_m3_short.d": 4.6, "insert_m3_short.len": 4.0, "insert_m3_short.hole": 4.0,
        "insert_quarter.d": 8.7, "insert_quarter.len": 6.4, "insert_quarter.hole": 8.0,
        "insert_3_8.d": 12.6, "insert_3_8.len": 12.7, "insert_3_8.hole": 11.9},
    "SKF 61807 (6807), ISO dimension series 18; RS 207-6962, 2026-12-10": {
        "bearing_pan.d": 35.0, "bearing_pan.D": 47.0, "bearing_pan.B": 7.0},
    "SKF 61806 (6806), ISO dimension series 18; RS 207-6960, 2026-12-10": {
        "bearing_tilt.d": 30.0, "bearing_tilt.D": 42.0, "bearing_tilt.B": 7.0},
    "F623-ZZ datasheet, miniaturebearings.com.au, 2026-12-10": {
        "bearing_idler.d": 3.0, "bearing_idler.D": 10.0, "bearing_idler.B": 4.0,
        "bearing_idler.flange_d": 11.5, "bearing_idler.flange_t": 1.0},
    # 17HS15-1504S-X1, pan and tilt alike. square and length are the drawing's maximum (42.3, 40; the page title says 39,
    # the drawing, specification and series table say 40: the larger is taken); shaft_len from the mounting face, +-1;
    # thread_depth is the minimum; mass in grams. Plug on the motor: HX PH-6Y, six positions of which four are used,
    # lead_w = its width (16), lead_out = how far it stands outside the 42.3 square (6.5); the drawing gives neither
    # its height along the motor nor its distance from the back, and names no JST housing: those two slots stay empty
    "StepperOnline 17HS15-1504S-X1 product page and dimension drawing (omc-stepperonline.com), 2026-12-11": {
        "%s.%s" % (axis, k): v for axis in ("motor_pan", "motor_tilt") for k, v in {
            "square": 42.3, "length": 40.0, "boss_d": 22.0, "boss_h": 2.0, "shaft_d": 5.0, "shaft_len": 24.0,
            "hole_pitch": 31.0, "thread_depth": 4.5, "mass": 280, "lead_w": 16.0, "lead_out": 6.5}.items()},
    # belt.t: published as 1.38 (generic GT2) and 1.52 (Gates); the larger is the safe side (DECISIONS.md, 2026-12-11)
    "GT2 belt thickness, Gates' published 1.52 mm; owner's choice 2026-12-11": {"belt.t": 1.52},
    "TinyTronics 001773, GT2 pulley 16T for a 5 mm shaft, 2026-12-10": {"pulley_16t.bore": 5.0},
    "the 6 mm belts of GT2_6 above": {"belt.w": 6.0},
    "ISO 4762 (DIN 912) M3, accu-components.com SSC-M3-20-A2, 2026-12-10": {
        "screw_m3_912.head_d": 5.5, "screw_m3_912.head_h": 3.0},
    "DIN 7991 M3 table, boltsparts.github.io, 2026-12-10": {"screw_m3_7991.head_d": 6.0},
    # w, t (over the rib), len = the housing alone
    "JST eXH.pdf p.4, XHP-4, read 2026-12-04 (specs/modules/headboard.md)": {
        "plug_xh4.w": 12.3, "plug_xh4.t": 5.95, "plug_xh4.len": 7.5},
    "JST ePH.pdf p.3, PHR-4, read 2026-12-04 (specs/modules/headboard.md)": {
        "plug_ph4.w": 9.8, "plug_ph4.t": 4.5, "plug_ph4.len": 6.85},
    # upper bound, not a measured cable: four wires of the thickest insulation the contact takes, (1 + sqrt 2) x OD
    "JST's largest insulation, XH 1.9 and PH 1.5 mm, as a bundle of four": {
        "cable_motor.d": 4.6, "cable_sensor.d": 3.6},
}
for _source, _dims in CATALOGUE.items():
    assert not PARTS.keys() & _dims.keys(), "a slot filled twice: %s" % _source
    PARTS.update(_dims)
FROM_CATALOGUE = {k for d in CATALOGUE.values() for k in d}


SCRIPT_WARN = 300   # lines; head-v2.md H2-07


class Unmeasured(LookupError):
    pass


def measured(key):
    """A slot's number, from the catalogue or the owner; raises Unmeasured while the slot is empty."""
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
    print("\ncatalogue:")
    for source, dims in CATALOGUE.items():
        print("     %2d  %s" % (len(dims), source))
    print("\n%d of %d part slots unmeasured (%d from the catalogue):" % (len(empty), len(PARTS), len(FROM_CATALOGUE)))
    for part in dict.fromkeys(k.split(".")[0] for k in empty):
        print("     %-15s %s" % (part, ", ".join(k.split(".")[1] for k in empty if k.startswith(part + "."))))
    with open(os.path.join(ROOT, "tests", "hardware", "measure-sheet.md")) as f:
        sheet = f.read()
    for key in PARTS:
        if ("`%s`" % key in sheet) == (key in FROM_CATALOGUE):
            red += 1
            print("red  slot %s %s tests/hardware/measure-sheet.md"
                  % (key, "is from the catalogue but still on" if key in FROM_CATALOGUE else "is not on"))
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
