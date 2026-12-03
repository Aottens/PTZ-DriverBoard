#!/usr/bin/env python3
"""Form E for the tilt stage, calculated before it is designed (specs/modules/tilt.md, fourth pass: TLT-43, TLT-07, TLT-41).

  python3 mechanica/tilt/form_e.py [--selftest]

Form E: a sole disc of Ø165 on the pan flange; on it one arm, in plan the strip between a flat inner face at y = XI and the base's
cylinder r 82.5, at most 45 mm either side of the tilt axis's vertical plane; it rises straight to the tilt axis and ends in a half-cylinder
r 45. Hollow, wall T. Sizes come from tilt_geom.py (the third pass); the stack, the bearings, the shaft, the mount and the clamp plate are the
third pass's, so everything from the bearings outward is tilt_calc.py's model (copied here, because importing tilt_calc runs and exits).
Nothing here is tuned: a result that fails stays failing. Every assumption is printed with the word ASSUMED, and where the result hangs on an
uncertain model both a conservative (cons) and an optimistic (opt) figure are printed; a combination passes only when the conservative one does.

ponytail: hand formulas on idealised sections, in series, pure moments; the sole disc is cantilever strips; holes and slots in the arm's walls are left out.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "base")]
import stiffness as st  # noqa: E402
import tilt_geom as tg  # noqa: E402

ALONG, ACROSS = 20.0, 10.0           # N/mm2 in PETG along and across the layers (tilt_calc.py, pan_calc.py)
E = st.E                             # N/mm2
KT, KB, KS, INSERT = 2.0, 20000.0, 5000.0, 400.0   # tilt_calc.py: stress factor for holes, bearing N/mm, M3 N/mm, insert pull-out N (all ASSUMED there)
G0 = 9.81
R_BASE, HALF, BOSS_D = 82.5, 45.0, 62.8               # the base's cylinder; the arm's half width; the sole's boss (build_tilt.py)
UNDER, SOLE_TOP, POCKET_TOP = tg.SOLE_UNDER, tg.FOOT_TOP, tg.SOLE_BOX_TOP
FRONT = tg.WALL_I[1] - tg.MOTOR_FACE                  # 6.0: the front wall where the motor's face sits
XI0 = tg.y_of(tg.WALL_I[1])                           # 49.5: the third pass's inner face
STACK = XI0 - tg.CAMERA_Y                             # 48.1: from the inner face to the camera's near side
BRG_O, BRG_I = sum(tg.BEARING_O) / 2, sum(tg.BEARING_I) / 2
SPAN = BRG_I - BRG_O
C_BASE = math.radians(0.067)                          # base and pan stage, PAN-20
W2, W3 = 2.5 * G0 * 2, 2.5 * G0 * 3
XIS, TS, MOTOR_LENS = (28, 30, 32, 34, 36, 38), (3.0, 4.0), (34.0, 38.0, 40.0, 48.0)
OFF_MAX = (80.0, 92.0)                                # TLT-07, fourth pass: camera 125 / 150 mm wide


def sect(parts, n=0):
    """parts: [(polygon of (p, q), +1 solid or -1 hole)]. Returns area, centroid p, q and Ip = int (p-pc)^2, Iq = int (q-qc)^2 (as tilt_calc.py)."""
    A = Sp = Sq = Ip = Iq = 0.0
    for pts, s in parts:
        a = ap = aq = ip = iq = 0.0
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            c = x0 * y1 - x1 * y0
            a += c / 2; ap += (x0 + x1) * c / 6; aq += (y0 + y1) * c / 6
            ip += (x0 * x0 + x0 * x1 + x1 * x1) * c / 12; iq += (y0 * y0 + y0 * y1 + y1 * y1) * c / 12
        k = s * (1 if a > 0 else -1)
        A += k * a; Sp += k * ap; Sq += k * aq; Ip += k * ip; Iq += k * iq
    return A, Sp / A, Sq / A, Ip - Sp * Sp / A, Iq - Sq * Sq / A


def bredt(pts, ts):
    """Torsion constant of one closed cell: mid-line polygon and the wall thickness of each edge."""
    ls = [math.dist(a, b) / t for (a, b), t in zip(zip(pts, pts[1:] + pts[:1]), ts)]
    return 4 * sect([(pts, 1)])[0] ** 2 / sum(ls)


def props(outer, inner, T):
    """Section of a closed thin wall: outer polygon, inner polygon (None for solid), and for the Bredt cell the mid-line polygon is built by the caller.
    Returns area, centroid y, I about the centroid for bending about x (int y2: roll) and about y (int x2)."""
    A, xc, yc, Ix2, Iy2 = sect([(outer, 1)] + ([(inner, -1)] if inner else []))
    return A, yc, Iy2, Ix2


def arm_poly(XI, off=0.0, n=60):
    """The arm's plan, moved in by `off` all round: front face y = XI, sides x = +-45, back the cylinder r 82.5."""
    h, R, y0 = HALF - off, R_BASE - off, XI + off
    return [(-h, y0), (h, y0)] + [(x, math.sqrt(R * R - x * x)) for x in (h - 2 * h * i / n for i in range(n + 1))]


