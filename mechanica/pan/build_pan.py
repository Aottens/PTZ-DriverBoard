"""Builds the pan stage (specs/modules/pan.md) on top of the base shell, in the active, empty Fusion design.

Run inside Fusion: exec this file with HERE set to its folder, then call build(). It first builds the base
(mechanica/base/build_base.py) and then the pan stage on its rim. Sizes in mm; x east, y north, and ZR below is
the height above the shell's rim. Every layout number is pan_layout.py's, read through pan_geom.py.

The stack, from the rim up: the deck with the lower bearing 2 mm up in it and the motor under its slide plate; a
spacer, the drive pulley and the stop disc on the shaft; a frame (top plate on two legs) with the upper bearing; and
above the frame the shaft's own 68 teeth, which drive the sensor pulley through a 1:1 belt, under the flange for the
yoke. Three M3 x 50 screws through the shaft's wall pull a cap against the lower bearing: they preload both
bearings, and they are the steel that carries bending in the printed shaft. Six M3 x 50 from under the base's floor
hold the deck on the shell.

print_pan_* are printed, koop_pan_* are bought, ref_pan_* are references. Loose copies stand at x = LOOSE_X.
"""
import json
import math
import os
import types

import adsk.core
import adsk.fusion


def _load(path, name):
    m = types.ModuleType(name)
    m.__dict__["HERE"] = os.path.dirname(path)
    m.__dict__["__file__"] = path
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), m.__dict__)
    return m


bb = _load(os.path.join(HERE, "..", "base", "build_base.py"), "build_base")  # noqa: F821 (HERE is set by the caller)
rig = _load(os.path.join(HERE, "..", "rig", "build_rig.py"), "build_rig")  # noqa: F821
G, L = bb.G, bb.L
Part, P, NEW, JOIN, CUT, VI, P3, cm = bb.Part, bb.P, bb.NEW, bb.JOIN, bb.CUT, bb.VI, bb.P3, bb.cm
polar = G.polar

KEY_FIT = 0.3            # per side, between the shaft's three grooves and the tabs in pulley, spacer and stop disc
STOP_BLOCK_R = L.STOP_BLOCK_R
TIE_LEN = 50.0           # M3 x 50 through the shaft
COVER_SCREW = L.COVER_SCREW
NUT_M3 = 2.4             # DIN 934
LEDGE_BORE = L.LEDGE_BORE_D   # the upper bearing's outer ring has a shoulder of about 43 mm (ASSUMED)
MOTOR_BOSS_D = L.MOTOR_PILOT_D
BELT_PLANE = G.BELT_PLANE   # owner ruled 16 on 2026-12-06 (pan_geom.py)
LOOSE_X = 330.0          # beyond the base's own fit test
TIE_HEAD_Z = L.CAP[0] + TIE_LEN                     # the tie screws' head seats: their tips end flush with the cap's underside
COVER_SEAT = L.PLATE[1] - COVER_SCREW[1] + COVER_SCREW[0]

# name, mm, comment: added to the base's user parameters
PARAMS = [
    ("shaft_d", L.SHAFT_D, "Shaft journal: slides through a 35 mm bearing bore"),
    ("cable_bore_d", L.CABLE_BORE_D, "Free bore of the shaft, for the cables"),
    ("bearing_fit", 0.15, "Added to the 47 mm seats of the 6807 bearings"),
    ("sensor_journal_d", 8.0, "Plain journal of the sensor pulley"),
    ("sensor_journal_fit", 0.15, "Added to the bore that journal runs in: more lets the magnet lean off-centre"),
    ("nut_depth", 2.6, "Depth of the tie screws' nut pockets in the cap"),
    ("slide_nut_depth", L.SLIDE_NUT_DEPTH, "Nut pockets under the slide plate's ears: 1.6 mm is left over them (PAN-33); the nut stands out below"),
    ("tie_head_z", TIE_HEAD_Z, "Tie screws' head seats above the rim, from M3 x 50 and the cap"),
]

def Z(zr):
    return "rim_z" if zr == 0 else (f"rim_z + {zr} mm" if zr > 0 else f"rim_z - {-zr} mm")


def poly(part, pts, z, h, op):
    sk = part.sketch(Z(z))
    part.poly(sk, pts)
    return part.extrude(sk, h, op)


def polys(part, shapes, z, h, op):
    sk = part.sketch(Z(z))
    for pts in shapes:
        part.poly(sk, pts)
    return part.extrude(sk, h, op)


def cyl(part, x, y, d, z, h, op):
    sk = part.sketch(Z(z))
    part.circle(sk, x, y, d)
    return part.extrude(sk, h, op)


