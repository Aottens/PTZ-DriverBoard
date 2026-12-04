#!/usr/bin/env python3
"""The room the pan stage and the base need round the fixed driver board (specs/modules/pan.md, PAN-31..37).

  python3 mechanica/pan/pan_geom.py

Runs without Fusion. It reads the as-built numbers from build_pan.py, build_base.py and board_data.json (the board
is hardware/ptz-driver.kicad_pcb, Rev B as ordered, commit 59c37e0), measures them against the proposed minimums,
prints ok / FAIL per line and exits non-zero on a FAIL. Then it sizes two outer forms on those minimums.
It changes nothing as built: the as-built lines are meant to fail until the base and the stage are redrawn.

Every minimum below is Claude's number, a knob; the owner approved them on 2026-12-04 (gate 1). Figures marked "Fusion" were
measured in the model on 2026-11-28..30 (pan.md, Results) and are entered here by hand.

ponytail: plan-view chains and height stacks only, on boxes. No 3D interference, no belt path round the idlers
against the frame: check_pan.py in Fusion stays the check of a built model.
"""
import ast
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "base"))
sys.path.insert(0, os.path.join(HERE, ".."))
import belts  # noqa: E402
import stiffness as st  # noqa: E402


def consts(path):
    """The top-level literal constants of a build script, without importing it (it needs Fusion)."""
    out = {}
    for node in ast.parse(open(path, encoding="utf-8").read()).body:
        if isinstance(node, ast.Assign):
            try:
                value = ast.literal_eval(node.value)
            except ValueError:
                continue
            for t in node.targets:
                out.update({t.id: value} if isinstance(t, ast.Name) else dict(zip([e.id for e in t.elts], value)))
    return out


PAN = consts(os.path.join(HERE, "build_pan.py"))
BASE = consts(os.path.join(HERE, "..", "base", "build_base.py"))
P = {n: v for n, v, _ in BASE["PARAMS"] + PAN["PARAMS"]}
BOARD = json.load(open(os.path.join(HERE, "..", "base", "board_data.json")))

# --- the proposed minimums (PAN-31..37): knobs ---
MOTOR_ROOM = (42.3, 40.0)     # PAN-31: a NEMA 17 with square corners, this long (the tilt stage's R1). ASSUMED until the owner measures his motor
MOTOR_WALL, MOTOR_TAIL, MOTOR_EDGE, MOTOR_BOX = 1.0, 2.0, 1.0, 2.0   # PAN-31: to the wall, under the tail, to the board's edge, to a box on it
RUN, ADJUST = 1.5, 1.0        # PAN-32: turning or belt against fixed (as PAN-29 and TLT-11); a part slid to adjust, at the ends of its travel
WALL_MIN, LEDGE_MIN = 1.6, 2.0   # PAN-33: any printed wall; a ledge or lip under a bearing's ring
PLUG, PLUG_ROUND = 13.8, 2.0  # PAN-34: a JST XHP-4 housing across its corners (12.5 x 5.75), and the room all round it (the tilt stage's R2)
BUNDLE = 8.5                  # ASSUMED: 24 wires of 1.5 mm, 1.5 x sqrt(24) x 1.155
EXIT, LANE = 15.0, BUNDLE + RUN   # PAN-35: free under the bore's mouth (the bundle and an inside bend of 6.5); free height where the bundle runs
EXIT_W = BUNDLE + 2 * RUN     # PAN-35: over this width under the mouth
OVER_BOARD = 2.0              # PAN-36: deck and whatever hangs under it, over every box (PAN-03's number)
KEY_FREE = 1.0                # PAN-37: round a straight key's shank
SMD_H = 2.0                   # ASSUMED: tallest part on the board that is not a box (SOD-123, SOT-23, jumpers, test points)
BED, BED_EDGE = 256.0, 3.0    # the owner's Bambu Lab P1S (chat, 2026-12-04); free each side of a part on the bed (Claude's number)
SPARE = 1.85                  # the roomier size: on the radius, over the smallest, for what this calculation cannot see (Claude's number)
LONG = (280, 250)             # the next closed belts up from 270 and 240 mm, for the widest size