def arm_section(XI, T):
    """(area, centroid y, I roll, I about y, Bredt J) of the hollow arm; wall T all round (ASSUMED: the real front wall is thicker at the motor and the bearing)."""
    A, yc, Ir, Iy = props(arm_poly(XI), arm_poly(XI, T), T)
    mid = arm_poly(XI, T / 2)
    return A, yc, Ir, Iy, bredt(mid, [T] * len(mid))


def solid_J(a, b):
    return a * b ** 3 * (1 / 3 - 0.21 * (b / a) * (1 - b ** 4 / (12 * a ** 4)))   # a solid rectangle, a >= b (as tilt_calc.py)


def circle(cx, cy, d, n=180):
    return [(cx + d / 2 * math.cos(2 * math.pi * i / n), cy + d / 2 * math.sin(2 * math.pi * i / n)) for i in range(n)]


def shaft_I():
    """I of the printed shaft from tilt_geom's sizes: Ø29.9, bore Ø16, three tie holes Ø3.4 on r 12 (30, 150, 270 degrees) and three grooves
    5.2 wide from r 12.95 outwards (90, 210, 330; build_pan.py GROOVE_W, GROOVE_R). The section is three-fold symmetric, so I is the same about every axis."""
    parts = [(circle(0, 0, tg.SHAFT_D), 1), (circle(0, 0, tg.BORE_D), -1)] + [(circle(12 * math.cos(math.radians(a)), 12 * math.sin(math.radians(a)), 3.4), -1) for a in tg.TIES]
    for a in tg.GROOVES:
        t = math.radians(a)
        u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
        parts.append(([(r * u[0] + k * 2.6 * v[0], r * u[1] + k * 2.6 * v[1]) for r, k in ((12.95, -1), (14.8, -1), (14.8, 1), (12.95, 1))], -1))
    return sect(parts)[3], math.pi / 64 * (tg.SHAFT_D ** 4 - tg.BORE_D ** 4)


bend = lambda L, I: 1000 * L / (E * I)                # rad per N·m of a beam of length L mm
tor = lambda L, J: 1000 * L / ((E / (2 * (1 + st.NU))) * J)
deg = math.degrees


def sd2(rb, cs):
    return min(sum((rb + c) ** 2 for c in cs), sum((rb - c) ** 2 for c in cs))


def offsets(XI):
    """The camera's centre off the pan axis, 125 and 150 mm wide: the third pass's figure moved by the change of XI (the stack of 48.1 mm is kept)."""
    return [w / 2 + STACK - XI for w in tg.CAMERA_W]


