#!/usr/bin/env python3
"""Base and pan stage on Ø174, checked against their minimums (specs/modules/pan.md, PAN-31..38; S1-07).

  python3 mechanica/pan/pan_geom.py

Runs without Fusion. The layout is pan_layout.py; the board is board_data.json (hardware/ptz-driver.kicad_pcb, Rev B
as ordered); fits and wall sizes are the PARAMS of build_base.py. Prints ok / FAIL per line and exits non-zero on a
FAIL. The stage as built at Ø165 is not measured here any more: its 28 failing lines are in git (bd5a2d4) and in
pan.md, "What is under a sensible minimum today".

Every minimum below is Claude's number, a knob; the owner approved PAN-31..37 on 2026-12-04 (gate 1) and PAN-38
on 2026-12-06 (S1-15).

ponytail: plan-view chains and height stacks on boxes, circles and belt bands. No 3D interference: check_pan.py in
Fusion stays the check of a built model (S1-09).
"""
import ast
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import belts  # noqa: E402
import pan_layout as L  # noqa: E402
import standard_parts  # noqa: E402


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


BASE = consts(os.path.join(HERE, "..", "base", "build_base.py"))
P = {n: v for n, v, _ in BASE["PARAMS"]}
BOARD = json.load(open(os.path.join(HERE, "..", "base", "board_data.json")))
assert standard_parts.board_data_matches(BOARD), "board_data.json is not this board: run mechanica/base/board_data.py"

# --- the minimums (PAN-31..38): knobs ---
MOTOR_WALL, MOTOR_TAIL, MOTOR_EDGE, MOTOR_BOX = 1.0, 2.0, 1.0, 2.0   # PAN-31: to the wall, under the tail, to the board's edge, to a box on it
RUN, ADJUST = 1.5, 1.0        # PAN-32: turning or belt against fixed; a part slid to adjust, at the ends of its travel
WALL_MIN, LEDGE_MIN = 1.6, 2.0   # PAN-33: any printed wall; a ledge or lip under a bearing's ring
PLUG, PLUG_ROUND = 13.8, 2.0  # PAN-34: a JST XHP-4 housing across its corners, and the room all round it
WIRE = 1.5                    # ASSUMED: a wire's diameter; a bundle of n is 1.5 x sqrt(n) x 1.155
EXIT = 15.0                   # PAN-35: free under the bore's mouth
OVER_BOARD = 2.0              # PAN-36: deck and whatever hangs under it, over every box
PHR4, SLOT_ROUND = (9.9, 4.5), 1.0   # PAN-38: the sensor cable's PHR-4 housing (ASSUMED) and the room round it in the deck's slot
KEY_FREE = 1.0                # PAN-37: round a straight key's shank
KEY = {2.5: 1.445, 2.0: 1.155}   # a hex key's radius across its corners: 2.5 mm for a cap head, 2 mm for a countersunk one
SMD_H = 2.0                   # ASSUMED: tallest part on the board that is not a box
BED, BED_EDGE = 256.0, 3.0    # the owner's Bambu Lab P1S; free each side of a part on the bed (Claude's number)
SLACK_IN, TENSION_OUT = 0.2, 1.0   # PAN-06 (0.2 approved 2026-12-05): slide travel left inwards of a tight belt, for a belt 0.4 mm short (ASSUMED tolerance), and outwards to tension it
SCREW_GRIP = 4.0              # Claude's number: thread of an M3 in its insert
BELT_IN, BELT_OUT, BELT_HALF_W = 1.0, 0.4, 3.35   # a GT2 belt round its pitch line: teeth, back; half its hull's width (6 mm and 0.35)
FOOT_D = 12.0                 # ASSUMED: a stick-on foot

# --- derived ---
A = L.MOTOR_SQ / 2
R_OUT = L.BASE_OD / 2
R_IN = R_OUT - P["wall_t"]
BOARD_TOP = P["standoff_h"] + P["pcb_t"]                     # above the floor
UNDER_DECK = L.INTERIOR_H - BOARD_TOP                        # the deck's underside above the board's top face
C_IN, C_OUT = L.BELT_C - L.TRAVEL_IN, L.BELT_C + L.TRAVEL_OUT
BELT_PLANE = 16.0                                            # owner's ruling 2026-12-06: the belt plane stays at 16, not the pulley's middle (17)
BELT_Z = (BELT_PLANE - BELT_HALF_W, BELT_PLANE + BELT_HALF_W)
RING_R = L.RING_TEETH / math.pi - 0.25                       # a GT2 pulley's tip radius
NUT_HALF = (5.5 + 2 * P["fit_clr"]) / 2                      # an M3 nut's pocket, across its flats
CAP_R = L.CAP_D / 2                                          # the cap under the lower bearing
NUT_T, BRIDGE_MAX = 2.4, 26.0                                # an M3 nut (DIN 934); the longest bridge a print may hold (BASE-14's number)


def bundle(n):
    return WIRE * math.sqrt(n) * 1.155


def to_base(x, y):
    ax, ay = L.BOARD_AXIS
    return (ax - x, ay - y) if L.BOARD_TURNED else (x - ax, y - ay)