# --- as built ---
A = MOTOR_ROOM[0] / 2
C = -PAN["MOTOR_Y"]
BOARD_TOP = P["standoff_h"] + P["pcb_t"]                     # above the floor
SOUTH, NORTH = BOARD["outline"][1], BOARD["outline"][3]
BELT_Z = (11.65, 18.35)       # build_pan.refs: the drive belt's hull, 0.35 mm wider than the belt each side
ARM_Z, SEAT_Z = (24.2, 32.3), 40.8                           # build_pan.build_sensor
BELT_T = 1.6                  # the belt's band in plan, inside its hull (GT2: 1.38 thick)
BUILT = dict(name="as built", C=C, od=P["base_od"], wall=P["wall_t"], relief=P["motor_relief"], floor=P["floor_t"], interior=P["interior_h"],
             out=PAN["TRAVEL_OUT"], in_=PAN["TRAVEL_IN"], shift=0.0, turned=False, deck=PAN["DECK"][1], flange=PAN["FLANGE"][1], cover=PAN["COVER"][2])


def corner_r(g, diag=None):
    """How far the motor's outer corner is from the pan axis at full travel out: square, or chamfered to `diag`."""
    y = g["C"] + g["out"]
    if diag is None:
        return math.hypot(A, y + A)
    k = diag / math.sqrt(2) - A
    return max(math.hypot(k, y + A), math.hypot(A, y + k))


def axis_on_board(g):
    """The pan axis in the board's own coordinates (board_data.json), and how far the board's motor-side edge is from the axis."""
    d = -SOUTH - g["shift"]
    return (0.0, NORTH - d) if g["turned"] else (0.0, -g["shift"]), d


def under_mouth(g):
    """Height above the board's top face of the tallest thing within EXIT_W of the pan axis, and its name."""
    (x, y), _ = axis_on_board(g)
    hit = [(b["z"][1], b["ref"]) for b in BOARD["boxes"] if math.hypot(x - min(max(x, b["xy"][0]), b["xy"][2]), y - min(max(y, b["xy"][1]), b["xy"][3])) < EXIT_W / 2]
    return max(hit) if hit else (SMD_H, "parts under %.0f mm (ASSUMED)" % SMD_H)


def motor_side(g):
    """Gap from the motor at full travel in to the board's edge, and to the nearest box beside it."""
    _, d = axis_on_board(g)
    face = g["C"] - g["in_"] - A
    inset = min((NORTH - b["xy"][3]) if g["turned"] else (b["xy"][1] - SOUTH) for b in BOARD["boxes"] if b["xy"][0] < A + MOTOR_BOX and b["xy"][2] > -A - MOTOR_BOX)
    return face - d, face - d + inset


def key_gap(teeth, c):
    """A 2 mm key on a motor's inner screw against the belt's band, for the hull of a `teeth` pulley and the 16T: the larger of
    'inside the loop' and 'outside it'. Negative: the band lies over the key."""
    r1, r2 = teeth / math.pi + 0.8, 16 / math.pi + 0.8
    a = math.asin((r1 - r2) / c)
    (x1, y1), (x2, y2) = (r1 * math.cos(a), -r1 * math.sin(a)), (r2 * math.cos(a), -c - r2 * math.sin(a))
    xb = x1 + (x2 - x1) * ((-c + 15.5) - y1) / (y2 - y1)
    return max((xb - BELT_T) - (15.5 + 1.15), (15.5 - 1.15) - xb)