def fit(XI, T, length):
    """Numbers of the motor's fit in the hollow, for both set-ups; positive is clearance in mm."""
    a = tg.MOTOR_SQ / 2
    y_back = XI + FRONT + length
    out = {"corner": (R_BASE - T) - math.hypot(a, y_back) - tg.MOTOR_BACK,        # the motor's far corner against the cylinder's inner wall, 0.8 behind it
           "side": (HALF - T) - (a + tg.MOTOR_LANE),                               # beside the motor, to the flat side's inner face
           "stack": math.sqrt(R_BASE ** 2 - (tg.COLLAR_D / 2) ** 2) - (XI + tg.WALL_I[1] - tg.WELL_T)}   # the bearing, cap, sensor and lid stack, 47.5 deep, inside the cylinder at x +-19
    for name, (teeth, belt) in tg.SETUPS.items():
        c = tg.centres(teeth, belt)
        low = tg.H - (c + tg.TRAVEL)                                               # the motor's axis at the tensioned end of its slot
        high = tg.H - (c - tg.SLACK)
        out[name] = {"c": c, "under_flat": low - a - SOLE_TOP, "under_pocket": low - a - POCKET_TOP, "roof": tg.BEARING_SEAT_Z - (high + a),
                     "pulley": low - 7.0 - SOLE_TOP}                               # the 16T's flange (r 7, belts.py) over the sole's top
    return out


def fits(XI, T, length):
    f = fit(XI, T, length)
    return f["corner"] >= 0 and f["side"] >= 0 and f["stack"] >= 0 and all(f[n]["under_pocket"] >= 0.5 and f[n]["roof"] >= 0 and f[n]["pulley"] >= 0 for n in tg.SETUPS)


def joint_pattern(XI):
    """ASSUMED: eight M3 on the arm's footprint, 6 mm in from its outline: three along the front, three along the back (x -37, 0, 37), one at each side's middle."""
    yf = XI + 6.0
    yb = lambda x: math.sqrt((R_BASE - 6.0) ** 2 - x * x)
    sides = [(s * (HALF - 6.0), (yf + yb(HALF - 6.0)) / 2) for s in (1, -1)]
    return [(x, yf) for x in (-37, 0, 37)] + [(x, yb(x)) for x in (-37, 0, 37)] + sides


def joint_links(pat):
    ys, xs = [p[1] for p in pat], [p[0] for p in pat]
    yc, xc = sum(ys) / len(ys), sum(xs) / len(xs)
    return 1000 / (KS * sum((y - yc) ** 2 for y in ys)), 1000 / (KS * sum((x - xc) ** 2 + (y - yc) ** 2 for x, y in zip(xs, ys))), yc


def disc(pat, opt, M=1.0):
    """The sole disc as radial cantilever strips from the boss's edge to each joint screw, the six flange screws and the boss holding the centre.
    Moment M (N·mm) about x is taken by the screws as in the joint (force proportional to the distance from the pattern's centroid). cons: strip width 2 a
    (45 degree spread), the sole 10.3 thick as under the motor's pocket; opt: width 2 a tan 60, 13.4 thick. Returns rad per N·m and the largest bending stress, N/mm2."""
    ys = [p[1] for p in pat]
    yc = sum(ys) / len(ys)
    S = sum((y - yc) ** 2 for y in ys)
    t = (SOLE_TOP if opt else POCKET_TOP) - UNDER
    th, sg = 0.0, 0.0
    for x, y in pat:
        F = M * (y - yc) / S
        a = math.hypot(x, y) - BOSS_D / 2
        b = 2 * a * (math.tan(math.radians(60)) if opt else 1.0)
        th += F * 4 * F * a ** 3 / (E * b * t ** 3) / M
        sg = max(sg, 6 * abs(F) * a / (b * t ** 2))
    return 1000 * th, sg