def holes(part, pts, d, z, h):
    sk = part.sketch(Z(z))
    for x, y in pts:
        part.circle(sk, x, y, d)
    return part.extrude(sk, h, CUT)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def arc(r0, r1, a0, a1, n=24, cx=0.0, cy=0.0):
    out = [(cx + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return out + [(cx + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), cy + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]


def stadium(x, y0, y1, d, n=10):
    """A hole of diameter d that can move from y0 to y1."""
    r = d / 2
    return [(x + r * math.cos(math.radians(180 + 180 * i / n)), y0 + r * math.sin(math.radians(180 + 180 * i / n))) for i in range(n + 1)] + \
           [(x + r * math.cos(math.radians(180 * i / n)), y1 + r * math.sin(math.radians(180 * i / n))) for i in range(n + 1)]


def circle_pts(cx, cy, r, n=32):
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def hull(pts):
    """Convex hull, counter-clockwise (monotone chain)."""
    pts = sorted(set((round(x, 6), round(y, 6)) for x, y in pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]

    return half(pts) + half(pts[::-1])


def radial(angle, r0, r1, w, cx=0.0, cy=0.0):
    t = math.radians(angle)
    u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    return [(cx + r * u[0] + k * w / 2 * v[0], cy + r * u[1] + k * w / 2 * v[1]) for r, k in ((r0, -1), (r1, -1), (r1, 1), (r0, 1))]


def gt2(teeth, cx=0.0, cy=0.0):
    """The rig's simplified GT2 tooth form (mechanica/rig/build_rig.py), as points."""
    outer = teeth / math.pi - rig.PLD
    pts = []
    for k in range(teeth):
        centre = 2 * math.pi * k / teeth
        for t in (-1.0, -0.7, -0.35, 0.0, 0.35, 0.7, 1.0):
            r, a = outer - rig.GROOVE_D * math.sqrt(max(0.0, 1 - t * t)), centre + rig.GROOVE_W * t / outer
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def keyed_bore(part, cx, cy, z, h):
    """A bore that slides on the shaft, with three tabs for the shaft's grooves."""
    cyl(part, cx, cy, "shaft_d + 0.4 mm", z, h, CUT)
    polys(part, [radial(a, L.GROOVE_R + KEY_FIT, P["shaft_d"] / 2 + 1.0, L.GROOVE_W - 2 * KEY_FIT, cx, cy) for a in L.GROOVES], z, h, JOIN)


def shaft_grooves(part, cx, cy, z, h):
    polys(part, [radial(a, L.GROOVE_R, P["shaft_d"] / 2 + 2.0, L.GROOVE_W, cx, cy) for a in L.GROOVES], z, h, CUT)


def recesses():
    """What is cut away above the shell's two recesses, east then west: (side, |x| it starts at, y0, y1)."""
    edge = P["board_half_w"] + P["pcb_gap"] + P["recess_wall_t"]
    return [(sign, edge, *G.recess(side)[:2]) for sign, side in ((1, "east"), (-1, "west"))]


def recess_box(side, x, y0, y1, far=100.0):
    return box(min(side * x, side * far), y0, max(side * x, side * far), y1)


def build_deck(root, D):
    d = Part(root, "print_pan_deck")
    y_out, y_in = -G.C_OUT, -G.C_IN
    cyl(d, 0, 0, "base_od", 0, L.DECK[1], NEW)                                  # flat on top: it prints top face down (S1-10)
    # open above the two recesses, closed above the USB slot in the east recess's wall (PAN-04)
    polys(d, [recess_box(*r) for r in recesses()], 0, L.DECK[1], CUT)
    cyl(d, 0, 0, f"{L.BEARING[1]} mm + bearing_fit", 0, L.BEARING_L[1], CUT)  # lower bearing, from below; the deck's own top 2 mm is the lip over it
    cyl(d, 0, 0, 2 * L.LIP_BORE_R, 0, L.LIP[1], CUT)
    # the slide plate's pocket: pan_geom.slide_pocket() already holds the ears' fit_clr; and the motor
    for x0, y0, x1, y1 in G.slide_pocket():
        poly(d, box(x0, y0, x1, y1), 0, L.SLIDE_Z[1], CUT)
    poly(d, box(-G.A - 0.5, y_out - G.A - 0.5, G.A + 0.5, y_in + G.A + 0.5), 0, L.MOTOR_FACE, CUT)
    shapes = [stadium(0.0, y_out, y_in, L.DECK_SHAFT_HOLE_D)] + [stadium(sx, y_out + sy, y_in + sy, P["m3_clear_d"]) for sx, sy in L.SLIDE_SCREWS]
    polys(d, shapes, 0, L.DECK[1], CUT)
    holes(d, [polar(L.RIM_R, a) for a in L.RIM_ANGLES], "insert_hole_d", 0, "insert_depth")      # the rim screws' inserts, from below
    legs = [polar(L.LEG_SCREW_R, a) for a in L.LEG_SCREWS]
    holes(d, legs, "m3_clear_d", 0, L.DECK[1])
    holes(d, legs, "m3_head_d", 0, L.LEG_SCREW[1])                                               # heads flush underneath
    # each idler: a pocket in the deck's top, which its lower spacer's foot sits in; the bolt's hole stops 0.2 mm under the pocket's floor
    # (a skin, so the floor prints as one bridge; drilled out with 3.6 mm). Where the wall to the 16T's slot would be thinner than 1.6 mm
    # the pocket opens into the slot: it is cut as the hull of itself and the slot's inner end (the review judges this opening, S1-12)
    slot_end = (0.0, y_in)
    for ix, iy in L.IDLERS:
        poly(d, hull(circle_pts(ix, iy, L.IDLER_POCKET[0]) + circle_pts(*slot_end, L.DECK_SHAFT_HOLE_D / 2)), L.IDLER_POCKET[1], L.DECK[1] - L.IDLER_POCKET[1], CUT)
    holes(d, L.IDLERS, 3.6, 0, L.IDLER_POCKET[1] - L.IDLER_SKIN)
    holes(d, L.FEET, "insert_hole_d", L.DECK[1], "-insert_depth")                                # the sensor carriage
    poly(d, box(*L.SENSOR_SLOT), 0, L.DECK[1], CUT)                                              # the sensor's cable goes down here, through the deck (PAN-38, S1-12 K1)
    # underneath: a tab that holds the fan down, and three arches to tie the cables to
    fx0, fy0, fx1, fy1 = G.fan_rect()
    fc = (fy0 + fy1) / 2
    poly(d, box(L.FAN_X - 3.0, fc - 5.0, L.FAN_X + 3.0, fc + 5.0), 0, -(P["interior_h"] - L.FAN_LIFT - L.FAN[0] - 0.3), JOIN)
    drop, bar, _, _, foot = L.TIE
    for n, pts, ties in L.WIRES.values():
        for tie in ties:
            x0, y0, x1, y1 = G.arch_rect(pts, tie)          # the footprint the check uses too
            if y1 - y0 > x1 - x0:   # the wires run along x: a foot at each end across them
                feet = [box(x0, y0, x1, y0 + foot), box(x0, y1 - foot, x1, y1)]
            else:
                feet = [box(x0, y0, x0 + foot, y1), box(x1 - foot, y0, x1, y1)]
            polys(d, feet, 0, -drop, JOIN)
            poly(d, box(x0, y0, x1, y1), -drop, -bar, JOIN)
    return d


def chamfer_circles(part, centres, radius, z_list, size):
    """Chamfers the circular edges of that radius at the given centres and heights above the rim."""
    edges = adsk.core.ObjectCollection.create()
    for e in part.body.edges:
        g = e.geometry
        if g.curveType == adsk.core.Curve3DTypes.Circle3DCurveType and abs(g.radius - cm(radius)) < 1e-4 and \
                any(abs(g.center.z - cm(P["rim_z"] + z)) < 1e-4 for z in z_list) and any(math.hypot(g.center.x - cm(x), g.center.y - cm(y)) < 1e-4 for x, y in centres):
            edges.add(e)
    assert edges.count == len(z_list) * len(centres), f"{part.comp.name}: {edges.count} edges found"
    ch = part.comp.features.chamferFeatures.createInput2()
    ch.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, VI.createByString(f"{size} mm"), False)
    part.comp.features.chamferFeatures.add(ch)


def chamfer_bore(part, z_list, size=0.6):
    """Breaks the cable bore's edge at the given heights above the rim (PAN-11)."""
    chamfer_circles(part, [(0.0, 0.0)], P["cable_bore_d"] / 2, z_list, size)


def hexagon_pts(x, y, r, turn):
    """A hexagon of corner radius r; its first corner at `turn` degrees."""
    return [(x + r * math.cos(math.radians(turn + 60 * k)), y + r * math.sin(math.radians(turn + 60 * k))) for k in range(6)]


def nut_r():
    return (5.5 + 2 * P["fit_clr"]) / math.sqrt(3)


def build_slide_plate(root):
    """The motor's slide plate: its body as wide as the motor, ears over it with a nut under each; the motor on four countersunk M3."""
    s = Part(root, "print_pan_slide_plate")
    my, z, h = -L.BELT_C, L.SLIDE_Z[0], L.SLIDE_Z[1] - L.SLIDE_Z[0]
    w, hb, he = L.SLIDE
    poly(s, box(-G.A, my - hb, G.A, my + hb), z, h, NEW)
    polys(s, [box(sx * (G.A - 0.5), my - he, sx * w, my + he) for sx in (-1, 1)], z, h, JOIN)
    cyl(s, 0, my, MOTOR_BOSS_D, z, h, CUT)
    face = [(sx, my + sy) for sx in (-15.5, 15.5) for sy in (-15.5, 15.5)]
    holes(s, face, "m3_clear_d", z, h)
    chamfer_circles(s, face, P["m3_clear_d"] / 2, [L.SLIDE_Z[1]], 1.4)                  # countersunk heads flush with the plate's top
    nuts = [(sx, my + sy) for sx, sy in L.SLIDE_SCREWS]
    holes(s, nuts, "m3_clear_d", z, h)
    polys(s, [hexagon_pts(x, y, nut_r(), 90.0) for x, y in nuts], z, "slide_nut_depth", CUT)    # flats across the ear
    return s


def build_cover(root, D):
    """A cup over the stage, printed lid down. It follows the deck round the two recesses and hangs on four posts."""
    c = Part(root, "print_pan_cover")
    zb, zl, zt = L.COVER
    ro, t = P["base_od"] / 2, L.COVER_INNER
    ri = ro - L.COVER_WALL
    cyl(c, 0, 0, "base_od", zb, zt - zb, NEW)
    cyl(c, 0, 0, f"base_od - {2 * L.COVER_WALL} mm", zb, zl - zb, CUT)
    cyl(c, 0, 0, L.COVER_HOLE_D, zl, zt - zl, CUT)
    polys(c, [recess_box(*r) for r in recesses()], zb, zt - zb, CUT)

    def tip(ya, yb):   # where a wall along x ends inside the round wall
        return (math.sqrt(ri ** 2 - min(abs(ya), abs(yb)) ** 2) + math.sqrt(ro ** 2 - max(abs(ya), abs(yb)) ** 2)) / 2

    for s, x, y0, y1 in recesses():   # a wall round each recess: back, south side, north side
        a, b = tip(y0 - t, y0), tip(y1, y1 + t)
        poly(c, [(s * (x - t), y0 - t), (s * a, y0 - t), (s * a, y0), (s * x, y0), (s * x, y1), (s * b, y1), (s * b, y1 + t), (s * (x - t), y1 + t)], zb, zl - zb, JOIN)
    posts = [polar(L.COVER_POST_R, a) for a in L.COVER_POSTS]
    for x, y in posts:
        cyl(c, x, y, L.COVER_POST_D, L.PLATE[1], zl - L.PLATE[1], JOIN)
    holes(c, posts, "m3_clear_d", L.PLATE[1], COVER_SEAT - 0.2 - L.PLATE[1])   # a 0.2 mm skin under each seat, so the seat prints as a bridge: drilled out after printing
    holes(c, posts, "m3_head_d", zt, -(zt - COVER_SEAT))                       # heads under the lid's face: the yoke turns above it
    poly(c, [(-3.0, 60.0), (3.0, 60.0), (0.0, 67.0)], zt, -0.4, CUT)          # an arrow in the lid: north, over the sensor carriage
    return c


def build_frame(root, D):
    f = Part(root, "print_pan_frame")
    y_out, y_in = -G.C_OUT, -G.C_IN
    cyl(f, 0, 0, 2 * L.PLATE_R, L.PLATE[0], L.PLATE[1] - L.PLATE[0], NEW)
    cyl(f, 0, 0, f"{L.BEARING[1]} mm + bearing_fit", L.BEARING_U[0], L.BEARING_U[1] - L.BEARING_U[0], CUT)   # upper bearing, from above, on a 2 mm ledge
    cyl(f, 0, 0, LEDGE_BORE, L.PLATE[0], L.PLATE[1] - L.PLATE[0], CUT)
    # the motor shaft; a notch for the key on each north slide screw; the carriage's arm
    cuts = [stadium(0.0, y_out, y_in, L.PLATE_SHAFT_HOLE_D)] + [stadium(sx, y_out + sy, y_in + sy, L.KEY_HOLE_D) for sx, sy in L.SLIDE_SCREWS if sy > 0]
    cuts.append(box(-L.CARRIAGE_W - 1.5, L.SENSOR_Y - 10.0, L.CARRIAGE_W + 1.5, L.PLATE_R + 5.0))
    g = L.COVER_INNER + 0.9   # flats on the plate: 0.9 mm to the cover's walls round the recesses
    cuts += [recess_box(s, x - g, y0 - g, y1 + g, L.PLATE_R + 5.0) for s, x, y0, y1 in recesses()]
    polys(f, cuts, L.PLATE[0], L.PLATE[1] - L.PLATE[0], CUT)
    holes(f, [polar(L.COVER_POST_R, a) for a in L.COVER_POSTS], "insert_hole_d", L.PLATE[1], "-insert_depth")   # the cover's posts
    holes(f, L.IDLERS, "m3_clear_d", L.PLATE[0], L.PLATE[1] - L.PLATE[0])
    holes(f, L.IDLERS, "m3_head_d", L.PLATE[1], -3.2)
    polys(f, [arc(L.LEG_R[0], L.LEG_R[1], a0, a1) for a0, a1 in L.LEGS], L.DECK[1], L.PLATE[0] - L.DECK[1], JOIN)
    holes(f, [polar(L.LEG_SCREW_R, a) for a in L.LEG_SCREWS], "insert_hole_d", L.DECK[1], "insert_depth")
    poly(f, arc(STOP_BLOCK_R, L.LEG_R[0] + 0.5, L.STOP_AT - L.STOP_BLOCK, L.STOP_AT + L.STOP_BLOCK, 6), L.PLATE[0], -(L.PLATE[0] - L.STOP_BLOCK_Z), JOIN)   # the stop
    return f


def build_shaft(root, cx=0.0, name="print_pan_shaft"):
    s = Part(root, name)
    cyl(s, cx, 0, L.FLANGE_D, L.FLANGE[0], L.FLANGE[1] - L.FLANGE[0], NEW)
    poly(s, gt2(L.RING_TEETH, cx), L.TEETH[0], L.TEETH[1] - L.TEETH[0], JOIN)
    cyl(s, cx, 0, L.RING_D, L.BOSS[0], L.BOSS[1] - L.BOSS[0], JOIN)
    cyl(s, cx, 0, "shaft_d", L.SHAFT_END, L.BOSS[0] - L.SHAFT_END, JOIN)
    shaft_grooves(s, cx, 0, L.SHAFT_END, L.HUB_TOP + 0.2 - L.SHAFT_END)
    cyl(s, cx, 0, "cable_bore_d", L.SHAFT_END, L.FLANGE[1] - L.SHAFT_END, CUT)
    # the yoke's centring: a short wall at the bore's mouth, under a 45 degree roof, so it prints flange down without support
    cyl(s, cx, 0, L.CENTRE_D, L.FLANGE[1], -L.CENTRE_H, CUT)
    chamfer_circles(s, [(cx, 0)], P["cable_bore_d"] / 2, [L.SHAFT_END], 0.6)
    chamfer_circles(s, [(cx, 0)], P["cable_bore_d"] / 2, [L.FLANGE[1] - L.CENTRE_H], (L.CENTRE_D - P["cable_bore_d"]) / 2 - 0.1)
    ties = [(cx + x, y) for x, y in (polar(L.TIE_R, a) for a in L.TIES)]
    holes(s, ties, "m3_clear_d", L.SHAFT_END, L.FLANGE[1] - L.SHAFT_END)
    holes(s, ties, L.TIE_HEAD_D, L.FLANGE[1], f"-({L.FLANGE[1]} mm - tie_head_z)")
    yoke = [(cx + x, y) for x, y in (polar(L.YOKE_R, a) for a in L.YOKE)]
    holes(s, yoke, "insert_hole_d", L.FLANGE[1], "-insert_depth")            # pressed from the top face, where the yoke's screws enter
    return s


def build_small(root):
    cap = Part(root, "print_pan_cap")
    cyl(cap, 0, 0, L.CAP_D, L.CAP[0], L.CAP[1] - L.CAP[0], NEW)
    cyl(cap, 0, 0, L.RING_D, L.CAP[1], L.BEARING_L[0] - L.CAP[1], JOIN)        # a lip that touches the inner ring only
    cyl(cap, 0, 0, "cable_bore_d", L.CAP[0], L.BEARING_L[0] - L.CAP[0], CUT)
    holes(cap, [polar(L.TIE_R, a) for a in L.TIES], "m3_clear_d", L.CAP[0], L.BEARING_L[0] - L.CAP[0])
    # nut pockets, a flat towards the bore so the wall there is as thick as it can be
    polys(cap, [hexagon_pts(*polar(L.TIE_R, a), nut_r(), a + 30) for a in L.TIES], L.CAP[0], "nut_depth", CUT)
    chamfer_bore(cap, [L.CAP[0]])

    sp = Part(root, "print_pan_spacer")
    cyl(sp, 0, 0, L.RING_D, L.SPACER[0], L.SPACER[1] - L.SPACER[0], NEW)
    keyed_bore(sp, 0, 0, L.SPACER[0], L.SPACER[1] - L.SPACER[0])

    disc = Part(root, "print_pan_stop_disc")
    cyl(disc, 0, 0, 2 * L.STOP_R[0], L.DISC[0], L.DISC[1] - L.DISC[0], NEW)
    poly(disc, arc(L.STOP_R[0] - 2.0, L.STOP_R[1], L.STOP_AT + 180 - L.STOP_TOOTH, L.STOP_AT + 180 + L.STOP_TOOTH, 6), L.DISC[0], L.DISC[1] - L.DISC[0], JOIN)
    cyl(disc, 0, 0, L.RING_D, L.DISC[0], L.HUB_TOP - L.DISC[0], JOIN)
    keyed_bore(disc, 0, 0, L.DISC[0], L.HUB_TOP - L.DISC[0])

    for i, (x, y) in enumerate(L.IDLERS):   # each spacer touches the bearing's inner ring only, on a 5 mm step
        lo = Part(root, f"print_pan_idler_spacer_low_{i + 1}")
        foot_z, foot_top = L.IDLER_FOOT[1], L.IDLER_FOOT[2]
        cyl(lo, x, y, L.IDLER_FOOT[0], foot_z, foot_top - foot_z, NEW)              # the foot, which the deck's pocket locates
        cyl(lo, x, y, L.IDLER_SPACER_D, foot_top, L.IDLER[0] - 0.4 - foot_top, JOIN)
        cyl(lo, x, y, 5.0, L.IDLER[0] - 0.4, 0.4, JOIN)
        cyl(lo, x, y, "m3_clear_d", foot_z, L.IDLER[0] - foot_z, CUT)
        poly(lo, hexagon_pts(x, y, nut_r(), 0.0), foot_z, 1.9, CUT)   # a thin nut, DIN 439, from the foot's underside
        hi = Part(root, f"print_pan_idler_spacer_top_{i + 1}")
        cyl(hi, x, y, 8.0, L.IDLER[1] + 0.4, L.PLATE[0] - L.IDLER[1] - 0.4, NEW)
        cyl(hi, x, y, 5.0, L.IDLER[1], 0.4, JOIN)
        cyl(hi, x, y, "m3_clear_d", L.IDLER[1], L.PLATE[0] - L.IDLER[1], CUT)


def build_pulley(root, teeth, cx, name):
    p = Part(root, name)
    poly(p, gt2(teeth, cx), L.PULLEY[0], L.PULLEY[1] - L.PULLEY[0], NEW)
    keyed_bore(p, cx, 0, L.PULLEY[0], L.PULLEY[1] - L.PULLEY[0])      # a plain disc (S1-10)
    return p


def build_sensor(root):
    y, w = L.SENSOR_Y, L.CARRIAGE_W
    p = Part(root, "print_pan_sensor_pulley")
    poly(p, gt2(L.RING_TEETH, 0.0, y), L.S_TEETH[0], L.S_TEETH[1] - L.S_TEETH[0], NEW)
    cyl(p, 0, y, L.SENSOR_FLANGE_D, L.S_TEETH[0] - 0.6, 0.6, JOIN)                       # a flange under the belt, above the plate
    cyl(p, 0, y, 12.0, L.ARM[1], L.S_TEETH[0] - 0.6 - L.ARM[1], JOIN)                    # runs on this ring
    cyl(p, 0, y, "sensor_journal_d", L.ARM[0] + 0.4, L.ARM[1] - L.ARM[0] - 0.4, JOIN)
    cyl(p, 0, y, 6.1, L.S_TEETH[1], -2.6, CUT)                                            # the magnet, on the axis, no steel near

    c = Part(root, "print_pan_sensor_carriage")                                           # prints on its side
    poly(c, box(-L.FOOT[0], L.FOOT[1], L.FOOT[0], L.FOOT[2]), L.DECK[1], 4.0, NEW)        # the feet, beside the column
    poly(c, box(-w, L.COLUMN_Y[0], w, L.COLUMN_Y[1]), L.DECK[1], L.SEAT[0] - L.DECK[1], JOIN)
    poly(c, box(-w, y - 7.5, w, L.COLUMN_Y[0] + 1.0), L.ARM[0], L.ARM[1] - L.ARM[0], JOIN)
    cyl(c, 0, y, "sensor_journal_d + sensor_journal_fit", L.ARM[0], L.ARM[1] - L.ARM[0], CUT)
    half = P["m3_clear_d"] / 2
    polys(c, [box(sx - half, sy - L.SENSOR_TRAVEL - half, sx + half, L.FOOT[2] + 2.0) for sx, sy in L.FEET], L.DECK[1], 4.0, CUT)   # forks, open to the north
    holes(c, L.SEAT_SCREWS, "insert_hole_d", L.SEAT[0], "-insert_depth")

    s = Part(root, "print_pan_sensor_seat")                                               # placeholder until the sensor board is chosen
    poly(s, box(-w, L.SEAT_Y[0], w, L.SEAT_Y[1]), L.SEAT[0], L.SEAT[1] - L.SEAT[0], NEW)
    poly(s, box(-L.BOARD_POCKET, L.SEAT_Y[0] - 1.0, L.BOARD_POCKET, y + 11.6), L.SEAT[0] + 1.6, L.SEAT[1] - L.SEAT[0] - 1.6, CUT)   # the board, chip down, between shims
    cyl(s, 0, y, 10.0, L.SEAT[0], 1.6, CUT)
    holes(s, L.SEAT_SCREWS, "m3_clear_d", L.SEAT[0], L.SEAT[1] - L.SEAT[0])

    k = Part(root, "print_pan_sensor_clamp")                                              # a flat bar: it holds the seat and the board down
    poly(k, box(-10.0, y + 5.0, 10.0, L.SEAT_Y[1]), L.SEAT[1], 2.0, NEW)
    holes(k, L.SEAT_SCREWS, "m3_clear_d", L.SEAT[1], 2.0)


def build_fit_test(root):
    """The fits that matter, as three small prints beside the model."""
    x = LOOSE_X + 110.0
    a = Part(root, "print_pan_fit_seat")
    cyl(a, x, 70.0, L.BEARING[1] + 12.0, 0, 9.0, NEW)
    cyl(a, x, 70.0, f"{L.BEARING[1]} mm + bearing_fit", 2.0, 7.0, CUT)
    cyl(a, x, 70.0, LEDGE_BORE, 0, 2.0, CUT)
    b = Part(root, "print_pan_fit_journal")
    cyl(b, x, 0.0, "shaft_d", 0, 16.0, NEW)
    shaft_grooves(b, x, 0.0, 0, 16.0)
    cyl(b, x, 0.0, "cable_bore_d", 0, 16.0, CUT)
    c = Part(root, "print_pan_fit_key")
    cyl(c, x, -60.0, L.SHAFT_D + 15.0, 0, 6.0, NEW)
    keyed_bore(c, x, -60.0, 0, 6.0)


def belt_ring(root, name, label, circles, z, h):
    """A belt along its real path round the circles [(centre, pitch radius, +1 teeth side / -1 back)], as a band:
    BELT_OUT outside its pitch line (its back), BELT_IN inside it (its teeth)."""
    _, spans, wraps = G.belt_path(circles)

    def edge(off):
        pts = []
        for i, ((cx, cy), r, s) in enumerate(circles):
            a0 = spans[i - 1][2]                    # the right normal (outward) of the incoming span turns to that of the outgoing one
            sweep = s * wraps[i]
            n = max(2, int(wraps[i] * 40 / (2 * math.pi)) + 2)
            for k in range(n + 1):
                a = a0 + sweep * k / n
                nx, ny = math.sin(a), -math.cos(a)
                pts.append((cx + (r * s + off) * nx, cy + (r * s + off) * ny))
        return pts

    b = Part(root, name)
    sk = b.sketch(Z(z))
    b.poly(sk, edge(G.BELT_OUT))
    b.poly(sk, edge(-G.BELT_IN))
    profs = adsk.core.ObjectCollection.create()
    for pr in sk.profiles:
        if pr.profileLoops.count == 2:
            profs.add(pr)
    assert profs.count == 1, f"{name}: {profs.count} ring profiles"
    ext = b.comp.features.extrudeFeatures
    inp = ext.createInput(profs, NEW)
    inp.setDistanceExtent(False, VI.createByString(f"{h} mm"))
    b.body = ext.add(inp).bodies.item(0)
    b.body.name = label


def refs(root):
    """Bought parts and references, as plain solids."""
    tb = adsk.fusion.TemporaryBRepManager.get()
    rim = P["rim_z"]
    my = -L.BELT_C

    def tube(x, y, z0, z1, d, bore=0.0, d1=None):
        a, b = P3.create(cm(x), cm(y), cm(rim + z0)), P3.create(cm(x), cm(y), cm(rim + z1))
        body = tb.createCylinderOrCone(a, cm(d / 2), b, cm((d1 or d) / 2))
        if bore:
            tb.booleanOperation(body, tb.createCylinderOrCone(a, cm(bore / 2), b, cm(bore / 2)), adsk.fusion.BooleanTypes.DifferenceBooleanType)
        return body

    def block(x0, y0, x1, y1, z0, z1):
        c = P3.create(cm((x0 + x1) / 2), cm((y0 + y1) / 2), cm(rim + (z0 + z1) / 2))
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0), cm(x1 - x0), cm(y1 - y0), cm(z1 - z0)))

    def add(name, bodies):
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = name
        bf = occ.component.features.baseFeatures.add()
        bf.startEdit()
        for label, b in bodies:
            occ.component.bRepBodies.add(b, bf).name = label
        bf.finishEdit()

    add("koop_pan_6807_2RS", [("lower", tube(0, 0, *L.BEARING_L, L.BEARING[1], L.BEARING[0])), ("upper", tube(0, 0, *L.BEARING_U, L.BEARING[1], L.BEARING[0]))])
    add("koop_pan_F623", [(f"idler {i + 1}", tube(x, y, *L.IDLER, 11.5, 3.0)) for i, (x, y) in enumerate(L.IDLERS)])
    belt_z = BELT_PLANE
    add("koop_pan_GT2_16T", [("pulley, flanges 14 mm (estimate), 4.5 mm under the belt plane", tube(0, my, belt_z - 4.5, belt_z + 9.5, 2 * G.belts.PULLEY_FLANGE_R)),
                             ("motor shaft", tube(0, my, L.MOTOR_FACE, L.MOTOR_FACE + 24.0, 5.0))])
    add("koop_pan_magnet_D6x2.5", [("magnet", tube(0, L.SENSOR_Y, L.S_TEETH[1] - 2.5, L.S_TEETH[1], 6.0))])
    add("koop_pan_inserts", [(f"rim insert at {a}", tube(*polar(L.RIM_R, a), 0.0, 5.7, P["insert_hole_d"], 3.0)) for a in L.RIM_ANGLES])

    face = [(sx, my + sy) for sx in (-15.5, 15.5) for sy in (-15.5, 15.5)]
    top = L.SLIDE_Z[1]
    screws = [(f"motor M3x6 countersunk head {i + 1}", tube(x, y, top - 1.5, top, 3.0, d1=6.0)) for i, (x, y) in enumerate(face)]
    screws += [(f"motor M3x6 countersunk shank {i + 1}", tube(x, y, top - 6.0, top - 1.5, 3.0)) for i, (x, y) in enumerate(face)]
    nut_top = L.SLIDE_Z[0] + P["slide_nut_depth"]
    for i, (sx, sy) in enumerate(L.SLIDE_SCREWS):
        x, y = sx, my + sy
        screws += [(f"slide washer {i + 1}", tube(x, y, L.DECK[1], L.DECK[1] + 0.5, 7.0, 3.2)),
                   (f"slide head {i + 1}", tube(x, y, L.DECK[1] + 0.5, L.DECK[1] + 3.5, 5.5)),
                   (f"slide M3x{L.SLIDE_SCREW:.0f} {i + 1}", tube(x, y, L.DECK[1] + 0.5 - L.SLIDE_SCREW, L.DECK[1] + 0.5, 3.0)),
                   (f"slide nut {i + 1}", tube(x, y, nut_top - NUT_M3, nut_top, 5.5, 3.0))]
    screws += [(f"tie M3x50 at {a}", tube(*polar(L.TIE_R, a), TIE_HEAD_Z - TIE_LEN, TIE_HEAD_Z, 3.0)) for a in L.TIES]
    screws += [(f"tie head at {a}", tube(*polar(L.TIE_R, a), TIE_HEAD_Z, TIE_HEAD_Z + 3.0, 5.5)) for a in L.TIES]
    screws += [(f"tie nut at {a}", tube(*polar(L.TIE_R, a), L.CAP[0] + P["nut_depth"] - NUT_M3, L.CAP[0] + P["nut_depth"], 5.5, 3.0)) for a in L.TIES]
    screws += [(f"carriage M3x8 {i + 1}", tube(x, y, L.DECK[1] + 4.0, L.DECK[1] + 7.0, 5.5)) for i, (x, y) in enumerate(L.FEET)]
    screws += [(f"sensor M3x12 button head {i + 1}", tube(x, y, L.SEAT[1] + 2.0, L.SEAT[1] + 3.65, 5.7)) for i, (x, y) in enumerate(L.SEAT_SCREWS)]
    lz = L.LEG_SCREW[1]
    screws += [(f"leg M3x{L.LEG_SCREW[0]:.0f} head at {a}", tube(*polar(L.LEG_SCREW_R, a), 0.2, lz, 5.5)) for a in L.LEG_SCREWS]
    screws += [(f"leg M3x{L.LEG_SCREW[0]:.0f} shank at {a}", tube(*polar(L.LEG_SCREW_R, a), lz, lz + L.LEG_SCREW[0] - 0.0, 3.0)) for a in L.LEG_SCREWS]
    add("koop_pan_screws", screws)
    bolt = L.PLATE[1] - 3.2
    add("koop_pan_idler_bolts", [(f"idler M3x25 {i + 1}", tube(x, y, bolt - 25.0, bolt, 3.0)) for i, (x, y) in enumerate(L.IDLERS)] +
        [(f"idler head {i + 1}", tube(x, y, bolt, bolt + 3.0, 5.5)) for i, (x, y) in enumerate(L.IDLERS)])
    add("koop_pan_cover_screws", [(f"cover M3x20 at {a}", tube(*polar(L.COVER_POST_R, a), COVER_SEAT - COVER_SCREW[0], COVER_SEAT, 3.0)) for a in L.COVER_POSTS] +
        [(f"cover head at {a}", tube(*polar(L.COVER_POST_R, a), COVER_SEAT, COVER_SEAT + 3.0, 5.5)) for a in L.COVER_POSTS])
    board = L.SEAT[0] + 2.1
    add("ref_pan_sensor_board", [("board 23 x 23, on a 0.5 mm shim", block(-11.5, L.SENSOR_Y - 11.5, 11.5, L.SENSOR_Y + 11.5, board, board + 1.6)),
                                 ("chip", block(-2.5, L.SENSOR_Y - 2.0, 2.5, L.SENSOR_Y + 2.0, board - 1.55, board))])

    # the belts, each along its real path; the two drive set-ups each at its tight centres
    for setup, name in (("7.5:1", "ref_pan_belt_75"), ("6.25:1", "ref_pan_belt_625")):
        teeth = L.SETUPS[setup][0]
        belt_ring(root, name, f"drive belt {setup}, {teeth}T", G.circles(setup, G.tight(setup)), belt_z - G.BELT_HALF_W, 2 * G.BELT_HALF_W)
    r = G.belts.pitch_d(L.RING_TEETH) / 2
    belt_ring(root, "ref_pan_belt_sensor", "sensor belt", [((0.0, 0.0), r, 1), ((0.0, L.SENSOR_Y), r, 1)], L.S_TEETH[0], L.S_TEETH[1] - L.S_TEETH[0])
    lim = Part(root, "ref_pan_stop_at_limits")
    for a in (L.STOP_AT + 180 - 170, L.STOP_AT + 180 + 170):
        poly(lim, arc(L.STOP_R[0] - 2.0, L.STOP_R[1], a - L.STOP_TOOTH, a + L.STOP_TOOTH, 6), L.DISC[0], L.DISC[1] - L.DISC[0], NEW)
        lim.body.name = f"stop tooth at {a - L.STOP_AT - 180:+.0f} degrees"


def build():
    app = adsk.core.Application.get()
    bb.build()
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent
    design.userParameters.add("rim_z", VI.createByString("floor_t + interior_h"), "mm", "Top of the shell's rim, where the deck sits")
    P["rim_z"] = P["floor_t"] + P["interior_h"]
    for name, v, comment in PARAMS:
        design.userParameters.add(name, VI.createByString(f"{v:.4f} mm"), "mm", comment)
        P[name] = v
    D = bb.turned(json.load(open(os.path.join(HERE, "..", "base", "board_data.json"))))  # noqa: F821
    build_deck(root, D)
    build_slide_plate(root)
    build_frame(root, D)
    build_cover(root, D)
    build_shaft(root)
    build_small(root)
    build_pulley(root, L.SETUPS["7.5:1"][0], 0.0, "print_pan_pulley_120T")
    build_pulley(root, L.SETUPS["6.25:1"][0], LOOSE_X, "print_pan_pulley_100T")   # the 6.25:1 set-up's pulley, beside the model
    build_sensor(root)
    build_fit_test(root)
    refs(root)
    app.activeViewport.fit()