def size_lines(g):
    """The lines that depend on the outer size or on where the board lies: (criterion, text, value, at least, note)."""
    tall = sorted(((b["z"][1], b["ref"]) for b in BOARD["boxes"]), reverse=True)[:2]
    top, what = under_mouth(g)
    edge, box = motor_side(g)
    r_in = g["od"] / 2 - g["wall"]
    out = [("PAN-31", "motor's square corner to the wall, %.1f mm out" % g["out"], r_in + g["relief"] - corner_r(g), MOTOR_WALL, "belt centres %.2f, corner at r %.2f; with corners chamfered to 54 mm (ASSUMED in the base): %.2f" % (g["C"], corner_r(g), r_in + g["relief"] - corner_r(g, 54.0))),
           ("PAN-31", "wall left at the motor's relief", g["wall"] - g["relief"], g["wall"], "the full wall, no relief"),
           ("PAN-31", "under the tail of a %.0f mm motor" % MOTOR_ROOM[1], g["interior"] + PAN["MOTOR_FACE"] - MOTOR_ROOM[1], MOTOR_TAIL, "a 38 mm motor has %.1f" % (g["interior"] + PAN["MOTOR_FACE"] - 38.0)),
           ("PAN-31", "motor, %.1f mm in, to the board's edge" % g["in_"], edge, MOTOR_EDGE, "board %s, %.2f mm north of where it lies today" % ("turned half a turn" if g["turned"] else "as it lies", g["shift"])),
           ("PAN-31", "motor, %.1f mm in, to the nearest plug box" % g["in_"], box, MOTOR_BOX, "PAN-03 asks 2 mm of the motor too; check_pan.py measures the printed parts only"),
           ("PAN-35", "free under the bore's mouth", g["interior"] - BOARD_TOP - top + PAN["CAP"][0], EXIT, "over %s, %.1f mm wide round the axis" % (what, EXIT_W)),
           ("PAN-35", "free height for the bundle over the MCU module", g["interior"] - BOARD_TOP - [b for b in BOARD["boxes"] if b["ref"] == "A201"][0]["z"][1], LANE, "bundle of %.1f mm (ASSUMED)" % BUNDLE)]
    out += [("PAN-36", "deck over %s" % ref, g["interior"] - BOARD_TOP - z, OVER_BOARD, "box top %.2f mm above the board; a heat sink of 12 mm is ASSUMED" % z) for z, ref in tall]
    out.append(("bed", "free each side on a %.0f mm bed" % BED, (BED - g["od"]) / 2, BED_EDGE, "Bambu Lab P1S"))
    return out


def built_lines():
    """The lines the outer size does not move: (criterion, text, value, at least, note). Heights from build_pan.py."""
    p = PAN
    return [
        ("PAN-32", "stop block over the pulley", p["STOP_BLOCK_Z"] - p["PULLEY"][1], RUN, ""),
        ("PAN-32", "stop disc under the frame's plate", p["PLATE"][0] - p["DISC"][1], RUN, "check_pan.py asks 0.15"),
        ("PAN-32", "stop tooth under the carriage's arm", ARM_Z[0] - p["DISC"][1], RUN, ""),
        ("PAN-32", "pulley over the deck", p["PULLEY"][0] - p["DECK"][1], RUN, ""),
        ("PAN-32", "shaft's toothed ring over the plate", p["TEETH"][0] - p["PLATE"][1], RUN, ""),
        ("PAN-32", "sensor pulley's flange over the plate", p["S_TEETH"][0] - 0.6 - p["PLATE"][1], RUN, ""),
        ("PAN-32", "sensor pulley under the shaft's flange", p["FLANGE"][0] - p["S_TEETH"][1], RUN, "two parts turning on different axes"),
        ("PAN-32", "sensor belt over the plate", p["S_TEETH"][0] - p["PLATE"][1], RUN, ""),
        ("PAN-32", "sensor belt over the carriage's arm", 1.1, RUN, "Fusion"),
        ("PAN-32", "sensor belt under the seat", SEAT_Z - (p["S_TEETH"][0] + 6.3), RUN, ""),
        ("PAN-32", "drive belt over the motor's screw heads", BELT_Z[0] - (p["DECK"][1] + 2.2), RUN, "check_pan.py prints 0.00 here: it measures the idlers' bolts, which stand inside the hull drawn without idlers"),
        ("PAN-32", "drive belt over the deck", BELT_Z[0] - p["DECK"][1], RUN, ""),
        ("PAN-32", "drive belt under the stop block", p["STOP_BLOCK_Z"] - BELT_Z[1], RUN, ""),
        ("PAN-32", "cover round the flange", (p["COVER_HOLE_D"] - p["FLANGE_D"]) / 2, RUN, ""),
        ("PAN-32", "carriage's foot to the cover, at full travel", 2.03 - p["SENSOR_TRAVEL"], ADJUST, "Fusion; against a skin of %.1f mm, see PAN-33" % p["COVER_SKIN"]),
        ("PAN-33", "cover's wall outside the carriage's foot", p["COVER_SKIN"], p["COVER_WALL"], "the full wall, no skin"),
        ("PAN-33", "lip in the deck under the lower bearing", p["DECK"][1] - p["BEARING_L"][1], LEDGE_MIN, "carries the bearing load (PAN-12)"),
        ("PAN-33", "ledge under the upper bearing", p["BEARING_U"][0] - p["PLATE"][0], LEDGE_MIN, ""),
        ("PAN-33", "shaft's wall outside the tie screws", P["shaft_d"] / 2 - p["TIE_R"] - P["m3_clear_d"] / 2, WALL_MIN, ""),
        ("PAN-33", "cap's wall beside the nut pockets", 0.95, WALL_MIN, "Fusion"),
        ("PAN-33", "flange beside the tie screws' heads", 1.1, WALL_MIN, "Fusion"),
        ("PAN-33", "idler spacer at its nut", 1.0, WALL_MIN, "Fusion"),
        ("PAN-33", "sensor seat at the board's pocket", 1.3, WALL_MIN, "Fusion"),
        ("PAN-34", "round an XHP-4 housing in the bore", (P["cable_bore_d"] - PLUG) / 2, PLUG_ROUND, "bore %.0f mm; PAN-11 asks 18" % P["cable_bore_d"]),
        ("PAN-37", "key on a motor's inner screw to the belt, 6.25:1", key_gap(100, belts.center_distance(240, 16, 100)), KEY_FREE, "negative: the belt lies over the screw"),
        ("PAN-37", "the same, hull of the 120T without idlers", key_gap(120, C), KEY_FREE, "at 7.5:1 the idlers pull the belt in over these screws: not drawn"),
    ]