def evaluate(XI, T, opt):
    """Roll and yaw links [(name, rad per N·m)] with their sum; opt = every uncertain model on its optimistic side together."""
    sx = [tg.YOKE_R * math.sin(math.radians(a)) for a in tg.YOKE_ANGLES]
    cx = [tg.YOKE_R * math.cos(math.radians(a)) for a in tg.YOKE_ANGLES]
    pat = joint_pattern(XI)
    jr, jy, _ = joint_links(pat)
    A, yc, Ir, Iy, J = arm_section(XI, T)
    s_roll = props(arm_poly(XI), None, T)[2]
    L_all, L_h = tg.H - SOLE_TOP, tg.BOX_Z[1] - SOLE_TOP
    if opt:        # solid from the motor room's ridge up to the axis
        arm_r = [("arm, hollow", bend(L_h, Ir)), ("arm, solid top", bend(tg.H - tg.BOX_Z[1], s_roll))]
        arm_y = [("arm, hollow", tor(L_h, J)), ("arm, solid top", tor(tg.H - tg.BOX_Z[1], solid_J(2 * HALF, R_BASE - XI)))]
    else:
        arm_r, arm_y = [("arm, hollow", bend(L_all, Ir))], [("arm, hollow", tor(L_all, J))]
    Rc = math.hypot(tg.PLATE_SCREW, tg.PLATE_SCREW)
    cs = [tg.PLATE_SCREW, -tg.PLATE_SCREW, tg.PLATE_SCREW, -tg.PLATE_SCREW]
    dmax, S4 = tg.PLATE_SQ / 2 + tg.PLATE_SCREW, sd2(tg.PLATE_SQ / 2, cs)
    stub = lambda L, t: 1000 * dmax / S4 * L ** 3 / (3 * E * 2 * L * t ** 3 / 12) / dmax
    Lp = Rc - 55.6 / 2 if not opt else tg.PLATE_SCREW - tg.CLAMP[1] / 2   # cons: cantilever from the clamp plate's boss; opt: the rigid clamp covers it to its edge
    clamp = 1000 / (KS * S4) + stub(Lp, tg.PLATE_FLANGE)
    I_sh = shaft_I()[0]
    tail = [("two bearings", 2 * 1000 / (KB * SPAN ** 2)), ("shaft overhang", bend(tg.FACE - BRG_I, I_sh)),
            ("mount: boss, six screws", 1000 / (KS * min(sd2(tg.MOUNT_BOSS_D / 2, sx), sd2(tg.MOUNT_BOSS_D / 2, cx))) + bend(tg.MOUNT[0] - tg.FACE, math.pi / 64 * tg.MOUNT_BOSS_D ** 4)),
            ("mount: plate at the corner screws", stub(Rc - tg.MOUNT_BOSS_D / 2, tg.MOUNT[1] - tg.MOUNT[0])), ("clamp plate: screws and flange", clamp)]
    roll = [("foot: six screws", 1000 / (KS * sd2(BOSS_D / 2, sx))), ("sole disc bending", disc(pat, opt)[0]), ("sole-to-arm joint", jr)] + arm_r + tail
    yaw = [("sole-to-arm joint", jy)] + arm_y + tail
    return roll, yaw


def rock(c_roll, off, m_cam=2.0, m_head=1.5, head_h=0.1):
    """Rocking frequency about the lens axis: base and pan stage in series, J from the real heights (review B5): the camera on the tilt axis,
    219.8 mm above the base's underside, and off by `off`; the head's 1.5 kg 0.1 m up as in base/stiffness.py (ASSUMED unchanged)."""
    h = (45.0 + tg.RIM_TO_FLANGE + tg.H) / 1000
    J = m_cam * (h ** 2 + (off / 1000) ** 2) + m_head * head_h ** 2
    return math.sqrt(1 / ((C_BASE + c_roll) * J)) / (2 * math.pi), J


def strength(XI, T, opt):
    """[(name, N/mm2, limit)]: the sole (2 g, along layers), the arm's root (3 g, across layers, with the file's factor 2 for holes unless opt), the shaft."""
    off = offsets(XI)[1]                                    # the 150 mm camera, the worst lever; 2.5 kg
    pat = joint_pattern(XI)
    _, _, yc_j = joint_links(pat)
    Mj = W2 * (off + yc_j)                                  # N·mm about the joint's centroid axis
    sole = disc(pat, opt, Mj)[1]
    A, yc, Ir, Iy, J = arm_section(XI, T)
    ymax = max(y for _, y in arm_poly(XI))
    c = max(yc - XI, ymax - yc)
    arm = W3 * (off + yc) * c / Ir * (1 if opt else KT)
    Ms = W3 * (tg.CAMERA_T + tg.CAMERA_W[1] / 2 - tg.BEARING_I[1]) / 1000
    shaft = KT * Ms * 1000 / (shaft_I()[0] / (tg.SHAFT_D / 2))
    return [("sole along layers", sole, ALONG), ("arm root across layers" + ("" if opt else " (x2)"), arm, ACROSS), ("shaft across layers", shaft, ACROSS)]