def rect(x0, y0, x1, y1):
    return (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


BOXES = [dict(ref=b["ref"], xy=rect(*to_base(*b["xy"][:2]), *to_base(*b["xy"][2:])), z=b["z"]) for b in BOARD["boxes"]]
BOARD_RECT = rect(*to_base(*BOARD["outline"][:2]), *to_base(*BOARD["outline"][2:]))
BOX = {b["ref"]: b for b in BOXES}


def polar(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def pt_rect(p, r):
    return math.hypot(max(r[0] - p[0], 0.0, p[0] - r[2]), max(r[1] - p[1], 0.0, p[1] - r[3]))


def rect_gap(a, b):
    return math.hypot(max(a[0] - b[2], 0.0, b[0] - a[2]), max(a[1] - b[3], 0.0, b[1] - a[3]))


def along(pts, step=0.5):
    """Points every `step` along a polyline."""
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        out += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    return out


# --- the drive belt ---
def belt_path(circles):
    """Length, spans (from, to) and wraps (radians) of a belt round [(centre, pitch radius, +1 teeth side / -1 back)], in the order it runs."""
    spans, total, n = [], 0.0, len(circles)
    for i in range(n):
        (c1, r1, s1), (c2, r2, s2) = circles[i], circles[(i + 1) % n]
        ang, length = belts._tangent(c1, r1 * s1, c2, r2 * s2)
        nx, ny = math.sin(ang), -math.cos(ang)
        spans.append(((c1[0] + r1 * s1 * nx, c1[1] + r1 * s1 * ny), (c2[0] + r2 * s2 * nx, c2[1] + r2 * s2 * ny), ang))
        total += length
    wraps = [(circles[i][2] * (spans[i][2] - spans[i - 1][2])) % (2 * math.pi) for i in range(n)]
    return total + sum(c[1] * w for c, w in zip(circles, wraps)), spans, wraps


def circles(setup, c):
    teeth, _, idlers = L.SETUPS[setup]
    big, small = ((0.0, 0.0), belts.pitch_d(teeth) / 2, 1), ((0.0, -c), belts.pitch_d(16) / 2, 1)
    return [big, (L.IDLERS[0], belts.IDLER_PITCH_R, -1), small, (L.IDLERS[1], belts.IDLER_PITCH_R, -1)] if idlers else [big, small]


def tight(setup):
    """The belt centres at which this set-up's belt is tight."""
    lo, hi = 50.0, 62.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if belt_path(circles(setup, mid))[0] < L.SETUPS[setup][1] else (lo, mid)
    return mid


def band_gap(spans, p):
    """From a point to the belt's band on its straight spans: the band is BELT_IN inside its pitch line and BELT_OUT outside."""
    best = 1e9
    for (x0, y0), (x1, y1), _ in spans:
        dx, dy = x1 - x0, y1 - y0
        t = max(0.0, min(1.0, ((p[0] - x0) * dx + (p[1] - y0) * dy) / (dx * dx + dy * dy)))
        inside = dx * (p[1] - y0) - dy * (p[0] - x0) > 0
        best = min(best, math.hypot(p[0] - x0 - t * dx, p[1] - y0 - t * dy) - (BELT_IN if inside else BELT_OUT))
    return best


def drive_gap(setup, c, p):
    """From a point to the nearest of: the belt, the big pulley with the belt on it, the idlers with the belt on them, the 16T's flange."""
    cs = circles(setup, c)
    discs = [((0.0, 0.0), cs[0][1] + BELT_OUT), ((0.0, -c), belts.PULLEY_FLANGE_R)] + [(i, belts.IDLER_PITCH_R + BELT_IN) for i in L.IDLERS if len(cs) == 4]
    return min([band_gap(belt_path(cs)[1], p)] + [math.hypot(p[0] - x, p[1] - y) - r for (x, y), r in discs])


def drive_lines():
    out = []
    leg_ends = [polar(r / 2, a) for a in (L.LEGS[0][0], L.LEGS[1][1]) for r in range(int(2 * L.LEG_R[0]), int(2 * L.LEG_R[1]) + 1)]
    for setup, (teeth, belt, idlers) in L.SETUPS.items():
        c = tight(setup)
        length, spans, wraps = belt_path(circles(setup, c))
        mesh = wraps[2 if idlers else 1] / (2 * math.pi) * 16
        out += [("PAN-06", "%s: slide travel left inwards of a tight %d mm belt" % (setup, belt), c - C_IN, SLACK_IN, "tight at centres of %.2f mm, %s" % (c, "round the idlers" if idlers else "no idlers")),
                ("PAN-06", "%s: slide travel left outwards" % setup, C_OUT - c, TENSION_OUT, ""),
                ("PAN-07", "%s: teeth in mesh on the 16T" % setup, mesh, belts.MIN_MESH, "teeth, not mm"),
                ("PAN-32", "%s: belt to the ends of the frame's legs" % setup, min(band_gap(spans, p) for p in leg_ends), RUN, "the path %s" % ("round its idlers" if idlers else "of two pulleys")),
                ("PAN-32", "%s: belt on the pulley to the legs' inner face" % setup, L.LEG_R[0] - belts.pitch_d(teeth) / 2 - BELT_OUT, RUN, ""),
                ("PAN-32", "%s: belt to the slide screws' washers" % setup, min(drive_gap(setup, c, (x, y - c)) for x, y in L.SLIDE_SCREWS) - 3.5, RUN, "Ø7 washers on the deck, under the belt's height")]
        if idlers:
            (ix, iy), big = L.IDLERS[1], belts.pitch_d(teeth) / 2
            out += [("PAN-32", "%s: idler's flange to the 16T's flange, slide full in" % setup, math.hypot(ix, iy + C_IN) - belts.IDLER_FLANGE_R - belts.PULLEY_FLANGE_R, RUN, "both turn; the 16T's flange of r %.1f is ASSUMED" % belts.PULLEY_FLANGE_R),
                    ("PAN-32", "%s: belt on an idler to the belt on the pulley" % setup, math.hypot(ix, iy) - big - BELT_OUT - belts.IDLER_PITCH_R - BELT_IN, RUN, "both run"),
                    ("PAN-32", "%s: the two idlers' flanges apart" % setup, 2 * ix - 2 * belts.IDLER_FLANGE_R, RUN, ""),
                    ("PAN-33", "deck between an idler's pocket and the nearest slide screw's slot", min(math.hypot(ix - sx, iy - sy + cc) for sx, sy in L.SLIDE_SCREWS for cc in (C_IN, C_OUT)) - L.IDLER_POCKET[0] - P["m3_clear_d"] / 2, WALL_MIN,
                     "towards the 16T's slot the pocket's wall would be %.2f mm: cut away there, the pocket opens into the slot" % (math.hypot(ix, iy + C_IN) - L.DECK_SHAFT_HOLE_D / 2 - L.IDLER_POCKET[0])),
                    ("PAN-32", "16T's flange in its slot in the deck", L.DECK_SHAFT_HOLE_D / 2 - belts.PULLEY_FLANGE_R, RUN, "ASSUMED flange")]
        for k, ((x, y), name) in enumerate(zip(L.SLIDE_SCREWS, ("south-west", "south-east", "north-west", "north-east"))):
            p = (x, y - c)
            under = math.hypot(*p) < L.PLATE_R
            gap = min(drive_gap(setup, c, p) - KEY[2.5], L.KEY_HOLE_D / 2 - KEY[2.5] if under else 1e9)
            if k % 2:
                out.append(("PAN-37", "%s: key on the %s slide screws" % (setup, name.split("-")[0]), gap, KEY_FREE, "outside the loop%s" % (", through a Ø%.0f notch in the frame's plate" % L.KEY_HOLE_D if under else "")))
    return out


def face_screw_note():
    """The motor's own four screws: not counted, see pan.md."""
    out = []
    for setup in L.SETUPS:
        c = tight(setup)
        out.append("%s %.2f mm" % (setup, drive_gap(setup, c, (15.5, 15.5 - c)) - KEY[2.0]))
    return "  note PAN-37 key on the motor's two inner face screws, belt on: %s, at least %.1f. No idler position with these belts frees them (pan.md): they are bench screws of motor and slide plate, put in before the belt" % (", ".join(out), KEY_FREE)


# --- the motor against the board ---
def slide_pocket():
    """The pocket in the deck's underside as two boxes: the slide plate's body and its ears, over the travel and ADJUST at each end."""
    return [(-w, -C_OUT - h - ADJUST, w, -C_IN + h + ADJUST) for w, h in ((A + 0.5, L.SLIDE[1]), (L.SLIDE[0] + P["fit_clr"], L.SLIDE[2]))]


def lead_housing():
    """The motor's lead housing over the slide's travel, in plan (east or west of the motor), and its height above the floor's top face."""
    side, out, along_, width = L.MOTOR_LEADS
    s = 1 if side == "east" else -1
    tail = L.INTERIOR_H + L.MOTOR_FACE - L.MOTOR_L
    return rect(s * A, -C_OUT - width / 2, s * (A + out), -C_IN + width / 2), (tail, tail + along_)


def lead_room():
    """Where the floor has no ribs for that housing: build_base.py adds this box to its keep_out."""
    x0, y0, x1, y1 = lead_housing()[0]
    s = 1 if L.MOTOR_LEADS[0] == "east" else -1
    return rect(s * A, y0 - L.LEAD_ROOM[1], s * L.LEAD_ROOM[0], y1 + L.LEAD_ROOM[1])


def lead_lines():
    """S1-12, K2: the housing against ribs, bosses, wall and board. The ribs are build_base.py's grid."""
    h, hz = lead_housing()
    room = lead_room()
    pitch, t = BASE["RIB_PITCH"], BASE["RIB_T"]
    ribs_x = [k * pitch for k in range(-9, 10) if not room[1] < k * pitch < room[3]]            # ribs along x, by their y
    ribs_y = [k * pitch for k in range(-9, 10) if not min(abs(room[0]), abs(room[2])) < abs(k * pitch) < max(abs(room[0]), abs(room[2])) or k * pitch * h[2] < 0]
    rib = min([max(h[1] - c - t / 2, c - t / 2 - h[3]) for c in ribs_x if c - t / 2 > h[3] or c + t / 2 < h[1]] +
              [min(abs(abs(c) - t / 2 - max(abs(h[0]), abs(h[2]))), 1e9) for c in ribs_y if abs(c) - t / 2 >= max(abs(h[0]), abs(h[2]))])
    boss = min(pt_rect(polar(L.RIM_R, a), h) for a in L.RIM_ANGLES) - P["boss_d"] / 2
    far = max(math.hypot(x, y) for x in h[::2] for y in h[1::2])
    near = min((rect_gap(h, b["xy"]), b["ref"]) for b in BOXES + [dict(ref="the board's edge", xy=BOARD_RECT)])
    note = "ASSUMED from the 17HE15-1504S drawing: %.1f mm out on the %s side, %.0f mm up from the tail" % (L.MOTOR_LEADS[1], L.MOTOR_LEADS[0], L.MOTOR_LEADS[2])
    return [("PAN-31", "motor's lead housing to the nearest floor rib", rib, MOTOR_WALL, "%s; ribs stand to %.1f, the housing spans %.1f..%.1f above the floor" % (note, BASE["RIB_H"], *hz)),
            ("PAN-31", "motor's lead housing to the edge of its rib-free room", abs(room[2] if h[2] > 0 else room[0]) - max(abs(h[0]), abs(h[2])), MOTOR_WALL, "room x %.1f..%.1f, y %.1f..%.1f" % (room[0], room[2], room[1], room[3])),
            ("PAN-31", "motor's lead housing to a rim boss", boss, MOTOR_WALL, ""),
            ("PAN-31", "motor's lead housing to the wall", R_IN - far, MOTOR_WALL, ""),
            ("PAN-31", "motor's lead housing to the board, nearest %s" % near[1], near[0], MOTOR_BOX, "in plan")]


def motor_lines():
    swept = (-A, -C_OUT - A, A, -C_IN + A)
    top = L.INTERIOR_H + L.MOTOR_FACE - BOARD_TOP              # the motor's face above the board's top face
    mz = (top - L.MOTOR_L, top)

    def gap(xy, z):
        return math.hypot(rect_gap(swept, xy), max(mz[0] - z[1], 0.0, z[0] - mz[1]))

    near = sorted((gap(b["xy"], b["z"]), b["ref"]) for b in BOXES)
    corner = math.hypot(A, C_OUT + A)
    pocket = slide_pocket()
    boss = min(pt_rect(polar(L.RIM_R, a), r) for a in L.RIM_ANGLES for r in pocket) - P["insert_hole_d"] / 2
    reach = max(math.hypot(x, y) for r in pocket for x in r[::2] for y in r[1::2])
    return [("PAN-31", "motor's square corner to the wall, %.1f mm out" % L.TRAVEL_OUT, R_IN - corner, MOTOR_WALL, "corner at r %.2f; the wall is %.1f mm all round, no relief" % (corner, P["wall_t"])),
            ("PAN-31", "under the tail of a %.0f mm motor" % L.MOTOR_L, L.INTERIOR_H + L.MOTOR_FACE - L.MOTOR_L, MOTOR_TAIL, "face %.1f mm inside the deck, under its slide plate" % L.MOTOR_FACE),
            ("PAN-31", "motor, %.1f mm in, to the board's edge" % L.TRAVEL_IN, gap(BOARD_RECT, (-P["pcb_t"], 0.0)), MOTOR_EDGE, "board %s" % ("turned half a turn" if L.BOARD_TURNED else "as it lay")),
            ("PAN-31", "motor over its travel to every box of the board, nearest %s" % near[0][1], near[0][0], MOTOR_BOX, "in space, all %d boxes; then %s at %.2f" % (len(BOXES), near[1][1], near[1][0])),
            ("PAN-33", "deck between a rim insert and the slide plate's pocket", boss, WALL_MIN, "the pocket is the plate over its travel and %.1f mm at each end" % ADJUST),
            ("PAN-33", "deck's seat on the rim outside the slide plate's pocket", R_IN - reach, WALL_MIN, "the pocket's farthest corner is at r %.2f" % reach),
            ("PAN-33", "slide plate's ear outside its nut pocket", L.SLIDE[0] - max(x for x, _ in L.SLIDE_SCREWS) - NUT_HALF, WALL_MIN, "nut pockets with their flats across the ear"),
            ("PAN-33", "slide plate's ear past its nut pocket's corner", L.SLIDE[2] - max(y for _, y in L.SLIDE_SCREWS) - NUT_HALF / math.cos(math.radians(30)), WALL_MIN, ""),
            ("PAN-33", "slide plate left over a nut", L.SLIDE_Z[1] - L.SLIDE_Z[0] - L.SLIDE_NUT_DEPTH, WALL_MIN, "the nut stands %.1f mm out below" % (NUT_T - L.SLIDE_NUT_DEPTH)),
            ("PAN-06", "slide screw's thread beyond deck and plate, for its nut", L.SLIDE_SCREW - 0.5 - (L.DECK[1] - L.SLIDE_Z[1]) - (L.SLIDE_Z[1] - L.SLIDE_Z[0] - L.SLIDE_NUT_DEPTH), NUT_T, "M3 x %.0f on a 0.5 mm washer" % L.SLIDE_SCREW),
            ("PAN-33", "frame's plate between an idler's bolt head and the 16T's notch, slide full in", math.hypot(L.IDLERS[1][0], L.IDLERS[1][1] + C_IN) - L.PLATE_SHAFT_HOLE_D / 2 - 3.1, WALL_MIN, "")]


# --- the base: board, wall, wires ---
def recess(side):
    """A recess's inner sides in y, and with its walls."""
    ref, lo, hi = L.RECESS[side]
    yc = (BOX[ref]["xy"][1] + BOX[ref]["xy"][3]) / 2
    return yc + lo, yc + hi, yc + lo - P["recess_wall_t"], yc + hi + P["recess_wall_t"]


def recess_cuts():
    """Where the deck is cut away over the shell's two recesses, as boxes."""
    edge = P["board_half_w"] + P["pcb_gap"] + P["recess_wall_t"]
    return [rect(s * edge, recess(side)[0], s * R_OUT, recess(side)[1]) for s, side in ((1, "east"), (-1, "west"))]


def fan_rect():
    north = recess("east")[2] - P["fit_clr"]
    return (L.FAN_X - L.FAN[1] / 2, north - L.FAN[0], L.FAN_X + L.FAN[1] / 2, north)


def wall_arcs():
    """What stands in or on the shell's wall, as (name, from, to) in degrees at the wall's inner face."""
    def half(w, r=R_IN):
        return math.degrees(math.asin(w / 2 / r))
    e, w = recess("east"), recess("west")
    arcs = [("east recess", math.degrees(math.asin(e[2] / R_IN)), math.degrees(math.asin(e[3] / R_IN))),
            ("west recess", 180 - math.degrees(math.asin(w[3] / R_IN)), 180 - math.degrees(math.asin(w[2] / R_IN))),
            ("GX12 nut", L.GX12_ANGLE - half(L.GX12_NUT_D), L.GX12_ANGLE + half(L.GX12_NUT_D)), ("SMA nut", L.SMA_ANGLE - half(L.SMA_NUT_D), L.SMA_ANGLE + half(L.SMA_NUT_D))]
    arcs += [("rim boss %d" % a, a - half(P["boss_d"], L.RIM_R), a + half(P["boss_d"], L.RIM_R)) for a in L.RIM_ANGLES]
    arcs += [("%s vent %g" % (k, a), a - half(L.VENT_W), a + half(L.VENT_W)) for k, v in L.VENTS.items() for a in v]
    return sorted(((n, a0 % 360, a0 % 360 + (a1 - a0)) for n, a0, a1 in arcs), key=lambda t: t[1])


def arch_rect(pts, tie):
    """A cable arch's footprint under the deck: L.TIE[2] along the segment of its lane it stands on, L.TIE[3] across."""
    x, y = tie
    level = any(abs(y0 - y) < 1e-6 and abs(y1 - y) < 1e-6 and min(x0, x1) - 1e-6 <= x <= max(x0, x1) + 1e-6 for (x0, y0), (x1, y1) in zip(pts, pts[1:]))
    a, c = (L.TIE[2] / 2, L.TIE[3] / 2) if level else (L.TIE[3] / 2, L.TIE[2] / 2)
    return (x - a, y - c, x + a, y + c)


def lane(pts, width):
    """Tallest box within half a lane's width of its centre line: (height above the board, ref)."""
    hit = [(b["z"][1], b["ref"]) for b in BOXES if min(pt_rect(p, b["xy"]) for p in along(pts)) < width / 2]
    return max(hit) if hit else (SMD_H, "parts under %.0f mm (ASSUMED)" % SMD_H)


def base_lines():
    posts = [to_base(*h) for h in BOARD["holes"]]
    out = [("BASE-01", "outer diameter %.0f mm on a %.0f mm bed, free each side" % (L.BASE_OD, BED), (BED - L.BASE_OD) / 2, BED_EDGE, "Bambu Lab P1S; inner radius %.1f" % R_IN),
           ("BASE-03", "posts at (±46, 43.0) and (±46, -29.0): 0.1 less the farthest hole's offset", 0.1 - max(min(math.hypot(x - sx * 46.0, y - py) for sx in (-1, 1) for py in (43.0, -29.0)) for x, y in posts), 0.0, "the board's four holes, turned with it"),
           ("BASE-04", "board's corners to the wall", R_IN - max(math.hypot(x, y) for x in BOARD_RECT[::2] for y in BOARD_RECT[1::2]), P["pcb_gap"], "")]
    arcs = wall_arcs()
    gaps = sorted(((b[1] - a[2]) % 360 * math.pi / 180 * R_IN, a[0], b[0]) for a, b in zip(arcs, arcs[1:] + arcs[:1]))
    out.append(("BASE-14", "wall left between two things in it, least: %s and %s" % gaps[0][1:], gaps[0][0], WALL_MIN, "%d arcs round the wall: recesses, sockets, vents, rim bosses; then %s and %s at %.2f" % (len(arcs), gaps[1][1], gaps[1][2], gaps[1][0])))
    for k, v in L.VENTS.items():
        out.append(("BASE-09", "%s vents, open" % k, len(v) * L.VENT_W * sum(h for _, h in L.VENT_Z), 500.0, "mm2, not mm; %d slots in two rows" % len(v)))
    out.append(("BASE-09", "vent rows under the rim", L.INTERIOR_H - max(z + h for z, h in L.VENT_Z), WALL_MIN + 1.4, "a tie of 3 mm under the deck"))
    fan = fan_rect()
    near = min((rect_gap(fan, b["xy"]), b["ref"]) for b in BOXES)
    out += [("BASE-09", "fan to the nearest box, %s" % near[1], near[0], PLUG_ROUND, "fan at x %.0f..%.0f, y %.1f..%.1f, blowing west along the drivers" % (fan[0], fan[2], fan[1], fan[3])),
            ("BASE-09", "fan to the wall behind it", math.sqrt(R_IN ** 2 - max(abs(fan[1]), abs(fan[3])) ** 2) - fan[2], 5.0, "a plenum; Claude's number"),
            ("BASE-09", "fan's top under the deck", L.INTERIOR_H - L.FAN_LIFT - L.FAN[0], ADJUST, "a tab under the deck holds it down")]
    gx, j101 = polar(R_IN, L.GX12_ANGLE), BOX["J101"]["xy"]
    tip = polar(R_IN - L.GX12_INSIDE, L.GX12_ANGLE)
    out += [("BASE-07", "GX12 socket within 60 mm of J101: left", 60.0 - math.hypot(gx[0] - (j101[0] + j101[2]) / 2, gx[1] - (j101[1] + j101[3]) / 2), 0.0, ""),
            ("BASE-07", "GX12 socket's body to the board", pt_rect(tip, BOARD_RECT) - L.GX12_NUT_D / 2, PLUG_ROUND, "%.0f mm inside the wall (ASSUMED)" % L.GX12_INSIDE)]
    grip = L.RIM_SCREW[0] - (P["floor_t"] + L.INTERIOR_H - L.RIM_SCREW[1])
    out += [("BASE-13", "rim screw's thread in the deck's insert", grip, SCREW_GRIP, "M3 x %.0f from under the floor, head %.1f mm deep" % L.RIM_SCREW),
            ("BASE-13", "insert hole's depth beyond the screw's tip", P["insert_depth"] - grip, 0.5, ""),
            ("PAN-33", "deck over a rim insert's hole", L.DECK[1] - P["insert_depth"], WALL_MIN, "the deck's top stays closed"),
            ("PAN-37", "key on a rim screw from below, to the nearest foot", min(math.hypot(x - fx, y - fy) for x, y in (polar(L.RIM_R, a) for a in L.RIM_ANGLES) for fx, fy in (polar(L.FEET_R, f) for f in L.FEET_ANGLES)) - FOOT_D / 2 - KEY[2.5], KEY_FREE, "under the base nothing else is in the way: cover, sole and belts stay on")]
    # the wires
    top = lane([(0.0, 0.0), (0.0, 0.0)], bundle(24) + 2 * RUN)
    out.append(("PAN-35", "free under the bore's mouth", UNDER_DECK - top[0] + L.CAP[0], EXIT, "over %s, %.1f mm wide round the axis" % (top[1], bundle(24) + 2 * RUN)))
    south_edge = None
    for name, (n, pts, ties) in L.WIRES.items():
        d = bundle(n)
        top = lane(pts, d + 2 * RUN)
        out.append(("PAN-35", "%s wires: free height along their lane" % name, UNDER_DECK - top[0], d + RUN, "%d wires, %.1f mm (ASSUMED), lane %.1f wide; tallest under it %s" % (n, d, d + 2 * RUN, top[1])))
        for tie in ties:
            fp, bottom = arch_rect(pts, tie), UNDER_DECK - L.TIE[0] - L.TIE[1]
            t = max([b["z"][1] for b in BOXES if rect_gap(fp, b["xy"]) < RUN] + [SMD_H])
            near = min((math.hypot(rect_gap(fp, b["xy"]), max(0.0, bottom - b["z"][1])), b["ref"]) for b in BOXES)
            axis = pt_rect((0.0, 0.0), fp)
            out += [("PAN-35", "%s wires under their arch at (%.1f, %.1f)" % (name, *tie), bottom - t, d + RUN, "the bundle is tied under the arch"),
                    ("PAN-03", "that arch, its whole footprint, to the nearest box, %s" % near[1], near[0], OVER_BOARD, "in space; footprint x %.1f..%.1f, y %.1f..%.1f" % (fp[0], fp[2], fp[1], fp[3])),
                    ("PAN-35", "that arch's feet on the deck outside the lower bearing's seat", axis - (L.BEARING[1] + 0.15) / 2, WALL_MIN, "the seat is open from below"),
                    ("PAN-32", "that arch to the cap under the bearing, which turns", axis - CAP_R, RUN, ""),
                    ("PAN-33", "that arch's feet to the slide plate's pocket and the recesses' cut-outs", min(rect_gap(fp, r) for r in slide_pocket() + recess_cuts()), WALL_MIN, "they stand on full deck")]
        if name == "south":
            south_edge = min(y for _, y in pts) - d / 2 - RUN
    out += [("PAN-31", "south wires' lane to the motor, %.1f mm in" % L.TRAVEL_IN, south_edge - (-C_IN + A), ADJUST, "along the motor plugs"),
            ("BASE-10", "south wires' lane to the GX12 socket's body", min(math.hypot(p[0] - tip[0], p[1] - tip[1]) for p in along(L.WIRES["south"][1])) - L.GX12_NUT_D / 2 - bundle(12) / 2, RUN, "the supply lead to J101 crosses this lane: wire over wire")]
    # over the board
    tall = sorted(((b["z"][1], b["ref"]) for b in BOXES), reverse=True)[:2]
    out += [("PAN-36", "deck over %s" % ref, UNDER_DECK - z, OVER_BOARD, "box top %.2f mm above the board; a heat sink of 12 mm is ASSUMED" % z) for z, ref in tall]
    cap = max((b["z"][1], b["ref"]) for b in BOXES if pt_rect((0.0, 0.0), b["xy"]) < L.RING_D / 2 + 0.5)
    out.append(("PAN-36", "cap under the lower bearing over %s" % cap[1], UNDER_DECK + L.CAP[0] - cap[0], OVER_BOARD, "the bearing sits %.1f mm up in the deck for this" % L.BEARING_L[0]))
    return out


# --- the stage above the deck ---
def stage_lines():
    far = max(math.hypot(x, y + L.SENSOR_TRAVEL) for x, y in ((L.FOOT[0], L.FOOT[2]), (L.CARRIAGE_W, L.COLUMN_Y[1]), (L.CARRIAGE_W, L.SEAT_Y[1]), (L.FEET[1][0] + 2.75, L.FEET[1][1] + 2.75)))
    half = P["m3_clear_d"] / 2
    post = polar(L.COVER_POST_R, L.COVER_POSTS[0])
    ring = RING_R + BELT_OUT
    foot = L.FEET[1]
    key_foot = min(math.hypot(foot[0], foot[1] - L.SENSOR_Y) - L.SENSOR_FLANGE_D / 2, foot[0] - L.CARRIAGE_W) - KEY[2.5]
    leg = min(min(pt_rect(polar(L.LEG_SCREW_R, a), r) for r in slide_pocket() +
                  [arch_rect(pts, t) for _, pts, ties in L.WIRES.values() for t in ties]) for a in L.LEG_SCREWS)
    idler_r = math.hypot(*L.IDLERS[1])
    slot = L.SENSOR_SLOT
    slot_far = max(math.hypot(x, y) for x in slot[::2] for y in slot[1::2])
    slot_under = min((rect_gap(slot, r), n) for r, n in [(b["xy"], b["ref"]) for b in BOXES] + [(BOARD_RECT, "the board's edge")] +
                     [(arch_rect(pts, t), "an arch") for _, pts, ties in L.WIRES.values() for t in ties])
    slot_legs = min(pt_rect(polar(r / 2, a), slot) for a0, a1 in L.LEGS for a in range(int(a0), int(a1) + 1) for r in range(int(2 * L.LEG_R[0]), int(2 * L.LEG_R[1]) + 1))
    slot_on_top = min(L.FOOT[1] - L.SENSOR_TRAVEL - slot[3], min(pt_rect(f, slot) for f in L.FEET) - P["insert_hole_d"] / 2, slot_legs)
    slot_rim = min(pt_rect(polar(L.RIM_R, a), slot) for a in L.RIM_ANGLES) - P["insert_hole_d"] / 2
    return [
        # PAN-38 (S1-12, K1; criterion S1-15): the sensor cable's slot through the deck
        ("PAN-38", "sensor cable's slot: round a PHR-4 housing", min((slot[2] - slot[0] - PHR4[0]) / 2, (slot[3] - slot[1] - PHR4[1]) / 2), SLOT_ROUND, "housing %.1f x %.1f mm, ASSUMED; slot %.0f x %.0f" % (*PHR4, slot[2] - slot[0], slot[3] - slot[1])),
        ("PAN-38", "deck between that slot and the carriage's feet, its inserts and the frame's legs", slot_on_top, WALL_MIN, "carriage full in"),
        ("PAN-38", "deck between that slot and the lower bearing's seat, a rim insert and the rim", min(pt_rect((0.0, 0.0), slot) - (L.BEARING[1] + 0.15) / 2, slot_rim, R_IN - slot_far), WALL_MIN, ""),
        ("PAN-38", "that slot comes out clear of the board, nearest %s" % slot_under[1], slot_under[0], OVER_BOARD, "in plan: the cable drops beside the board to its sensor plug"),
        # heights
        ("PAN-32", "pulley over the deck", L.PULLEY[0] - L.DECK[1], RUN, ""),
        ("PAN-32", "spacer inside the deck's lip", L.LIP_BORE_R - L.RING_D / 2, RUN, ""),
        ("PAN-32", "stop block's inner face outside the stop disc's rim", L.STOP_BLOCK_R - L.STOP_R[0], RUN, ""),
        ("PAN-32", "cap inside the deck, under the bearing", L.BEARING[1] / 2 - LEDGE_MIN - L.RING_D / 2 - 0.5, RUN, "the outer ring's shoulder is ASSUMED 2 mm wide"),
        ("PAN-32", "stop block over the pulley", L.STOP_BLOCK_Z - L.PULLEY[1], RUN, ""),
        ("PAN-32", "stop disc under the frame's plate", L.PLATE[0] - L.DISC[1], RUN, ""),
        ("PAN-32", "stop tooth under the carriage's arm", L.ARM[0] - L.DISC[1], RUN, ""),
        ("PAN-32", "stop tooth inside the frame's legs", L.LEG_R[0] - L.STOP_R[1], RUN, ""),
        ("PAN-32", "shaft's toothed ring over the plate", L.TEETH[0] - L.PLATE[1], RUN, ""),
        ("PAN-32", "sensor pulley's flange over the plate", L.S_TEETH[0] - 0.6 - L.PLATE[1], RUN, ""),
        ("PAN-32", "sensor pulley under the shaft's flange", L.FLANGE[0] - L.S_TEETH[1], RUN, "two parts turning on different axes"),
        ("PAN-32", "sensor belt over the carriage's arm", L.S_TEETH[0] - L.ARM[1], RUN, ""),
        ("PAN-32", "sensor belt under the seat", L.SEAT[0] - L.S_TEETH[1], RUN, ""),
        ("PAN-32", "drive belt over the deck", BELT_Z[0] - L.DECK[1], RUN, ""),
        ("PAN-32", "drive belt inside the pulley's height, below", BELT_Z[0] - L.PULLEY[0], 0.0, "the pulley has no flange: the 16T's guide the belt"),
        ("PAN-32", "drive belt under the stop block", L.STOP_BLOCK_Z - BELT_Z[1], RUN, ""),
        ("PAN-32", "idler's flange over its lower spacer's foot", L.IDLER[0] - L.IDLER_FOOT[2], RUN, "the spacer's 5 mm step touches the inner ring only"),
        ("PAN-32", "idler's flange to the rim of its pocket in the deck", math.hypot(L.IDLER_POCKET[0] - belts.IDLER_FLANGE_R, L.IDLER[0] - L.DECK[1]), RUN, ""),
        # plan
        ("PAN-32", "sensor pulley's flange to the shaft's ring, carriage full in", L.SENSOR_Y - L.SENSOR_TRAVEL - L.SENSOR_FLANGE_D / 2 - ring, RUN, "%dT on both, %d mm belt, centres %.1f" % (L.RING_TEETH, L.SENSOR_BELT, L.SENSOR_Y)),
        ("PAN-32", "sensor belt to the carriage's column", L.COLUMN_Y[0] - L.SENSOR_Y - ring, RUN, ""),
        ("PAN-32", "sensor pulley's flange to the column", L.COLUMN_Y[0] - L.SENSOR_Y - L.SENSOR_FLANGE_D / 2, RUN, ""),
        ("PAN-32", "sensor belt to the cover's posts", abs(post[0]) - L.COVER_POST_D / 2 - ring, RUN, ""),
        ("PAN-32", "shaft's flange to the sensor seat, carriage full in", math.hypot(L.CARRIAGE_W, L.SEAT_Y[0] - L.SENSOR_TRAVEL) - L.FLANGE_D / 2, RUN, ""),
        ("PAN-32", "cover round the flange", (L.COVER_HOLE_D - L.FLANGE_D) / 2, RUN, ""),
        ("PAN-32", "carriage to the cover's wall, at full travel", R_OUT - L.COVER_WALL - far, ADJUST, "feet beside the column; farthest point at r %.1f" % far),
        ("PAN-29", "lid over the seat's screw heads", L.COVER[1] - (L.SEAT[1] + 2.0 + 1.7), 0.4, "a fixed part under the lid"),
        ("PAN-17", "sensor belt: 2 x centres + teeth x 2 against its length", L.SENSOR_BELT - 2 * L.SENSOR_Y - 2 * L.RING_TEETH, 0.0, "exact by choice of the centres"),
        ("PAN-10", "bearings apart, centre to centre", (L.BEARING_U[0] + L.BEARING_U[1] - L.BEARING_L[0] - L.BEARING_L[1]) / 2, 25.0, "two 6807-2RS"),
        # walls
        ("PAN-33", "cover's wall, all round", L.COVER_WALL, 2.0, "no skin: nothing reaches into it"),
        ("PAN-33", "lip in the deck over the lower bearing", L.LIP[1] - L.LIP[0], LEDGE_MIN, "carries the bearing load (PAN-12)"),
        ("PAN-33", "ledge under the upper bearing", L.BEARING_U[0] - L.PLATE[0], LEDGE_MIN, ""),
        ("PAN-33", "that ledge's width under the outer ring", (L.BEARING[1] - L.LEDGE_BORE_D) / 2, LEDGE_MIN, "the ring's shoulder of Ø%.0f is ASSUMED" % L.LEDGE_BORE_D),
        ("PAN-33", "shaft's wall outside the tie screws", L.SHAFT_D / 2 - L.TIE_R - P["m3_clear_d"] / 2, WALL_MIN, ""),
        ("PAN-33", "shaft's wall inside the tie screws", L.TIE_R - P["m3_clear_d"] / 2 - L.CABLE_BORE_D / 2, WALL_MIN, ""),
        ("PAN-33", "shaft's wall under a groove", L.GROOVE_R - L.CABLE_BORE_D / 2, WALL_MIN, ""),
        ("PAN-33", "cap's wall inside the nut pockets", L.TIE_R - NUT_HALF - L.CABLE_BORE_D / 2, WALL_MIN, "a flat towards the bore"),
        ("PAN-33", "cap's wall outside the nut pockets", L.RING_D / 2 - L.TIE_R - NUT_HALF, WALL_MIN, ""),
        ("PAN-33", "flange between the tie screws' heads and the bore", L.TIE_R - L.TIE_HEAD_D / 2 - L.CABLE_BORE_D / 2, WALL_MIN, "the %.1f mm ridge to the Ø%.0f recess is cut away, as built" % (L.TIE_R - L.TIE_HEAD_D / 2 - L.CENTRE_D / 2, L.CENTRE_D)),
        ("PAN-33", "idler's lower spacer at its nut", L.IDLER_SPACER_D / 2 - NUT_HALF / math.cos(math.radians(30)), WALL_MIN, ""),
        ("PAN-33", "deck under an idler's pocket", L.IDLER_POCKET[1] - L.SLIDE_Z[1], WALL_MIN, "over the slide plate; the lower spacer's foot of Ø%.1f sits in the pocket" % L.IDLER_FOOT[0]),
        ("PAN-33", "idler's lower spacer over its nut", L.IDLER[0] - 0.4 - L.IDLER_FOOT[1] - 1.9, WALL_MIN, "a thin nut (DIN 439) in a 1.9 mm pocket"),
        ("PAN-33", "leg screw's thread in the leg's insert", L.LEG_SCREW[0] - (L.DECK[1] - L.LEG_SCREW[1]), SCREW_GRIP, "M3 x %.0f from under the deck, head %.1f mm deep" % L.LEG_SCREW),
        ("PAN-33", "deck over the slide plate", L.DECK[1] - L.SLIDE_Z[1], WALL_MIN, ""),
        ("PAN-33", "frame's plate outside an idler's bolt head", L.PLATE_R - idler_r - 3.1, WALL_MIN, ""),
        ("PAN-33", "leg beside its insert", (L.LEG_R[1] - L.LEG_R[0] - P["insert_hole_d"]) / 2, WALL_MIN, ""),
        ("PAN-33", "sensor seat beside the board's pocket", L.CARRIAGE_W - L.BOARD_POCKET, WALL_MIN, ""),
        ("PAN-33", "carriage's column beside a seat insert", min(L.SEAT_SCREWS[0][1] - L.COLUMN_Y[0], L.COLUMN_Y[1] - L.SEAT_SCREWS[0][1]) - P["insert_hole_d"] / 2, WALL_MIN, ""),
        # printing (PAN-22): a part lies on one flat face and nothing hangs in the air beyond a bridge
        ("PAN-33", "sensor seat north of a screw", L.SEAT_Y[1] - L.SEAT_SCREWS[0][1] - half, WALL_MIN, ""),
        ("PAN-33", "carriage's foot outside its slot", L.FOOT[0] - L.FEET[1][0] - half, WALL_MIN, ""),
        ("PAN-33", "carriage's foot south of its slot", L.FEET[1][1] - L.SENSOR_TRAVEL - half - L.FOOT[1], WALL_MIN, ""),
        # printing (PAN-22): a part lies on one flat face and nothing hangs in the air beyond a bridge
        ("PAN-22", "deck, top face down: its top face is one plane (what stands proud of it, as a shortfall)", L.DECK[1] - L.LIP[1], 0.0, L.PRINT["deck"]),
        ("PAN-22", "deck: bridge over an idler's pocket, under the longest allowed", BRIDGE_MAX - 2 * L.IDLER_POCKET[0], 0.0, "%.1f mm up from the bed; a 0.2 mm skin closes the bolt's hole, drilled out afterwards" % (L.DECK[1] - L.IDLER_POCKET[1])),
        ("PAN-22", "deck: bridge of a cable arch's bar, under the longest allowed", BRIDGE_MAX - (L.TIE[3] - 2 * L.TIE[4]), 0.0, "%.1f mm between its feet" % (L.TIE[3] - 2 * L.TIE[4])),
        ("PAN-22", "carriage, north face down: column and feet end in one plane", 0.0 - abs(L.FOOT[2] - L.COLUMN_Y[1]), 0.0, L.PRINT["sensor_carriage"]),
        ("PAN-22", "carriage: the arm stands on the column in the print (inside its height)", min(L.ARM[0] - L.DECK[1], L.SEAT[0] - L.ARM[1]), 0.0, "the journal's bore lies level: ream it if it prints oval"),
        ("PAN-34", "round an XHP-4 housing in the bore", (L.CABLE_BORE_D - PLUG) / 2, PLUG_ROUND, "bore %.0f mm (PAN-11)" % L.CABLE_BORE_D),
        # tools
        ("PAN-37", "key on an idler's bolt, to the shaft's flange", idler_r - L.FLANGE_D / 2 - KEY[2.5], KEY_FREE, "from above, its head sunk in the frame's plate"),
        ("PAN-37", "key on a carriage foot's screw", key_foot, KEY_FREE, "from above, beside pulley, column and seat"),
        ("PAN-37", "key on a leg screw from below, to slide pocket and arches", leg - KEY[2.5], KEY_FREE, "with the deck off the shell"),
    ]


def report(lines):
    bad = 0
    for crit, text, v, least, note in lines:
        bad += v < least - 1e-6
        print("  %s %s %s: %.2f mm, at least %.1f%s" % ("ok  " if v >= least - 1e-6 else "FAIL", crit, text, v, least, " (%s)" % note if note else ""))
    return bad


if __name__ == "__main__":
    # the path is belts.py's own for four circles and exact for two equal pulleys; a span is as long as its tangent
    assert abs(belt_path(circles("7.5:1", 55.7))[0] - belts.belt_with_idlers(16, 120, 55.7, *L.IDLERS[1])[0]) < 1e-9
    r20 = belts.pitch_d(20) / 2
    assert abs(belt_path([((0.0, 0.0), r20, 1), ((0.0, -50.0), r20, 1)])[0] - 140.0) < 1e-9   # belts.belt_length is the textbook's approximation, 0.27 mm short at 6.25:1
    assert abs(rect_gap((0, 0, 1, 1), (4, 5, 6, 7)) - 5.0) < 1e-9 and pt_rect((0, 0), (-1, -1, 1, 1)) == 0.0
    assert all(abs(math.hypot(q[0] - p[0], q[1] - p[1]) - belts._tangent(c1[0], c1[1] * c1[2], c2[0], c2[1] * c2[2])[1]) < 1e-9
               for (p, q, _), c1, c2 in zip(belt_path(circles("7.5:1", 55.7))[1], circles("7.5:1", 55.7), circles("7.5:1", 55.7)[1:]))
    h = P["floor_t"] + L.INTERIOR_H
    print("Layout on Ø%.0f: base of %.0f x %.1f mm, flange's face %.1f and cover's top %.1f mm above the rim (%.1f mm in all); rim screws at r %.1f, from below" % (
        L.BASE_OD, L.BASE_OD, h, L.FLANGE[1], L.COVER[2], h + L.COVER[2], L.RIM_R))
    print("  board %s, its point (%.1f, %.2f) under the pan axis; posts at %s" % (
        "turned half a turn" if L.BOARD_TURNED else "as it lay", *L.BOARD_AXIS, ", ".join("(%.1f, %.2f)" % to_base(*hole) for hole in BOARD["holes"])))
    e, w = recess("east"), recess("west")
    print("  east recess (USB) y %.2f..%.2f, %.1f mm deep at its middle; west recess (Ethernet) y %.2f..%.2f, %.1f mm deep" % (
        e[0], e[1], math.sqrt(R_OUT ** 2 - ((e[0] + e[1]) / 2) ** 2) - P["board_half_w"] - P["pcb_gap"] - P["recess_wall_t"],
        w[0], w[1], math.sqrt(R_OUT ** 2 - ((w[0] + w[1]) / 2) ** 2) - P["board_half_w"] - P["pcb_gap"] - P["recess_wall_t"]))
    bad = 0
    for title, lines in (("The motor's room", motor_lines() + lead_lines()),("The drive belt, both set-ups", drive_lines()), ("The base: wall, air, wires, over the board", base_lines()), ("The stage above the deck", stage_lines())):
        print(title)
        bad += report(lines)
    print(face_screw_note())
    print("%d lines under their minimum" % bad)
    sys.exit(1 if bad else 0)