def stack():
    """Heights above the rim with every running gap at RUN and the lip at LEDGE_MIN; part thicknesses as built."""
    p = PAN
    deck = p["BEARING_L"][1] + LEDGE_MIN
    pulley = deck + RUN + (p["PULLEY"][1] - p["PULLEY"][0])
    tooth = pulley + RUN + (p["DISC"][1] - p["STOP_BLOCK_Z"])          # the block over the pulley, the tooth as far into the block as built
    plate = tooth + RUN + (p["PLATE"][1] - p["PLATE"][0])
    belt = plate + RUN + 0.6 + 6.3                                    # the sensor pulley's flange, the belt's hull
    flange = belt + RUN + (p["FLANGE"][1] - p["FLANGE"][0])
    return deck, flange, flange + (p["COVER"][2] - p["FLANGE"][1])


def option(name, od=None, turned=False, interior=None, c=C):
    """An outer size on the minimums, margins zero by construction unless od or interior is given."""
    g = dict(BUILT, name=name, relief=0.0, turned=turned, C=c)
    edge, box = motor_side(g)
    g["shift"] = max(MOTOR_EDGE - edge, MOTOR_BOX - box, 0.0)
    g["od"] = od or 2 * (corner_r(g) + MOTOR_WALL + g["wall"])
    need = {"motor": MOTOR_ROOM[1] + MOTOR_TAIL - PAN["MOTOR_FACE"], "cable exit": EXIT - PAN["CAP"][0] + under_mouth(g)[0] + BOARD_TOP,
            "tallest box": max(b["z"][1] for b in BOARD["boxes"]) + OVER_BOARD + BOARD_TOP}
    g["interior"] = interior or max(need.values())
    g["deck"], g["flange"], g["cover"] = stack()
    g["sets"] = max(need, key=need.get) if not interior else "given"
    return g


def cost(g):
    r, h = g["od"] / 2, g["floor"] + g["interior"] + g["cover"]
    solid = math.pi * r ** 2 * (g["floor"] + g["deck"] + 1.6) + 2 * math.pi * (r - 1.5) * (g["wall"] * g["interior"] + 2.0 * (g["cover"] - g["deck"]))   # floor, deck, lid, the two walls
    sole = 0.5 * 1270 * math.pi * (r / 1000) ** 4 * 0.010              # kg m2: a tilt sole of the base's diameter, 10 mm of solid PETG (ASSUMED), about the pan axis
    k = [1 / (1 / st.stiffness(g["deck"], held, A=r - g["wall"] - BASE["BOSS_R_IN"], B=51.0) + 1 / st.stiffness(9.0, held, A=43.0, B=21.0)) for held in (False, True)]
    return h, math.pi * r ** 2 * h / 1000, solid / 1000, sole, math.degrees(1 / k[0])