def pan21(m, off):
    """pan_calc.py PAN-21 at mass m kg, `off` mm off the axis, times 3: (name, value, limit). Its own 60 mm, 2.5 kg gives 4.41 N·m."""
    M, W = m * G0 * off / 1000 * 3, m * G0 * 3
    return [("pan bearing N", M / 0.0255, 730.0), ("tie screw N", M * 1000 / (15.0 + 11.6 * 0.5), 2900.0),
            ("deck at the legs N/mm2", 6 * (M * 1000 / (math.pi * 47.0)) / 64, ALONG), ("top plate N/mm2", 6 * (M * 1000 / (math.pi * 21.0)) / 81, ALONG),
            ("yoke screws on r25 N", 2 * M / (6 * 0.025), INSERT), ("rim screws N", 2 * M / (6 * 0.076), INSERT), ("leg screws N", M / 0.094 / 3, INSERT)]


def selftest():
    b, h, t = 60.0, 40.0, 2.0
    r = lambda x, y: [(-x / 2, -y / 2), (x / 2, -y / 2), (x / 2, y / 2), (-x / 2, y / 2)]
    A, yc, Ir, Iy = props(r(b, h), r(b - 2 * t, h - 2 * t), t)
    assert abs(Ir - (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12) < 1e-6 and abs(Iy - (h * b ** 3 - (h - 2 * t) * (b - 2 * t) ** 3) / 12) < 1e-6 and abs(yc) < 1e-9, "rectangle moments"
    assert abs(bredt(r(b - t, h - t), [t] * 4) - 2 * t * (b - t) ** 2 * (h - t) ** 2 / ((b - t) + (h - t))) < 1e-6, "Bredt of a thin rectangle"
    XI, h_ = 32.0, HALF
    exact = h_ * math.sqrt(R_BASE ** 2 - h_ ** 2) + R_BASE ** 2 * math.asin(h_ / R_BASE) - 2 * h_ * XI
    assert abs(sect([(arm_poly(XI), 1)])[0] / exact - 1) < 1e-3, "the arm's outline area"
    assert abs(sum(m for _, m, _ in [("M", 2.5 * G0 * 0.060 * 3, 0)]) - 4.41) < 0.01 and abs(pan21(2.5, 60.0)[0][1] - 4.41 / 0.0255) < 1, "pan_calc's own PAN-21 figure"
    assert abs(offsets(XI0)[0] - 61.1) < 0.05 and abs(offsets(XI0)[1] - 73.6) < 0.05, "the third pass's camera offsets"
    print("selftest ok: thin rectangle (I and Bredt), arm outline area, PAN-21 at 60 mm, camera offsets at the third pass's inner face")


def main():
    global KS, KB, E
    if "--selftest" in sys.argv:
        return selftest()
    I_sh, I_tube = shaft_I()
    print("FORM E, calculated before its design. Sizes from tilt_geom.py (third pass). Camera 2 kg for rocking; 2.5 kg design load for strength; limits: roll and yaw 0.08 deg/N·m, 10 Hz, TLT-37 J 250000 mm4.")
    print(f"shaft: the plain tube is {I_tube:.0f} mm4; with three Ø3.4 tie holes on r 12 and three grooves 5.2 wide from r 12.95 it is {I_sh:.0f} mm4 from tilt_geom's sizes; the review's 31052 is "
          f"{'confirmed' if abs(I_sh / 31052 - 1) < 0.02 else 'not confirmed'} ({100 * (I_sh / 31052 - 1):+.1f} %), so the file's {I_tube:.0f} is the wrong one. This file uses {I_sh:.0f}")
    print(f"camera's centre off the pan axis = W/2 + {STACK:.1f} - XI (inner face {XI0}: {offsets(XI0)[0]:.1f} / {offsets(XI0)[1]:.1f}, as tilt_geom); TLT-07 allows {OFF_MAX[0]:.0f} / {OFF_MAX[1]:.0f}: XI at least "
          f"{tg.CAMERA_W[0] / 2 + STACK - OFF_MAX[0]:.1f} / {tg.CAMERA_W[1] / 2 + STACK - OFF_MAX[1]:.1f}")
    print("ASSUMED: the pulley, belt and cover stay in the 48.1 mm in front of the inner face as in the third pass (belt plane 7 mm in front of it), so the arm's hollow holds the motor, the bearings' stack and the sensor;")
    print(f"ASSUMED: front wall {FRONT:.1f} mm where the motor's face sits (as now); the motor's pocket in the sole is the third pass's ({POCKET_TOP}, sole {POCKET_TOP - UNDER:.1f} thick there; a flat top at {SOLE_TOP} would hit it);")
    print("ASSUMED: motor body a square of 42.3 (corners not chamfered), 0.8 clear behind it; the bearing stack 47.5 deep within x +-19 of the axis; hollow section with wall T all round;")
    print("ASSUMED: the joint pattern is eight M3 6 mm in from the arm's outline (three front, three back, one each side), 5000 N/mm each, pins not credited; the foot's six screws and the tail from the bearings out are tilt_calc.py's;")
    print("ASSUMED: head 1.5 kg, 0.1 m up, unchanged by the disc and the wider arm (a heavier head lowers the frequency); base and pan 0.067 deg/N·m; the sole's yaw about the pan axis is rigid; PETG E 2000 N/mm2.")
    print("\nFIT of the motor (NEMA 17, shaft along the tilt axis), clearance in mm, positive fits; the longest of the four common bodies that fits at each XI:")
    for T in TS:
        print(f"  T {T:.0f}: XI   far corner vs cylinder (body 34 / 38 / 40 / 48)   side   bearing stack   under the pocket 7.5:1 / 6.25:1 (flat top {SOLE_TOP:.0f}: 7.5:1 / 6.25:1)   roof   pulley over sole   longest body that fits")
        for XI in XIS:
            f = {L: fit(XI, T, L) for L in MOTOR_LENS}
            f38 = f[tg.MOTOR_LEN]
            lens = [int(L) for L in MOTOR_LENS if fits(XI, T, L)]
            n1, n2 = tg.SETUPS
            corners = '  '.join('%+6.1f' % f[L]['corner'] for L in MOTOR_LENS)
            print(f"       {XI}   {corners}   {f38['side']:+5.1f}   {f38['stack']:+6.1f}   {f38[n1]['under_pocket']:+5.1f} / {f38[n2]['under_pocket']:+5.1f} "
                  f"({f38[n1]['under_flat']:+5.1f} / {f38[n2]['under_flat']:+5.1f})   {min(f38[n]['roof'] for n in tg.SETUPS):+5.1f}   {min(f38[n]['pulley'] for n in tg.SETUPS):+5.1f}   {max(lens) if lens else 'none'}")
    print("\nSECTION of the arm (area mm2, centroid y, I about x (roll) / about y, Bredt J; TLT-37 needs J >= 250000):")
    for T in TS:
        for XI in XIS:
            A, yc, Ir, Iy, J = arm_section(XI, T)
            print(f"  T {T:.0f} XI {XI}: A {A:.0f}, centroid y {yc:.1f}, I {Ir:.0f} / {Iy:.0f}, J {J:.0f} {'ok' if J >= tg.J_MIN else 'FAIL'}")
    print("\nSTIFFNESS, strength and the pan stage, per XI and T (cons / opt):")
    rows = []
    for T in TS:
        for XI in XIS:
            res = {}
            for opt in (False, True):
                roll, yaw = evaluate(XI, T, opt)
                cr, cy = sum(r for _, r in roll), sum(r for _, r in yaw)
                hz = [rock(cr, o)[0] for o in offsets(XI)]
                st_ = strength(XI, T, opt)
                res[opt] = (deg(cr), deg(cy), hz, st_, roll, yaw)
            off = offsets(XI)
            pan = [(m, w, [n for n, v, lim in pan21(m, o) if v > lim]) for m in (2.0, 2.5) for w, o in zip(tg.CAMERA_W, off)]
            pan_ok = all(not bad for _, _, bad in pan)
            rows.append((XI, T, off, res, pan_ok, pan))
            r0, r1 = res[False], res[True]
            roll, yaw = r0[4], r0[5]
            big = lambda rows_: max(rows_, key=lambda r: r[1])
            br, by_ = big(roll), big(yaw)
            print(f"  T {T:.0f} XI {XI}: roll {r0[0]:.3f} / {r1[0]:.3f}, yaw {r0[1]:.3f} / {r1[1]:.3f}, rocking 125 mm {r0[2][0]:.1f} / {r1[2][0]:.1f} Hz, 150 mm {r0[2][1]:.1f} / {r1[2][1]:.1f} Hz (J {rock(0, off[1])[1]:.3f}); "
                  f"largest share roll: {br[0]} {100 * br[1] / sum(r for _, r in roll):.0f} %, yaw: {by_[0]} {100 * by_[1] / sum(r for _, r in yaw):.0f} %")
            print("       strength cons: " + "; ".join(f"{n} {v:.1f} ({lim:.0f})" for n, v, lim in r0[3]) + "   opt: " + "; ".join(f"{n} {v:.1f}" for n, v, lim in r1[3][:2]) + f"   disc bending {deg(disc(joint_pattern(XI), False)[0]):.3f} / {deg(disc(joint_pattern(XI), True)[0]):.3f} deg/N·m")
    print("\nPAN stage with the camera out (PAN-21 times 3, pan_calc.py's formulas): the largest utilisation over all XI shown is at XI 28 with the 150 mm camera:")
    for m in (2.0, 2.5):
        for w, o in zip(tg.CAMERA_W, offsets(XIS[0])):
            print(f"  {m} kg, {w:.0f} mm camera, {o:.1f} mm off: " + "; ".join(f"{n} {v:.1f} of {lim:.0f}" for n, v, lim in pan21(m, o)))
    print("  pan_calc.py has no motor-torque check against an unbalanced camera: its only torque is the end stop's (42 N·cm x 7.5 x 3), which does not depend on the camera. The vertical pan axis takes no static unbalance;")
    print("  the tilt axis's unbalance (TLT-14, 1.5 N·m) is about the tilt axis, which the camera stays balanced on: it does not move with XI. Acceleration torque of the pan drive is not calculated anywhere in the project.")
    print("  PAN-20's 0.067 deg/N·m does not depend on the load. Pan bearing, tie screw, deck, top plate and yoke screws all pass in every row (utilisation at most about a third); rows list a failing item only if there is one.")

    print("\nSUMMARY, body length 38 (the file's) and 34; pass = conservative figures pass; (opt) = only the optimistic ones do")
    verdict, nearest = {}, {}
    for length in (tg.MOTOR_LEN, 34.0):
        print(f"  motor body {length:.0f} mm:  XI  T | camera off 125/150 (limit 80/92) | fit | roll cons/opt | yaw cons/opt | Hz 150mm cons/opt | worst stress cons (limit) | pan | verdict")
        win, near = [], []
        for XI, T, off, res, pan_ok, pan in rows:
            r0, r1 = res[False], res[True]
            f = fits(XI, T, length)
            offok = off[0] <= OFF_MAX[0] and off[1] <= OFF_MAX[1]
            J = arm_section(XI, T)[4]
            w0 = max(r0[3], key=lambda s: s[1] / s[2])
            sok0, sok1 = all(v <= lim for _, v, lim in r0[3]), all(v <= lim for _, v, lim in r1[3])
            c0 = f and offok and r0[0] <= 0.08 and r0[1] <= 0.08 and r0[2][1] >= 10 and r0[2][0] >= 10 and sok0 and pan_ok and J >= tg.J_MIN
            c1 = f and offok and r1[0] <= 0.08 and r1[1] <= 0.08 and r1[2][1] >= 10 and sok1 and pan_ok and J >= tg.J_MIN
            v = "PASS" if c0 else ("(opt)" if c1 else "no")
            miss = [n for n, bad in (("fit", not f), ("TLT-07 offset", not offok), ("roll", r0[0] > 0.08), ("yaw", r0[1] > 0.08), ("Hz", min(r0[2]) < 10), ("stress", not sok0), ("pan", not pan_ok), ("J", J < tg.J_MIN)) if bad]
            print(f"                 {XI}  {T:.0f} | {off[0]:.1f} / {off[1]:.1f} | {'yes' if f else 'no '} | {r0[0]:.3f} / {r1[0]:.3f} | {r0[1]:.3f} / {r1[1]:.3f} | {r0[2][1]:.1f} / {r1[2][1]:.1f} | {w0[0]} {w0[1]:.1f} ({w0[2]:.0f}) | {'ok' if pan_ok else 'FAIL'} | {v}" + (f"  misses: {', '.join(miss)}" if v != "PASS" else ""))
            if c0:
                win.append((XI, T))
            if f and offok:
                near.append((r0[2][1], XI, T, r0, r1))
        verdict[length] = win
        if not win:
            if near:
                hz, XI, T, r0, r1 = max(near, key=lambda n: n[0])
                roll = evaluate(XI, T, False)[0]
                c_need = 1 / ((2 * math.pi * 10.0) ** 2 * rock(0, offsets(XI)[1])[1]) - C_BASE
                tot = sum(r for _, r in roll)
                nearest[length] = (f"nearest miss, body {length:.0f}: XI {XI}, T {T:.0f}: fits, offset ok, yaw {r0[1]:.3f} ok, stress ok, pan ok, but roll {r0[0]:.3f} cons / {r1[0]:.3f} opt and {r0[2][1]:.1f} / {r1[2][1]:.1f} Hz; "
                                   f"10 Hz needs roll of at most {deg(c_need):.3f} deg/N·m behind the base's 0.067; conservative shares: " + ", ".join(f"{n} {100 * r / tot:.0f} %" for n, r in sorted(roll, key=lambda q: -q[1])[:5]))
                print("  " + nearest[length])
            else:
                nearest[length] = f"body {length:.0f}: no XI fits the motor AND keeps the camera inside TLT-07's offsets"
                print("  " + nearest[length])
        print(f"  motor body {length:.0f}: " + (f"passes everything: {', '.join(f'XI {a} T {b:.0f}' for a, b in win)}" if win else "no combination passes"))
    # the sensitivity of one reference row to each assumption
    XI, T = 32, 3.0
    base = evaluate(XI, T, False)
    c0 = sum(r for _, r in base[0])
    print(f"\nSENSITIVITY at XI {XI}, T {T:.0f} (conservative roll {deg(c0):.3f}, {rock(c0, offsets(XI)[1])[0]:.1f} Hz): the change from each assumption alone")
    out = []
    for name, f in (("KS (M3 stiffness) x0.5", ("KS", 0.5)), ("KB (bearing stiffness) x0.5", ("KB", 0.5)), ("E (PETG) x0.8", ("E", 0.8))):
        old = globals()[f[0]]
        globals()[f[0]] = old * f[1]
        c = sum(r for _, r in evaluate(XI, T, False)[0])
        globals()[f[0]] = old
        out.append((name, c))
    c_opt = sum(r for _, r in evaluate(XI, T, True)[0])
    out += [("all models optimistic (disc, clamp plate's flange, solid top)", c_opt),
            ("head mass 2.0 kg instead of 1.5 (frequency only, roll unchanged)", c0)]
    out.append(("sole disc bending cons -> opt only", c0 - disc(joint_pattern(XI), False)[0] + disc(joint_pattern(XI), True)[0]))
    for name, c in out:
        hz = rock(c, offsets(XI)[1], m_head=2.0)[0] if "head mass" in name else rock(c, offsets(XI)[1])[0]
        print(f"  {name}: roll {deg(c):.3f} ({100 * (c / c0 - 1):+.0f} %), {hz:.1f} Hz")
    for L in nearest:
        print("\n" + nearest[L][0].upper() + nearest[L][1:])
    print("\nFINAL: " + "; ".join(f"body {int(L)} mm: " + (", ".join(f"XI {a} T {b:.0f}" for a, b in w) + " pass" if w else "no combination passes") for L, w in verdict.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