def report(lines):
    bad = 0
    for crit, text, v, least, note in lines:
        bad += v < least - 1e-6
        print("  %s %s %s: %.2f mm, at least %.1f%s" % ("ok  " if v >= least - 1e-6 else "FAIL", crit, text, v, least, " (%s)" % note if note else ""))
    return bad


if __name__ == "__main__":
    assert abs(corner_r(BUILT, 54.0) - 80.18) < 0.01 and abs(motor_side(BUILT)[0] - 0.35) < 1e-6           # the hand calculation in pan.md
    assert abs(stack()[1] - 53.9) < 1e-6 and under_mouth(BUILT)[1] == "A201"
    print("As built: base of %.0f x %.0f mm, flange %.1f and cover %.1f mm above the rim (%.1f mm in all)" % (BUILT["od"], BUILT["floor"] + BUILT["interior"], BUILT["flange"], BUILT["cover"], cost(BUILT)[0]))
    bad = report(size_lines(BUILT) + built_lines())
    length, wrap = belts.belt_with_idlers(16, 120, C, *PAN["IDLERS"][1])
    print("  note 7.5:1 path round the idlers (belts.py): %.1f mm of belt, idler flange %.1f mm from the 16T's flange (ASSUMED r %.1f), both turning" % (
        length, math.hypot(PAN["IDLERS"][1][0], PAN["IDLERS"][1][1] + C) - belts.PULLEY_FLANGE_R - belts.IDLER_FLANGE_R, belts.PULLEY_FLANGE_R))
    print("  %d lines under their proposed minimum as built\n" % bad)

    options = [option("smallest: board turned half a turn", turned=True), option("smallest, board as it lies"),
               option("roomier: board as it lies", od=option("")["od"] + 2 * SPARE)]
    c_long = belts.center_distance(LONG[1], 16, 100)
    options.append(option("widest: belts of %d and %d mm, board as it lies" % LONG, c=c_long))
    print("widest: 16T to 100T on %d mm: centres %.2f mm, %.1f teeth in mesh (%.1f on 240 mm). 16T to 120T on %d mm needs its idlers moved: not solved here\n" % (
        LONG[1], c_long, belts.teeth_in_mesh(c_long, 16, 100), belts.teeth_in_mesh(belts.center_distance(240, 16, 100), 16, 100), LONG[0]))
    h0, v0, s0, j0, _ = cost(BUILT)
    for g in options:
        h, v, s, j, tip = cost(g)
        (x, y), d = axis_on_board(g)
        print("%s: base of %.1f x %.1f mm (interior %.1f, set by: %s), flange %.1f and cover %.1f mm above the rim, %.1f mm in all" % (
            g["name"], g["od"], g["floor"] + g["interior"], g["interior"], g["sets"], g["flange"], g["cover"], h))
        print("  board's motor-side edge %.2f mm from the pan axis; the axis over the board's point (%.1f, %.2f)" % (d, x, y))
        print("  against as built: %+.1f mm wide, %+.1f mm tall; envelope %.0f cm3 (%+.0f %%); printed shells if solid about %.0f cm3 (%+.0f %%)" % (g["od"] - BUILT["od"], h - h0, v, 100 * (v / v0 - 1), s, 100 * (s / s0 - 1)))
        print("  a sole of this diameter adds %.2f g m2 about the pan axis, against about 16 for a 2 kg camera 90 mm off it; deck and plate tip %.4f degrees per N m (as built %.4f)" % ((j - j0) * 1000, tip, cost(BUILT)[4]))
        print("  base beside a camera of 125 / 150 mm: %.2f / %.2f times as wide (as built %.2f / %.2f); tilt block model F asks a sole of 168: %+.1f mm on the radius" % (
            g["od"] / 125, g["od"] / 150, BUILT["od"] / 125, BUILT["od"] / 150, (g["od"] - 168) / 2))
        bad += report(size_lines(g))
        print("  not moved by the outer size, to be met in the layout: PAN-32 (heights above are stacked on %.1f mm), PAN-33, PAN-34 (a 6807 pair), PAN-37\n" % RUN)
    sys.exit(1 if bad else 0)
