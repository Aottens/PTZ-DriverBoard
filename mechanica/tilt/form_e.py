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
OFF_MAX = (84.0, 97.0)                                # TLT-07, fourth pass: camera 125 / 150 mm wide
# Block model (build_form_e.py, approved 2026-12-03): the belt runs inside the arm, the tilt axis carries one disc of Ø90, the clamp sunk in it.
DTS, XIS_B, MOTORS_B = (12.0, 16.0, 20.0), (26, 28, 30, 32, 34, 36, 38), (24.0, 34.0, 38.0, 40.0)   # 24 = a pancake NEMA 17, torque not checked
GAP, SUNK, JAWS, BRK, CAM = 1.5, 8.0, 6.0, 3.0, 3.0   # arm face to disc; clamp sunk in the disc; jaws proud; bracket beyond them; camera beyond that
CLR, BELT_BACK = 1.5, 1.13                            # ASSUMED: clearance round pulley and belt; the belt's back beyond the pitch line (GT2 1.38 thick, 0.254 pitch line)
PULLEY_W = tg.PULLEY[1] - tg.PULLEY[0]                # 10.9, the big pulley with its flanges
BELT_T = tg.BEARING_I[0] - CLR - PULLEY_W / 2         # the belt plane, in the 18.5 free between the bearings, as far forward as the clearance allows (t, tilt_geom's axis)
D_BELT = tg.WALL_I[1] - BELT_T                        # its depth behind the arm's inner face
FACE_BELT = (39.5 - tg.MOTOR_FACE, 6.5)               # belt plane to the motor's face: cons = now (tilt_geom 39.5 - 26.5); opt ASSUMED 6.5 (a shorter shaft, pulley at the face)
CLAMP_SCREWS = (29.5, 20.5)                           # ASSUMED: four M3 at z +-29.5 (tilt_geom PLATE_SCREW), x +-20.5 (4.5 in from the clamp's 50 mm side)
DISC_R = 45.0                                         # the tilting disc's radius (Ø90); --design reads tilt_geom.DISC_D
INSERT_LEN, FLOOR_MIN, WALL_MIN =5.7, 1.5, 1.6       # ASSUMED: M3 insert length, printed floor under it, least wall
# What --back moves to form F174S (main_back, S1-29); the other modes keep form E's
FORM, BEHIND, PORT, SIDE_END = None, (), None, None   # the form; joint screws behind the rise; the port in the front wall (x0, x1); where the flanks end
AXIS, RIDGE, ROOF = tg.H, tg.RIDGE5, tg.CHANNEL_ROOF5
BRG_F, BRG_R, DISC_SCR = tg.BEARING5_F, tg.BEARING5_R, tg.DISC_SCREWS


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
    if FORM:                 # --back: F174S's own outline, its back rim rounded (tilt_geom.outline6)
        return [(-h, y0), (h, y0)] + [(x, tg.outline6(FORM, x, off)[1]) for x in (h - 2 * h * i / n for i in range(n + 1))]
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


def block_stack(DT):
    return GAP + DT + JAWS + BRK + CAM                # from the arm's inner face to the camera's near side: 29.5 at DT 16


def offsets(XI, DT=None, cam=None):
    """The camera's centre off the pan axis, 125 and 150 mm wide: the third pass's figure moved by the change of XI (the stack of 48.1 mm is kept
    unless DT is given: then the block model's stack; cam: the camera's near side this far in front of the arm's face, whatever the stack)."""
    stack = cam if cam is not None else STACK if DT is None else block_stack(DT)
    return [w / 2 + stack - XI for w in tg.CAMERA_W]


def fit_in(XI, T, DT, length, opt):
    """Fit with the belt inside the arm: the motor's face sits FACE_BELT behind the belt plane, which lies D_BELT behind the inner face. Clearance in mm, positive fits."""
    a = tg.MOTOR_SQ / 2
    f = fit(XI, T, length)
    d_face = D_BELT + FACE_BELT[opt]
    f["d_face"] = d_face
    f["corner"] = (R_BASE - T) - math.hypot(a, XI + d_face + length) - tg.MOTOR_BACK
    f["Lmax"] = math.sqrt((R_BASE - T - tg.MOTOR_BACK) ** 2 - a * a) - XI - d_face      # the longest body that leaves the far corner 0.8 mm from the wall
    f["zone"] = (tg.BEARING_I[0] - tg.BEARING_O[1]) - (PULLEY_W + 2 * CLR)
    f["head"] = {n: (HALF - T) - (t / math.pi + BELT_BACK) - CLR for n, (t, b) in tg.SETUPS.items()}
    f["floor"] = DT - SUNK - (INSERT_LEN + FLOOR_MIN)
    f["rim"] = DISC_R - math.hypot(tg.CLAMP[0] / 2, tg.CLAMP[1] / 2) - WALL_MIN
    return f


def margins(XI, T, DT, length, opt=False):
    f = fit_in(XI, T, DT, length, opt)
    m = [("far corner", f["corner"]), ("beside the motor", f["side"]), ("bearing stack", f["stack"]), ("pulley between bearings", f["zone"]),
         ("disc floor under the clamp", f["floor"]), ("clamp pocket to disc rim", f["rim"])]
    for n in tg.SETUPS:
        m += [(f"{n} pulley in head", f["head"][n]), (f"{n} motor under pocket", f[n]["under_pocket"] - 0.5), (f"{n} roof", f[n]["roof"]), (f"{n} 16T over sole", f[n]["pulley"])]
    return m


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
    pat = [p for p in pat if opt or p not in BEHIND]       # --back, cons: a screw whose strip the rise cuts through gives the sole nothing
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


def evaluate(XI, T, opt, DT=None, XIh=None):
    """Roll and yaw links [(name, rad per N·m)] with their sum; opt = every uncertain model on its optimistic side together. DT: the block model's disc thickness."""
    sx = [tg.YOKE_R * math.sin(math.radians(a)) for a in tg.YOKE_ANGLES]
    cx = [tg.YOKE_R * math.cos(math.radians(a)) for a in tg.YOKE_ANGLES]
    pat = joint_pattern(XI)
    jr, jy, _ = joint_links(pat)
    XIh = XI if XIh is None else XIh       # where the head's structure starts (inlaid disc: 17.5 behind the arm's face)
    A, yc, Ir, Iy, J = arm_section(XI if opt else XIh, T)   # cons: the thinner head section all the way up; opt: the full arm below the ridge
    s_roll = props(arm_poly(XIh), None, T)[2]
    L_all, L_h = tg.H - SOLE_TOP, tg.BOX_Z[1] - SOLE_TOP
    if opt:        # solid from the motor room's ridge up to the axis
        arm_r = [("arm, hollow", bend(L_h, Ir)), ("arm, solid top", bend(tg.H - tg.BOX_Z[1], s_roll))]
        arm_y = [("arm, hollow", tor(L_h, J)), ("arm, solid top", tor(tg.H - tg.BOX_Z[1], solid_J(2 * HALF, R_BASE - XIh)))]
    else:
        arm_r, arm_y = [("arm, hollow", bend(L_all, Ir))], [("arm, hollow", tor(L_all, J))]
    Rc = math.hypot(tg.PLATE_SCREW, tg.PLATE_SCREW)
    cs = [tg.PLATE_SCREW, -tg.PLATE_SCREW, tg.PLATE_SCREW, -tg.PLATE_SCREW]
    dmax, S4 = tg.PLATE_SQ / 2 + tg.PLATE_SCREW, sd2(tg.PLATE_SQ / 2, cs)
    stub = lambda L, t: 1000 * dmax / S4 * L ** 3 / (3 * E * 2 * L * t ** 3 / 12) / dmax
    Lp = Rc - 55.6 / 2 if not opt else tg.PLATE_SCREW - tg.CLAMP[1] / 2   # cons: cantilever from the clamp plate's boss; opt: the rigid clamp covers it to its edge
    clamp = 1000 / (KS * S4) + stub(Lp, tg.PLATE_FLANGE)
    I_sh = shaft_I()[0]
    if DT is not None:    # block model: the disc sits on the shaft's end, 1.5 mm off the arm; the clamp is sunk in it
        rb = 31.0 if opt else 19.0                       # ASSUMED: pivot radius of the six M3 on YOKE_R: opt the Ø62 collar's rim (as the mount boss), cons 19 (screw circle less a seat)
        six = 1000 / (KS * min(sd2(rb, sx), sd2(rb, cx)))
        zs, xs_ = CLAMP_SCREWS
        Sz, Sx = sd2(tg.CLAMP[0] / 2, [zs, -zs, zs, -zs]), sd2(tg.CLAMP[1] / 2, [xs_, -xs_, xs_, -xs_])   # roll lifts a z edge of the clamp, yaw an x edge
        L, t = math.hypot(zs, xs_) - tg.YOKE_R, DT - SUNK     # cons: the floor under the clamp as a cantilever between the screw circle and the clamp's screws; opt: rigid
        flex = lambda S: 0.0 if opt else 1000 * L ** 3 / (3 * E * (2 * L * t ** 3 / 12) * S)
        base = [("two bearings", 2 * 1000 / (KB * SPAN ** 2)), ("shaft overhang", bend(tg.BEARING_I[1] + GAP - BRG_I, I_sh)), ("disc on shaft: six screws", six)]
        tail_r = base + [("disc floor under the clamp", flex(Sz)), ("clamp: four screws", 1000 / (KS * Sz))]
        tail_y = base + [("disc floor under the clamp", flex(Sx)), ("clamp: four screws", 1000 / (KS * Sx))]
        return ([("foot: six screws", 1000 / (KS * sd2(BOSS_D / 2, sx))), ("sole disc bending", disc(pat, opt)[0]), ("sole-to-arm joint", jr)] + arm_r + tail_r,
                [("sole-to-arm joint", jy)] + arm_y + tail_y)
    tail = [("two bearings", 2 * 1000 / (KB * SPAN ** 2)), ("shaft overhang", bend(tg.FACE - BRG_I, I_sh)),
            ("mount: boss, six screws", 1000 / (KS * min(sd2(tg.MOUNT_BOSS_D / 2, sx), sd2(tg.MOUNT_BOSS_D / 2, cx))) + bend(tg.MOUNT[0] - tg.FACE, math.pi / 64 * tg.MOUNT_BOSS_D ** 4)),
            ("mount: plate at the corner screws", stub(Rc - tg.MOUNT_BOSS_D / 2, tg.MOUNT[1] - tg.MOUNT[0])), ("clamp plate: screws and flange", clamp)]
    roll = [("foot: six screws", 1000 / (KS * sd2(BOSS_D / 2, sx))), ("sole disc bending", disc(pat, opt)[0]), ("sole-to-arm joint", jr)] + arm_r + tail
    yaw = [("sole-to-arm joint", jy)] + arm_y + tail
    return roll, yaw


def rock(c_roll, off, m_cam=2.0, m_head=1.5, head_h=0.1):
    """Rocking frequency about the lens axis: base and pan stage in series, J from the real heights (review B5): the camera on the tilt axis,
    BASE_H + RIM_TO_FLANGE + H above the base's underside (226.9 on the base of 174), and off by `off`; the head's 1.5 kg 0.1 m up as in base/stiffness.py (ASSUMED unchanged)."""
    h = (tg.BASE_H + tg.RIM_TO_FLANGE + AXIS) / 1000
    J = m_cam * (h ** 2 + (off / 1000) ** 2) + m_head * head_h ** 2
    return math.sqrt(1 / ((C_BASE + c_roll) * J)) / (2 * math.pi), J


def strength(XI, T, opt, DT=None, cam=None):
    """[(name, N/mm2, limit)]: the sole (2 g, along layers), the arm's root (3 g, across layers, with the file's factor 2 for holes unless opt), the shaft.
    With DT also the pull on the farthest of the disc's six screws and of the clamp's four (N, against the insert's pull-out)."""
    off = offsets(XI, DT, cam)[1]                           # the 150 mm camera, the worst lever; 2.5 kg
    pat = joint_pattern(XI)
    _, _, yc_j = joint_links(pat)
    Mj = W2 * (off + yc_j)                                  # N·mm about the joint's centroid axis
    sole = disc(pat, opt, Mj)[1]
    A, yc, Ir, Iy, J = arm_section(XI, T)
    ymax = max(y for _, y in arm_poly(XI))
    c = max(yc - XI, ymax - yc)
    arm = W3 * (off + yc) * c / Ir * (1 if opt else KT)
    stack = STACK if DT is None else block_stack(DT)
    Ms = W3 * (stack + tg.CAMERA_W[1] / 2) / 1000           # N·m at the bearing's outer face; the lever is the stack plus half the camera (old: CAMERA_T + W/2 - 32.5, the same 48.1)
    shaft = KT * Ms * 1000 / (shaft_I()[0] / (tg.SHAFT_D / 2))
    out = [("sole along layers", sole, ALONG), ("arm root across layers" + ("" if opt else " (x2)"), arm, ACROSS), ("shaft across layers", shaft, ACROSS)]
    if DT is not None:
        sx = [tg.YOKE_R * math.sin(math.radians(a)) for a in tg.YOKE_ANGLES]
        cx = [tg.YOKE_R * math.cos(math.radians(a)) for a in tg.YOKE_ANGLES]
        rb = 31.0 if opt else 19.0
        cs = min((sd2(rb, c), c) for c in (sx, cx))
        out.append(("disc's six screws N", W3 * (stack - GAP + tg.CAMERA_W[1] / 2) * (rb + max(map(abs, cs[1]))) / cs[0], INSERT))
        zs = CLAMP_SCREWS[0]
        out.append(("clamp's four screws N", W3 * (stack - (GAP + DT - SUNK) + tg.CAMERA_W[1] / 2) * (tg.CLAMP[0] / 2 + zs) / sd2(tg.CLAMP[0] / 2, [zs, -zs, zs, -zs]), INSERT))
    return out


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
    assert abs(block_stack(16.0) - 29.5) < 1e-9 and abs(offsets(32.0, 16.0)[0] - 60.0) < 1e-9, "the block model's stack of 29.5 and camera centre 60 mm at XI 32"
    assert abs(D_BELT - 13.95) < 1e-9 and abs(FACE_BELT[0] - 13.0) < 1e-9, "belt plane 13.95 behind the face, 13.0 from the motor's face"
    f = fit_in(32.0, 3.0, 16.0, 38.0, False)
    assert abs(f["corner"]) > 0 and abs(math.hypot(tg.MOTOR_SQ / 2, 32.0 + f["d_face"] + f["Lmax"]) + tg.MOTOR_BACK - (R_BASE - 3.0)) < 1e-9, "Lmax puts the far corner exactly on the wall"
    assert abs(f["head"]["7.5:1"] - (42.0 - 120 / math.pi - BELT_BACK - CLR)) < 1e-9, "the 120T in the head"
    r, y = evaluate(32.0, 3.0, False, 16.0)
    assert min(sum(v for _, v in r), sum(v for _, v in y)) > 0 and sum(v for _, v in evaluate(32.0, 3.0, True, 16.0)[0]) < sum(v for _, v in r), "block tail positive, optimistic below conservative"
    assert abs(row(16.0, 3.0, 32.0)["off"][0] - 60.0) < 1e-9 and abs(row(16.0, 3.0, 12.0, 12.0, 29.5)["off"][0] - 62.5) < 1e-9, "proud at XI 32 and inlaid at F 12: camera centre"
    assert abs(dict(margins_inl(10.0, 3.0, 34.0, "a"))["pocket inside the head"] - (45.0 - 3.0 - 46.5)) < 1e-9, "the pocket is wider than the head"
    print("selftest ok: thin rectangle (I and Bredt), arm outline area, PAN-21 at 60 mm, camera offsets at the third pass's inner face, block model stack and fit")


def main():
    global KS, KB, E
    if "--selftest" in sys.argv:
        return selftest()
    if "--back" in sys.argv:
        return main_back()
    return main_design() if "--design" in sys.argv else main_old() if "--stack48" in sys.argv else main_thick() if "--thicker" in sys.argv else main_new()


def main_old():
    """The first result: the belt in front of the arm, the third pass's 48.1 mm stack (--stack48)."""
    global KS, KB, E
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
        print(f"  T {T:.0f}: XI   far corner vs cylinder (body 34 / 38 / 40 / 48)   side   bearing stack   under the pocket 7.5:1 / 6.5:1 (flat top {SOLE_TOP:.0f}: 7.5:1 / 6.5:1)   roof   pulley over sole   longest body that fits")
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
        print(f"  motor body {length:.0f} mm:  XI  T | camera off 125/150 (limit 84/97) | fit | roll cons/opt | yaw cons/opt | Hz 150mm cons/opt | worst stress cons (limit) | pan | verdict")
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


def row(DT, T, XI, cam=None, XIh=None):
    """Stiffness, strength and the gate for one arm (no motor fit). cam / XIh: the camera's near side and the head structure's start, for the inlaid disc."""
    off, res = offsets(XI, DT, cam), {}
    for opt in (False, True):
        roll, yaw = evaluate(XI, T, opt, DT, XIh)
        cr, cy = sum(r for _, r in roll), sum(r for _, r in yaw)
        res[opt] = (deg(cr), deg(cy), [rock(cr, o)[0] for o in off], strength(XI, T, opt, DT, cam), roll, yaw)
    r0, r1 = res[False], res[True]
    pan_ok = all(v <= lim for m in (2.0, 2.5) for o in off for _, v, lim in pan21(m, o))
    J = arm_section(XI if XIh is None else XIh, T)[4]
    offok = off[0] <= OFF_MAX[0] and off[1] <= OFF_MAX[1]
    sbad = [n for n, v, lim in r0[3] if v > lim]
    miss = [n for n, bad in (("TLT-07 offset", not offok), ("roll opt", r1[0] > 0.08), ("yaw opt", r1[1] > 0.08), ("Hz cons", min(r0[2]) < 8), ("stress: " + ", ".join(sbad), bool(sbad)), ("pan", not pan_ok), ("J", J < tg.J_MIN)) if bad]
    return dict(DT=DT, XI=XI, T=T, off=off, r0=r0, r1=r1, gate=not miss, miss=miss, t10=min(r1[2]) >= 10, pan=pan_ok, J=J)


POCKET_R, D0 = 46.5, 17.5                      # the inlaid disc's round pocket (disc r 45, radial gap 1.5); the head's structure starts this far behind the arm's face (16 disc + 1.5 behind it)
FS = (9, 9.5, 10) + tuple(range(11, 23))


def margins_inl(F, T, L, arr, opt=False):
    """Fit margins (mm, positive fits) of the inlaid disc's arm, front face F, for arrangement arr: a) belt plane between the bearings, motor behind it; b) between the bearings,
    motor in front of it, shaft pointing back; c) big pulley behind the rear bearing, motor in front of it, shaft pointing back."""
    a = tg.MOTOR_SQ / 2
    f = fit(F, T, L)
    front_in = D0 + tg.BEARING_I[1] - tg.BEARING_I[0]                    # the front bearing's inner face, depth from F: 24.5
    rear_in = front_in + (tg.BEARING_I[0] - tg.BEARING_O[1])             # the rear bearing's inner face: 43.0
    plane = {"a": front_in + CLR + PULLEY_W / 2, "b": rear_in - CLR - PULLEY_W / 2, "c": rear_in + (tg.BEARING_O[1] - tg.BEARING_O[0]) + CLR + PULLEY_W / 2}[arr]
    d_face = plane + FACE_BELT[opt] if arr == "a" else plane - FACE_BELT[opt]
    rb_ = 120 / math.pi + BELT_BACK
    back = d_face + L if arr == "a" else d_face
    m = [("far corner at the curved back", (R_BASE - T) - math.hypot(a, F + back) - tg.MOTOR_BACK),
         ("big pulley + belt vs curved back", (R_BASE - T) - math.hypot(rb_, F + plane + PULLEY_W / 2) - CLR),
         ("bearing stack in the head", math.sqrt(R_BASE ** 2 - (tg.COLLAR_D / 2) ** 2) - (F + D0 + (tg.WALL_I[1] - tg.WELL_T) + (PULLEY_W + 2 * CLR if arr == "c" else 0))),
         ("pocket inside the head", HALF - T - POCKET_R), ("beside the motor", f["side"]), ("disc floor under the clamp", DT_FLOOR),
         ("clamp pocket to disc rim", 45.0 - math.hypot(tg.CLAMP[0] / 2, tg.CLAMP[1] / 2) - WALL_MIN)]
    if arr != "a":
        zb = tg.H - math.sqrt(POCKET_R ** 2 - a * a)                         # the pocket's lowest point over the motor's width
        tops = [tg.H - (f[n]["c"] - tg.SLACK) + a for n in tg.SETUPS]
        clear = zb - max(tops) - CLR >= 0                                    # the motor top stays under the pocket: its body may reach the arm's front wall
        m.append(("motor top under the pocket", zb - max(tops) - CLR))
        m.append(("motor body vs front wall" + ("" if clear else " (behind the pocket)"), d_face - L - (T if clear else D0 + T) - tg.MOTOR_BACK))
    for n in tg.SETUPS:
        m += [(f"{n} pulley in head", (HALF - T) - (tg.SETUPS[n][0] / math.pi + BELT_BACK) - CLR), (f"{n} motor under pocket", f[n]["under_pocket"] - 0.5), (f"{n} roof", f[n]["roof"]), (f"{n} 16T over sole", f[n]["pulley"])]
    return m


DT_FLOOR = 16.0 - SUNK - (INSERT_LEN + FLOOR_MIN)
FIXED = ("motor under pocket", "roof", "16T over sole", "disc floor", "clamp pocket")   # set by tilt_geom and the disc, not moved by F: these need 0 mm, the rest 1 mm


def worst(ms):
    """(name, margin, need) of the item with the least slack."""
    return min(((n, v, 0.0 if any(k in n for k in FIXED) else 1.0) for n, v in ms), key=lambda q: q[1] - q[2])


DESIGN_NAMES = ("FORM_XI", "FORM_T", "FORM_HALF", "DISC_T", "DISC_D", "DISC_GAP", "STACK", "MOTOR_LEN")


def main_design():
    """The fourth pass's gate (TLT-41): the design's own sizes from tilt_geom, proud layout; ends with `TLT-41 ok` or `TLT-41 FAIL`, exit code to match."""
    missing = [n for n in DESIGN_NAMES if not hasattr(tg, n)]
    if missing:
        print("TLT-41 --design: tilt_geom.py does not define " + ", ".join(missing) + " (the builder defines them; MOTOR_HOLD is optional)")
        print("TLT-41 FAIL")
        return 1
    XI, T, DT, ML = tg.FORM_XI, tg.FORM_T, tg.DISC_T, tg.MOTOR_LEN
    globals().update(HALF=tg.FORM_HALF, GAP=tg.DISC_GAP, DISC_R=tg.DISC_D / 2)
    globals()["CAM"] = tg.STACK - GAP - DT - JAWS - BRK        # what is left of the stack for the gap between bracket and camera
    bad = []

    def line(name, ok, text):
        print(f"  {'ok  ' if ok else 'FAIL'} {name}: {text}")
        if not ok:
            bad.append(name)

    print(f"TLT-41 --design: XI {XI}, wall {T}, half width {HALF}, disc Ø{tg.DISC_D} x {DT} at {GAP} off the face, stack {tg.STACK}, motor body {ML}. Models as the first form E runs; every assumption there is ASSUMED, nothing is tuned.")
    line("stack", CAM >= 0, f"{GAP} gap + {DT} disc + {JAWS:.0f} jaws + {BRK:.0f} bracket + {CAM:.1f} left for the camera's side (needs >= 0)")
    line("disc in the head", HALF - DISC_R >= 0, f"head r {HALF}, disc r {DISC_R}")
    ms = margins(XI, T, DT, ML)
    for n, v in ms:
        need = worst([(n, v)])[2]
        line("fit: " + n, v >= need, f"{v:+.1f} mm (needs {need:.0f})")
    r = row(DT, T, XI)
    off = r["off"]
    line("TLT-07", off[0] <= OFF_MAX[0] and off[1] <= OFF_MAX[1], f"camera centre {off[0]:.1f} / {off[1]:.1f} mm off the pan axis (limit {OFF_MAX[0]:.0f} / {OFF_MAX[1]:.0f})")
    r0, r1 = r["r0"], r["r1"]
    line("TLT-26 roll", r1[0] <= 0.08, f"{r0[0]:.3f} cons / {r1[0]:.3f} opt deg/N·m (gate: opt <= 0.08)")
    line("TLT-26 yaw", r1[1] <= 0.08, f"{r0[1]:.3f} cons / {r1[1]:.3f} opt deg/N·m (gate: opt <= 0.08)")
    line("TLT-26 rocking", min(r0[2]) >= 8, f"125 mm {r0[2][0]:.1f} Hz, 150 mm {r0[2][1]:.1f} Hz cons (gate >= 8); opt {r1[2][0]:.1f} / {r1[2][1]:.1f}")
    print(f"       10 Hz target (not a gate): conservative {'reached' if min(r0[2]) >= 10 else 'not reached'} ({min(r0[2]):.1f}), optimistic {'reached' if min(r1[2]) >= 10 else 'not reached'} ({min(r1[2]):.1f})")
    for n, v, lim in r0[3]:
        line("TLT-27 " + n, v <= lim, f"{v:.1f} of {lim:.0f} (cons; opt {next(x for x in r1[3] if x[0].split(' (')[0] == n.split(' (')[0])[1]:.1f})")
    line("TLT-37", r["J"] >= tg.J_MIN, f"torsion constant {r['J']:.0f} mm4 (needs {tg.J_MIN:.0f})")
    for m in (2.0, 2.5):
        worst_u = max(((v / lim, n) for n, v, lim in pan21(m, off[1])), key=lambda q: q[0])
        line(f"pan PAN-21 {m} kg at {off[1]:.1f} mm", worst_u[0] <= 1.0, f"largest utilisation {100 * worst_u[0]:.0f} % ({worst_u[1]})")
    hold = getattr(tg, "MOTOR_HOLD", None)
    note = "" if hold is not None else " (MOTOR_HOLD not in tilt_geom: ASSUMED 0.42 N·m)"
    hold = 0.42 if hold is None else hold
    for name, (teeth, belt) in tg.SETUPS.items():
        fac = hold * teeth / 16 * tg.EFFICIENCY / tg.UNBALANCE
        line(f"TLT-14 {name}", fac >= 1.5, f"{hold} N·m x {teeth / 16:.2f} x {tg.EFFICIENCY} = {hold * teeth / 16 * tg.EFFICIENCY:.2f} N·m against {tg.UNBALANCE} N·m: factor {fac:.2f} (needs 1.5){note}")
    print("TLT-41 " + ("FAIL: " + ", ".join(bad) if bad else "ok"))
    return 1 if bad else 0


def main_thick():
    """The owner's thicker arm: the front face F from the pan axis, disc proud or inlaid, T 3, DT 16, motor 34 / 38 / 40 (--thicker)."""
    T, DT, bodies = 3.0, 16.0, (34.0, 38.0, 40.0)
    print("FORM E, the thicker arm: front face F from the pan axis, F 10..22, T 3, DT 16. Same models as the belt-inside run; every figure below is conservative unless marked opt.")
    print("ASSUMED: proud = the belt-inside layout with XI = F. inlaid = the disc (Ø90 x 16) in a round pocket of r 46.5 (1.5 radial gap, 1.5 behind it), its face level with F; the head's structure (front wall, bearing) starts 17.5 behind F,")
    print("  below the pocket the arm has its full depth from F; the camera's near side is 12 in front of F (jaws 6 + bracket 3 + camera 3); shaft joint, bearings, overhang (5 mm) and lever are the proud layout's (29.5 from the wall).")
    print("  Stiffness of the inlaid arm: cons = the head's thinner section (front at F + 17.5) all the way up; opt = the full arm from F below the motor room's ridge, the head's solid top from F + 17.5; the sole joint and strength root are the full arm from F.")
    print("  Inlaid belt layouts: front bearing's inner face 24.5 behind F, rear bearing's inner face 43.0 (25.5 between bearing centres kept); pulley 10.9 wide with 1.5 clear; belt plane to motor face 13.0 (a: motor behind; b, c: motor in front, shaft back).")
    print("  The motor's front end needs the arm's wall T + 0.8 in front of it, or the pocket's floor wall (17.5 + T + 0.8) where its top corner reaches the pocket circle; the far corner 0.8 off the curved wall; the pulley and belt 1.5 off it.")
    print(f"FINDING: the pocket (r {POCKET_R}) is wider than the head the arm has (r {HALF}, wall {T:.0f}): the head would need r {POCKET_R + T + 1:.1f} for a 1 mm margin. Inlaid is calculated as specified (it fails on that) and again with the whole arm widened to r {POCKET_R + T + 1:.1f} (ASSUMED, not asked).")
    print("\nFOOT, from tilt_geom: the sole's six flange screws (M3 x 12 in counterbores from the sole's top, 2.5 mm key) lie on r 25 at 0, 60 .. 300 degrees: two (60 and 120) at y +21.65, two at y 0, two at y -21.65 (north = the arm's side). The cable bay: lid face y 12.4, room behind it to y 28.0, x +-42.6 (BAY_Y, BAY_X).")
    for F in FS:
        north = F <= 21.65 + 3.1
        print(f"  F {F}: arm foot covers {max(0.0, 28.0 - max(F, 12.4)):.1f} of the bay's {28.0 - 12.4:.1f} mm ({'lid face under it too' if F <= 12.4 else 'lid face clear'}); north flange screws (y 21.65, counterbore r 3.1): "
              f"{'fully under the arm' if F <= 21.65 - 3.1 else 'partly under the arm' if north else 'clear'}; south and middle four clear.")
    verdict = {}
    for name, half, cam, XIh_of in (("proud", HALF, None, lambda F: None), ("inlaid, head r 45 as specified", HALF, 12.0, lambda F: F + D0), (f"inlaid, whole arm widened to r {POCKET_R + T + 1:.1f}", POCKET_R + T + 1, 12.0, lambda F: F + D0)):
        old = HALF
        globals()["HALF"] = half
        print(f"\n=== {name} ===")
        print("  F | camera off 125/150 (limit 84/97) | roll cons/opt | yaw cons/opt | Hz cons min / opt min (150 mm: cons/opt) | worst stress cons | pan | J | gate | what misses")
        res = {}
        for F in FS:
            r = row(DT, T, F, cam, XIh_of(F))
            res[F] = r
            r0, r1 = r["r0"], r["r1"]
            w = max(r0[3], key=lambda s: s[1] / s[2])
            print(f"  {F} | {r['off'][0]:.1f} / {r['off'][1]:.1f} | {r0[0]:.3f} / {r1[0]:.3f} | {r0[1]:.3f} / {r1[1]:.3f} | {min(r0[2]):.1f} / {min(r1[2]):.1f} ({r0[2][1]:.1f} / {r1[2][1]:.1f}) | {w[0]} {w[1]:.1f} of {w[2]:.0f} | {'ok' if r['pan'] else 'FAIL'} | {r['J']:.0f} | {'PASS' if r['gate'] else 'no'} | {', '.join(r['miss'])}")
        print("  FIT per body (cons): the arrangement with the most slack, its smallest margin and what limits it (need 1 mm; 0 for items F does not move: motor under the sole's pocket, roof, 16T over the sole, the disc's floor and rim)")
        best = {}
        for F in FS:
            for L in bodies:
                cand = {arr: worst(margins_inl(F, T, L, arr)) for arr in "abc"} if name != "proud" else {"-": worst(margins(F, T, DT, L))}
                arr = max(cand, key=lambda k: cand[k][1] - cand[k][2])
                best[F, L] = (arr, cand[arr], cand)
            print(f"  F {F}: " + "; ".join(f"{int(L)}: " + (f"arrangement {best[F, L][0]} " if name != 'proud' else '') + f"{best[F, L][1][1]:+.1f} ({best[F, L][1][0]})" for L in bodies))
        if name != "proud":
            for L in (34.0,):
                for arr in "abc":
                    print(f"  arrangement {arr} at F 10, body {int(L)}: " + "; ".join(f"{n} {v:+.1f}" for n, v in margins_inl(10, T, L, arr)))
            print("  per arrangement at F 10 (cons / opt): longest body that fits | largest F the pulley and belt clear the curved back | largest F the bearing stack fits | belt plane, motor face depth behind F")
            for arr in "abc":
                out = []
                for opt in (False, True):
                    a = tg.MOTOR_SQ / 2
                    fi = D0 + tg.BEARING_I[1] - tg.BEARING_I[0]
                    ri = fi + tg.BEARING_I[0] - tg.BEARING_O[1]
                    pl = {"a": fi + CLR + PULLEY_W / 2, "b": ri - CLR - PULLEY_W / 2, "c": ri + 7 + CLR + PULLEY_W / 2}[arr]
                    df = pl + FACE_BELT[opt] if arr == "a" else pl - FACE_BELT[opt]
                    Lm = math.sqrt((R_BASE - T - tg.MOTOR_BACK) ** 2 - a * a) - 10 - df if arr == "a" else df - (T + tg.MOTOR_BACK)
                    out.append((Lm, math.sqrt((R_BASE - T - CLR) ** 2 - (120 / math.pi + BELT_BACK) ** 2) - pl - PULLEY_W / 2,
                                math.sqrt(R_BASE ** 2 - (tg.COLLAR_D / 2) ** 2) - D0 - (tg.WALL_I[1] - tg.WELL_T) - (PULLEY_W + 2 * CLR if arr == "c" else 0), pl, df))
                print(f"  {arr}: {out[0][0]:.1f} / {out[1][0]:.1f} | {out[0][1]:.1f} | {out[0][2]:.1f} | {out[0][3]:.2f}, {out[0][4]:.2f} (opt face {out[1][4]:.2f})")
        for L in bodies:
            ok = [F for F in FS if res[F]["gate"] and best[F, L][1][1] >= best[F, L][1][2]]
            fits_only = [F for F in FS if best[F, L][1][1] >= best[F, L][1][2]]
            lim = max((F for F in FS if res[F]["gate"]), key=lambda F: best[F, L][1][1] - best[F, L][1][2])
            b = best[lim, L]
            verdict[name, L] = (f"F {max(ok)} (150 mm camera {res[max(ok)]['off'][1]:.1f} off, 125 mm {res[max(ok)]['off'][0]:.1f}; margin {best[max(ok), L][1][1]:+.1f} {best[max(ok), L][1][0]})" if ok else
                                f"none: of the F where the gate passes the best is F {lim}, {b[1][1]:+.1f} mm (need {b[1][2]:.0f}) on {b[1][0]}" + (f", arrangement {b[0]}" if name != 'proud' else '')
                                + (f"; it would fit at F {', '.join(map(str, fits_only))} but the gate fails there ({'; '.join(res[F]['miss'][0] for F in fits_only[:1])})" if fits_only else ""))
        globals()["HALF"] = old
    print("\nFINAL (smallest camera offset = the largest F that passes; margin >= 1 mm everywhere, gate passes):")
    for name in ("proud", "inlaid, head r 45 as specified", f"inlaid, whole arm widened to r {POCKET_R + T + 1:.1f}"):
        print(f"  {name}: " + "; ".join(f"{int(L)} mm: {verdict[name, L]}" for L in (34.0, 38.0)) + f"; 40 mm: {verdict[name, 40.0]}")
    return 0


def main_new():
    """Form E with the belt inside the arm and the block model's disc on the tilt axis (the default)."""
    global KS, KB, E
    I_sh, _ = shaft_I()
    t120 = {T: HALF - T - 120 / math.pi - BELT_BACK - CLR for T in TS}
    nmax = {T: int(math.pi * (HALF - T - BELT_BACK - CLR)) for T in TS}
    print(f"PULLEY IN THE HEAD: the 120T fits the Ø90 head. Belt back r {120 / math.pi + BELT_BACK:.2f}; head inner r {HALF - TS[0]:.1f} (T 3) / {HALF - TS[1]:.1f} (T 4); with {CLR} clearance the margin is "
          f"{t120[3.0]:+.2f} / {t120[4.0]:+.2f} mm (ASSUMED GT2 belt back {BELT_BACK}). Most teeth that fit: {nmax[3.0]} (T 3) / {nmax[4.0]} (T 4), i.e. {nmax[3.0] / 16:.1f}:1 / {nmax[4.0] / 16:.1f}:1 with the 16T; the 100T has {HALF - 3 - 100 / math.pi - BELT_BACK - CLR:+.1f} / {HALF - 4 - 100 / math.pi - BELT_BACK - CLR:+.1f}.")
    best = max((fit_in(XI, T, 16.0, 38.0, o)["Lmax"], XI, T, o) for XI in XIS_B for T in TS for o in (False, True) if not o)
    print(f"MOTOR DEPTH: the motor's face must sit {FACE_BELT[0]:.1f} (ASSUMED opt {FACE_BELT[1]:.1f}) behind the belt plane, which is {D_BELT:.2f} behind the arm's inner face, so the face is {D_BELT + FACE_BELT[0]:.1f} deep (opt {D_BELT + FACE_BELT[1]:.1f}). "
          f"Longest body that fits per XI is in the FIT table; the best of the grid is {best[0]:.1f} mm (cons) at XI {best[1]} T {best[2]:.0f}, {max(fit_in(XI, T, 16.0, 38.0, True)['Lmax'] for XI in XIS_B for T in TS):.1f} mm in the optimistic model: "
          + ("a 34 mm body fits somewhere in the grid." if best[0] >= 34 else "no 34, 38 or 40 mm body fits anywhere in XI 26 to 38."))
    print("\nFORM E with the belt inside the arm, calculated before its design. Sizes from tilt_geom.py (third pass), block model from build_form_e.py. Camera 2 kg for rocking; 2.5 kg design load for strength.")
    print("Gate (TLT-26 rewritten): roll and yaw <= 0.08 deg/N·m in the optimistic model, rocking >= 8 Hz in the conservative model, both cameras; 10 Hz is only a target (reported in the optimistic model). TLT-37 J >= 250000.")
    print(f"ASSUMED: stack from the arm's inner face to the camera's near side = {GAP} gap + disc DT + {JAWS:.0f} jaws + {BRK:.0f} bracket + {CAM:.0f} camera = {block_stack(16):.1f} at DT 16 (build_form_e.py); camera centre = W/2 + stack - XI; "
          f"the disc is Ø90 (the head's), the clamp 68 x 50 sunk {SUNK:.0f}; hub, mount plate and clamp plate are gone.")
    print(f"ASSUMED: the disc is joined to the shaft's end by the six M3 on r {tg.YOKE_R:.0f} (tilt_geom YOKE_R), the joint plane {GAP} mm off the arm's face, so the shaft overhangs the bearing by {tg.BEARING_I[1] + GAP - BRG_I:.1f} mm (was {tg.FACE - BRG_I:.1f}); "
          "pivot radius cons 19, opt 31 (the Ø62 collar); the clamp's four M3 at z +-29.5, x +-20.5 into the disc's floor; cons: the floor (DT - 8 thick) bends as a cantilever between the screw circle and the clamp's screws, opt: rigid; clamp rigid.")
    print(f"ASSUMED: inside the arm, front to back: front wall with bearing (7), {CLR} clear, big pulley {PULLEY_W:.1f}, {CLR} clear, free space; rear bearing at the back. The belt plane is as far forward as the clearance allows ({D_BELT:.2f} behind the face); "
          "the motor's shaft points forward and its body lies entirely behind the belt plane (the shaft must reach it); the motor's face is on a partition; 16T on the motor shaft, belt GT2.")
    print(f"ASSUMED: M3 insert {INSERT_LEN} long + {FLOOR_MIN} printed floor must fit in the disc's floor DT - {SUNK:.0f}; least wall {WALL_MIN}; arm hollow with wall T all round, joint of eight M3, sole disc, foot, bearings (20000 N/mm) and E 2000 as in the first form E run; head 1.5 kg 0.1 m up; base and pan 0.067 deg/N·m.")
    print(f"shaft I {I_sh:.0f} mm4 (from tilt_geom's sizes, as before).")

    print(f"\nFIT (clearance in mm, positive fits; bodies 24 (pancake) / 34 / 38 / 40; the opt face depth in brackets), per T and XI. Longest body that fits: cons / opt:")
    n1, n2 = tg.SETUPS
    for T in TS:
        print(f"  T {T:.0f}: XI | far corner 24 / 34 / 38 / 40 | longest body cons / opt | beside motor | bearing stack | pulleys between bearings | 120T in head | motor under pocket 7.5:1 / 6.5:1 | roof | 16T over sole")
        for XI in XIS_B:
            f = {L: fit_in(XI, T, 16.0, L, False) for L in MOTORS_B}
            f38, fo = f[38.0], fit_in(XI, T, 16.0, 38.0, True)
            print(f"       {XI} | " + " / ".join(f"{f[L]['corner']:+.1f}" for L in MOTORS_B) + f" | {f38['Lmax']:.1f} / {fo['Lmax']:.1f} | {f38['side']:+.1f} | {f38['stack']:+.1f} | {f38['zone']:+.1f} | {f38['head'][n1]:+.1f} | "
                  f"{f38[n1]['under_pocket']:+.1f} / {f38[n2]['under_pocket']:+.1f} | {min(f38[n]['roof'] for n in tg.SETUPS):+.1f} | {min(f38[n]['pulley'] for n in tg.SETUPS):+.1f}")
    print("  disc: floor under the clamp (DT - 8 against insert + floor " + f"{INSERT_LEN + FLOOR_MIN:.1f}): " + ", ".join(f"DT {int(d)}: {fit_in(32, 3.0, d, 38.0, False)['floor']:+.1f}" for d in DTS)
          + f"; clamp pocket corner to the disc's rim (wall {WALL_MIN}): {fit_in(32, 3.0, 16.0, 38.0, False)['rim']:+.1f}")
    print("\nSECTION of the arm (TLT-37 needs J >= 250000):")
    for T in TS:
        print(f"  T {T:.0f}: " + "; ".join(f"XI {XI} J {arm_section(XI, T)[4]:.0f} {'ok' if arm_section(XI, T)[4] >= tg.J_MIN else 'FAIL'}" for XI in XIS_B))

    def mkrow(DT, T, XI):
        r = row(DT, T, XI)
        r["fm"] = {L: min(margins(XI, T, DT, L), key=lambda q: q[1]) for L in MOTORS_B}
        return r

    rows = [mkrow(DT, T, XI) for DT in DTS for T in TS for XI in XIS_B]

    print("\nSTIFFNESS, strength per DT, T, XI (cons / opt); Hz for the 125 mm and 150 mm camera:")
    for r in rows:
        r0, r1 = r["r0"], r["r1"]
        w = max(r0[3], key=lambda s: s[1] / s[2])
        print(f"  DT {r['DT']:.0f} T {r['T']:.0f} XI {r['XI']}: camera off {r['off'][0]:.1f} / {r['off'][1]:.1f}; roll {r0[0]:.3f} / {r1[0]:.3f}, yaw {r0[1]:.3f} / {r1[1]:.3f}; "
              f"Hz 125: {r0[2][0]:.1f} / {r1[2][0]:.1f}, 150: {r0[2][1]:.1f} / {r1[2][1]:.1f}; worst stress cons {w[0]} {w[1]:.1f} of {w[2]:.0f}")
    r = next(x for x in rows if (x["DT"], x["XI"], x["T"]) == (16.0, 32, 3.0))
    big = lambda rows_: max(rows_, key=lambda q: q[1])
    print(f"  link shares at DT 16, T 3, XI 32 (cons): roll " + ", ".join(f"{n} {100 * v / sum(q for _, q in r['r0'][4]):.0f} %" for n, v in sorted(r['r0'][4], key=lambda q: -q[1])[:4])
          + "; yaw " + ", ".join(f"{n} {100 * v / sum(q for _, q in r['r0'][5]):.0f} %" for n, v in sorted(r['r0'][5], key=lambda q: -q[1])[:4]))
    print(f"  shaft stress at XI 32, DT 16: {r['r0'][3][2][1]:.1f} of {ACROSS:.0f} N/mm2 (lever {block_stack(16) + tg.CAMERA_W[1] / 2:.1f} mm from the face; before {STACK + tg.CAMERA_W[1] / 2:.1f}); pan stage passes in {sum(x['pan'] for x in rows)} of {len(rows)} rows (PAN-21 times 3, pan_calc.py's formulas).")

    print("\nSUMMARY: every row. gate = stiffness, strength, pan, J, offset (not the motor); 10 Hz = optimistic model reaches it at both widths")
    print("  DT  XI  T | off 125/150 (limit 84/97) | roll opt | yaw opt | Hz cons min | Hz opt min | gate | 10 Hz | what misses")
    for r in rows:
        print(f"  {r['DT']:.0f}  {r['XI']}  {r['T']:.0f} | {r['off'][0]:.1f} / {r['off'][1]:.1f} | {r['r1'][0]:.3f} | {r['r1'][1]:.3f} | {min(r['r0'][2]):.1f} | {min(r['r1'][2]):.1f} | {'PASS' if r['gate'] else 'no'} | {'yes' if r['t10'] else 'no'} | {', '.join(r['miss'])}")
    gate_rows = [r for r in rows if r["gate"]]
    print(f"\nFIT of the rows that pass the gate ({len(gate_rows)} of {len(rows)}): smallest fit margin over all items and what limits it, per body (cons face depth; negative = does not fit); DT 16 shown, the other DT differ only in the disc floor (DT 12: -3.2)")
    for r in (x for x in gate_rows if x["DT"] == 16.0):
        print(f"  DT {r['DT']:.0f} XI {r['XI']} T {r['T']:.0f}: longest body {fit_in(r['XI'], r['T'], r['DT'], 38.0, False)['Lmax']:.1f} / {fit_in(r['XI'], r['T'], r['DT'], 38.0, True)['Lmax']:.1f} (cons / opt); " + "; ".join(f"{int(L)}: {m[1]:+.1f} {m[0]}" for L, m in r["fm"].items()))

    real = (34.0, 38.0, 40.0)
    full = [(r, L) for r in gate_rows for L in real if r["fm"][L][1] >= 0]
    full10 = [(r, L) for r, L in full if r["t10"]]
    safe = [(r, L) for r, L in full if r["fm"][L][1] >= 1.0]
    panc = [(r, 24.0) for r in gate_rows if r["fm"][24.0][1] >= 0]
    tag = lambda r, L: f"DT {r['DT']:.0f} XI {r['XI']} T {r['T']:.0f} body {int(L)}"
    rec = min(safe, key=lambda q: (q[0]["off"][1], q[0]["off"][0])) if safe else None

    print("\nOPTIONS for the motor, DT 16 (not in the grid; numbers only): the inner face XI at which each body just fits (far corner 0.8 from the wall), with the stiffness gate at that XI")
    print("  XI below 28 puts the arm's hollow over the cable bay (tilt_geom BAY_Y 12.4 to 28.0) in the sole: NOT checked here")
    for T in TS:
        for L in MOTORS_B:
            for opt in (False, True):
                fo = fit_in(0.0, T, 16.0, L, opt)
                XI = fo["Lmax"] - L                      # Lmax was computed at XI 0: the XI that makes the body just fit
                r = mkrow(16.0, T, XI)
                print(f"  T {T:.0f}, body {int(L)}, {'opt' if opt else 'cons'} face depth {fo['d_face']:.1f}: XI {XI:.1f}, camera off {r['off'][0]:.1f} / {r['off'][1]:.1f} (limit 84 / 97), roll opt {r['r1'][0]:.3f}, yaw opt {r['r1'][1]:.3f}, "
                      f"Hz cons {min(r['r0'][2]):.1f}, gate {'PASS' if r['gate'] else 'no: ' + ', '.join(r['miss'])}")

    # the sensitivity of one reference row to each assumption
    ref =rec[0] if rec else next(x for x in rows if (x["DT"], x["XI"], x["T"]) == (16.0, 32, 3.0))
    XI, T, DT = ref["XI"], ref["T"], ref["DT"]
    c0 = sum(v for _, v in evaluate(XI, T, False, DT)[0])
    print(f"\nSENSITIVITY at DT {DT:.0f}, XI {XI}, T {T:.0f} (conservative roll {deg(c0):.3f}, {rock(c0, offsets(XI, DT)[1])[0]:.1f} Hz at 150 mm): the change from each assumption alone")
    for name, key, k in (("KS (M3 stiffness) x0.5", "KS", 0.5), ("KB (bearing stiffness) x0.5", "KB", 0.5), ("E (PETG) x0.8", "E", 0.8)):
        old = globals()[key]
        globals()[key] = old * k
        c = sum(v for _, v in evaluate(XI, T, False, DT)[0])
        globals()[key] = old
        print(f"  {name}: roll {deg(c):.3f} ({100 * (c / c0 - 1):+.0f} %), {rock(c, offsets(XI, DT)[1])[0]:.1f} Hz")
    co = sum(v for _, v in evaluate(XI, T, True, DT)[0])
    print(f"  all models optimistic: roll {deg(co):.3f} ({100 * (co / c0 - 1):+.0f} %), {rock(co, offsets(XI, DT)[1])[0]:.1f} Hz; head mass 2.0 kg instead of 1.5: {rock(c0, offsets(XI, DT)[1], m_head=2.0)[0]:.1f} Hz (conservative roll)")

    ls = lambda xs: ", ".join(tag(r, L) for r, L in xs) if xs else "none"
    print(f"\nFINAL: gate passes (stiffness, strength, pan, J, offset): {len(gate_rows)} of {len(rows)} rows, with a 34, 38 or 40 mm motor that also fits: {ls(full)}.")
    print(f"  of those also reaching 10 Hz in the optimistic model: {ls(full10)}.")
    print(f"  recommended (smallest camera offset with every fit margin >= 1 mm): " + (f"{tag(*rec)}, camera off {rec[0]['off'][0]:.1f} / {rec[0]['off'][1]:.1f}, margin {rec[0]['fm'][rec[1]][1]:+.1f} ({rec[0]['fm'][rec[1]][0]})." if rec else "none."))
    print(f"  with a 24 mm pancake (torque NOT checked) the gate rows that fit: {ls(panc)}.")
    return 0


# --- the fifth pass: the arm's back is a lid (--back). Layout and joints from tilt_geom's fifth block, as they are to be built ---
G = E / (2 * (1 + st.NU))


def open_arm(XI, T):
    """The arm with its back open: the front wall and the two sides, each a rectangle; the sides end where the lid begins.
    Returns area, centroid y, I for roll, where the sides end, and the Saint-Venant constant of the open section (sum b t^3 / 3)."""
    ys = SIDE_END or math.sqrt(R_BASE ** 2 - HALF ** 2)
    rect = lambda x0, x1, y0, y1, s=1: ([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], s)
    A, _, yc, _, Ir = sect([rect(-HALF, HALF, XI, XI + T), rect(HALF - T, HALF, XI + T, ys), rect(-HALF, T - HALF, XI + T, ys)] + ([rect(*PORT, XI, XI + T, -1)] if PORT else []))
    return A, yc, Ir, ys, (2 * HALF + 2 * (ys - XI - T)) * T ** 3 / 3


def wall_k(t, d, L, k_base=None):
    """N/mm at the top of a wall t x d, L high, pushed in its own plane: bending and shear, the top held square by the head,
    the foot built in (k_base None) or turning on its screws (k_base N·mm/rad)."""
    EI, GA = E * t * d ** 3 / 12, G * t * d / 1.2
    mb = L ** 2 / (2 * EI) / ((1 / k_base if k_base else 0.0) + L / EI)      # the foot's moment per N at the top
    return 1 / (L ** 3 / (3 * EI) - mb * L ** 2 / (2 * EI) + L / GA)


def open_yaw(XI, T, L, pat):
    """N·mm/rad of the open arm over the height L. Not plain Saint-Venant: sole and head hold the walls' ends square (warping restrained), so each side wall
    bends and shears in its own plane, one forward and one back, a = half the width apart; the front wall lies on the axis of that twist and adds nothing
    (ASSUMED: the walls work singly; that they are joined at the corners makes the arm stiffer than this). Each side stands on its own joint screws."""
    _, _, _, ys, jsv = open_arm(XI, T)
    side = [y for x, y in pat if x > 0]
    yc = sum(side) / len(side)
    k = wall_k(T, ys - XI - T, L, KS * sum((y - yc) ** 2 for y in side))
    return 2 * k * (HALF - T / 2) ** 2 + G * jsv / L, k


def lid_seam(L, area, n):
    """rad per N·m added when the lid closes the cell through n screws on each upright seam: the shear flow T / 2A over L, on n screws of KS (ASSUMED: in shear as in tension)."""
    return 1000 * L ** 2 / (2 * area ** 2 * n * KS)


def back_tail(opt, roll):
    """From the bearings to the clamp's seat, on the joints as built: four M3 at (+-30, +-12) from disc to shaft flange, two 1/4" at x -11.8, z +-13.8 from clamp to disc."""
    span = sum(BRG_R) / 2 - sum(BRG_F) / 2
    over = sum(BRG_F) / 2 - tg.FORM_XI + tg.DISC_GAP                       # the front bearing's centre to the disc's back
    cs = [z if roll else x for x, z in DISC_SCR]
    rb = tg.SHAFT_FLANGE[0] / 2 if opt else max(map(abs, cs))              # ASSUMED pivot: opt the flange's rim; cons the far screws themselves (a printed rim that does not bear)
    Sd = sd2(rb, cs)
    reach = abs(DISC_SCR[0][0]) - tg.CLAMP[1] / 2                   # cons: the floor between the clamp's edge and a disc screw as a cantilever, 45 degrees wide; opt rigid
    kf = 3 * E * (2 * reach * tg.FLANGE_MIN ** 3 / 12) / reach ** 3
    cc = [s * tg.CLAMP_SIDE[0] for s in (1, -1)] if roll else [-tg.CLAMP_SIDE[1]] * 2
    Sc = sd2(tg.CLAMP[0 if roll else 1] / 2, cc)                           # the clamp turns on its own edge
    links = [("two bearings, %.1f apart" % span, 2 * 1000 / (KB * span ** 2)), ("shaft overhang", bend(over, shaft_I()[0])), ("disc on the shaft's flange: four screws", 1000 / (KS * Sd)),
             ("disc's floor beside the clamp", 0.0 if opt else 1000 / (kf * Sd)), ("clamp: two screws", 1000 / (KS * Sc))]
    return links, (rb + max(map(abs, cs))) / Sd, (tg.CLAMP[0] / 2 + tg.CLAMP_SIDE[0]) / sd2(tg.CLAMP[0] / 2, [tg.CLAMP_SIDE[0], -tg.CLAMP_SIDE[0]])


def roof_stress(pat, M):
    """N/mm2 in the sole's roof over the cable channel (TLT-40, fifth pass): the strip to the worst joint screw (disc()'s conservative strips) carried by the roof's
    thickness alone over the strip's width, times KT for the channel's corners. ASSUMED: the channel crosses that strip, which is the worst it can do."""
    yc = sum(y for _, y in pat) / len(pat)
    S = sum((y - yc) ** 2 for _, y in pat)
    return KT * max(6 * abs(M * (y - yc) / S) * a / (2 * a * ROOF ** 2) for (x, y) in pat for a in [math.hypot(x, y) - BOSS_D / 2])


def evaluate_back(opt, pat, n_lid=1):
    """Roll and yaw links from the pan flange to the clamp's seat. cons: the lid carries nothing; opt: it closes the cell through its screws, and every other model is on its
    optimistic side. opt with n_lid 0: the optimistic models with the lid carrying nothing (TLT-37 as rewritten): the open arm up to the motor room's ridge, solid above."""
    XI, T = tg.FORM_XI, tg.FORM_T
    sx = [tg.YOKE_R * math.sin(math.radians(a)) for a in tg.YOKE_ANGLES]
    jr, jy, _ = joint_links(pat)
    L_all, L_h = AXIS - SOLE_TOP, RIDGE - SOLE_TOP
    if opt and not n_lid:
        s_roll = props(arm_poly(XI), None, T)[2]
        arm_r = [("arm, back open", bend(L_h, open_arm(XI, T)[2])), ("arm, solid top", bend(AXIS - RIDGE, s_roll))]
        arm_y = [("arm, back open: side walls in bending and shear", 1000 / open_yaw(XI, T, L_h, pat)[0]), ("arm, solid top", tor(AXIS - RIDGE, solid_J(2 * HALF, R_BASE - XI)))]
    elif opt:
        A, yc, Ir, Iy, J = arm_section(XI, T)
        mid = arm_poly(XI, T / 2)
        s_roll = props(arm_poly(XI), None, T)[2]
        arm_r = [("arm, closed by the lid", bend(L_h, Ir)), ("arm, solid top", bend(AXIS - RIDGE, s_roll))]
        arm_y = [("arm, closed by the lid", tor(L_h, J)), ("lid's seams, %d screws each" % n_lid, lid_seam(L_h, sect([(mid, 1)])[0], n_lid)), ("arm, solid top", tor(AXIS - RIDGE, solid_J(2 * HALF, R_BASE - XI)))]
    else:
        arm_r, arm_y = [("arm, back open", bend(L_all, open_arm(XI, T)[2]))], [("arm, back open: side walls in bending and shear", 1000 / open_yaw(XI, T, L_all, pat)[0])]
    roll = [("foot: six screws", 1000 / (KS * sd2(BOSS_D / 2, sx))), ("sole disc bending", disc(pat, opt)[0]), ("sole-to-arm joint", jr)] + arm_r + back_tail(opt, True)[0]
    return roll, [("sole-to-arm joint", jy)] + arm_y + back_tail(opt, False)[0]


def selftest_back():
    L, t, d = 100.0, 3.0, 50.0
    EI, GA = E * t * d ** 3 / 12, G * t * d / 1.2
    assert abs(wall_k(t, d, L) - 1 / (L ** 3 / (12 * EI) + L / GA)) < 1e-6 and abs(wall_k(t, d, L, 1e-3) / (1 / (L ** 3 / (3 * EI) + L / GA)) - 1) < 1e-3, "a wall built in at its foot, and one hinged there"
    A, yc, Ir, ys, _ = open_arm(tg.FORM_XI, tg.FORM_T)
    assert Ir < arm_section(tg.FORM_XI, tg.FORM_T)[2] and tg.FORM_XI < yc < ys, "the open arm is weaker in roll than the closed one"
    c0, c1 = (sum(v for _, v in evaluate_back(o, tg.JOINT5)[1]) for o in (False, True))
    assert c0 > c1 > 0 and abs(back_tail(True, True)[1] * W3 * 104.5 - 64.1) < 0.5 and abs(back_tail(True, True)[2] * W3 * 95.0 - 124.1) < 0.5, "open softer than closed in yaw; the fourth review's 64 N and 124 N"
    print("selftest ok: wall built in and hinged, open arm against closed in roll and yaw, the fourth review's screw forces (B4)")


def main_back():
    """TLT-41 for form F174S (S1-29; it was the fifth pass's form E): the arm open at its back over the lid's height; ends with `TLT-41 ok` or `TLT-41 FAIL`."""
    selftest_back()                                   # on form E's numbers, before they are moved
    f = tg.FORMS6[tg.CAB_FORM]
    XI, T, DT, pat = f["xi"], tg.wall6(f), tg.DISC_T5, tg.JOINT5
    assert (XI, T) == (tg.FORM_XI, tg.FORM_T), "evaluate_back reads the face and the wall from FORM_XI and FORM_T"
    dy, eaves = tg.rear6(f) - tg.PULLEY5[1], tg.bay6(f)[1]
    rise = ((tg.bay6(f)[2], pat[0][0] - tg.JOINT_CB6 / 2 - tg.WALL_MIN6), (XI + T + tg.RISE6[0], XI + T + tg.RISE6[0] + tg.RISE6[1]))   # as --cables
    cuts = lambda q: any(rise[0][0] <= q[0] * k / 50 <= rise[0][1] and rise[1][0] <= q[1] * k / 50 <= rise[1][1] for k in range(51))   # the straight strip from the pan axis to the screw
    globals().update(FORM=f, R_BASE=f["back"], HALF=f["half"], AXIS=f["h"], RIDGE=eaves + tg.MOTOR_SQ / 2 + tg.R3_PASS, SOLE_TOP=f["top"], POCKET_TOP=f["top"] - tg.FOOT6["sock"],
                     ROOF=f["top"] - tg.CH6_TOP, BRG_F=tg.BEARING5_F, BRG_R=tuple(round(v + dy, 2) for v in tg.BEARING5_R), DISC_SCR=[(x, z) for x, z, *_ in tg.disc_screws6()],
                     BEHIND=tuple(q for q in pat if cuts(q)), PORT=tg.PORT6[0], SIDE_END=math.sqrt((f["back"] - f["rb"]) ** 2 - (f["half"] - f["rb"]) ** 2))
    off = [w / 2 + tg.STACK5 - XI for w in tg.CAMERA_W]
    L_all, bad = AXIS - SOLE_TOP, []

    def line(name, ok, text):
        print(f"  {'ok  ' if ok else 'FAIL'} {name}: {text}")
        if not ok:
            bad.append(name)

    print(f"TLT-41 --back: form {tg.CAB_FORM} (face {XI}, wall {T}, half width {HALF}, back r {R_BASE} with its rim rounded {f['rb']:.0f}, axis {AXIS}, sole's top {SOLE_TOP}), the back a lid from the sole's top to the head; "
          f"disc {DT} with the clamp on its face, stack {tg.STACK5}; bearings {BRG_F} and {BRG_R}.")
    print(f"  conservative (cons): the lid carries nothing. Roll: plane bending of the front wall and the two flanks; the front wall without the port's width (x {PORT[0]} .. {PORT[1]}) over its whole height, the flanks to where the rim's rounding starts (y {SIDE_END:.1f}),")
    print(f"    the fillet of {f['fil']:.0f} at the foot not counted. Yaw: NOT Saint-Venant; warping is held at the sole and at the head, so the two flanks bend and shear in their own planes, {2 * HALF - T:.0f} mm apart, over the {L_all:.1f} mm from the sole to the tilt axis")
    print(f"    (ASSUMED: all of it hollow), each on its four joint screws; the front wall adds nothing; plus the open section's own {open_arm(XI, T)[4]:.0f} mm4.")
    print(f"  optimistic (opt): the lid closes the cell (Bredt on the rounded outline) through one M3 low on each upright seam (ASSUMED KS in shear, its hook carrying the top edge), solid above the motor room's ridge at z {RIDGE:.1f}")
    print("    (ASSUMED: the 120T's room behind the bearings' block is not taken off); the front wall whole.")
    print(f"  joints as laid out: sole to arm JOINT5 {sorted(set(y for _, y in pat))} at x +-38; disc four M3 at (+-{abs(DISC_SCR[0][0]):.1f}, +-{abs(DISC_SCR[0][1]):.1f}); clamp two 1/4\" at x -{tg.CLAMP_SIDE[1]}. ASSUMED: every screw {KS:.0f} N/mm, the 1/4\" ones too;")
    print(f"  the disc pivots on the flange's rim (opt) or on its own far screws (cons); the floor beside the clamp is a 5 mm cantilever (cons) or rigid (opt). The sole: radial strips from the boss to the joint screws, {POCKET_TOP - UNDER:.1f} thick")
    print(f"    (under the arm's foot, cons) or {SOLE_TOP - UNDER:.1f} (opt), no pocket; cons: the screws at {', '.join(str(q) for q in BEHIND)} give the sole nothing, the rise (x {rise[0][0]:.2f} .. {rise[0][1]:.2f}, y {rise[1][0]:.1f} .. {rise[1][1]:.1f}) cuts their strips; opt knows nothing of the rise.")
    print("    E, bearings and base as --design. ASSUMED: the head weighs form E's 1.5 kg at 0.1 m (rock()), though F174S is larger: a heavier head lowers the frequency.")
    res = {}
    for opt in (False, True):
        roll, yaw = evaluate_back(opt, pat)
        res[opt] = (roll, yaw, sum(v for _, v in roll), sum(v for _, v in yaw))
        for name, links in (("roll", roll), ("yaw", yaw)):
            print(f"  {'opt ' if opt else 'cons'} {name} {deg(sum(v for _, v in links)):.3f} deg/N·m: " + ", ".join(f"{n} {deg(v):.4f}" for n, v in links))
    (r0, y0, cr0, cy0), (r1, y1, cr1, cy1) = res[False], res[True]
    hz0, hz1 = [rock(cr0, o)[0] for o in off], [rock(cr1, o)[0] for o in off]
    line("TLT-07", off[0] <= OFF_MAX[0] and off[1] <= OFF_MAX[1], f"camera centre {off[0]:.1f} / {off[1]:.1f} mm off the pan axis (limit {OFF_MAX[0]:.0f} / {OFF_MAX[1]:.0f})")
    line("TLT-26 roll", deg(cr1) <= 0.08, f"{deg(cr0):.3f} cons / {deg(cr1):.3f} opt deg/N·m (gate: opt <= 0.08)")
    line("TLT-26 yaw", deg(cy1) <= 0.08, f"{deg(cy0):.3f} cons / {deg(cy1):.3f} opt deg/N·m (gate: opt <= 0.08)")
    line("TLT-26 rocking", min(hz0) >= 8, f"125 mm {hz0[0]:.1f} Hz, 150 mm {hz0[1]:.1f} Hz cons (gate >= 8); opt {hz1[0]:.1f} / {hz1[1]:.1f}")
    print(f"       TLT-26's 10 Hz target (not a gate): conservative {'reached' if min(hz0) >= 10 else 'not reached'} ({min(hz0):.1f}), optimistic {'reached' if min(hz1) >= 10 else 'not reached'} ({min(hz1):.1f})")
    rn, yn = (deg(sum(x for _, x in links)) for links in evaluate_back(True, pat, 0))
    line("TLT-37 (rewritten): TLT-26's gate with the lid carrying nothing", rn <= 0.08 and yn <= 0.08 and min(hz0) >= 8,
         f"optimistic models, arm open to the motor room's ridge at z {RIDGE:.1f} and solid above: roll {rn:.3f}, yaw {yn:.3f} (<= 0.08); rocking {min(hz0):.1f} Hz cons (>= 8)")
    (px0, px1), (pz0, pz1) = tg.PORT6
    for name, size, closes in (("the arm's back", f"a tombstone {2 * tg.LID6['open']:.0f} wide from the sole's top to the head", "the lid, hooked under the head, two M3 low; it carries nothing in the conservative figures"),
                               ("port in the arm's face", f"{px1 - px0:.1f} x {pz1 - pz0:.1f} at x {px0} .. {px1}, z {pz0} .. {pz1}", "nothing: the camera's cables leave by it; taken off the front wall in the conservative roll"),
                               ("rise through the sole into the east bay", f"{rise[0][1] - rise[0][0]:.2f} x {tg.RISE6[1]:.0f}", f"nothing: under the bay, inside the arm; in the conservative sole it takes the strips of {len(BEHIND)} screws"),
                               ("front bearing's seat in the arm's face", "Ø42", "the bearing itself, behind the disc"),
                               ("window in the east rail", f"{tg.WINDOW6[0]:.0f} x {tg.WINDOW6[1][1] - tg.WINDOW6[1][0]:.0f}", "nothing: inside the arm, in a rail the calculation does not count")):
        print(f"       opening: {name}, {size}; closed by: {closes}")
    line("TLT-40 roof over the cable channel", roof_stress(pat, W2 * (off[1] + joint_links(pat)[2])) <= ALONG,
         f"{roof_stress(pat, W2 * (off[1] + joint_links(pat)[2])):.1f} N/mm2 in a roof of {ROOF:.1f} mm, along layers, at twice 2.5 kg with a factor {KT:.0f} for the corners (limit {ALONG:.0f}: margin {ALONG / roof_stress(pat, W2 * (off[1] + joint_links(pat)[2])):.1f})")
    # TLT-27, at three times 2.5 kg, the 150 mm camera
    _, _, yc_j = joint_links(pat)
    for opt in (False, True):
        tag = "opt" if opt else "cons"
        sole = disc(pat, opt, W2 * (off[1] + yc_j))[1]
        if opt:
            A, yc, Ir, _, _ = arm_section(XI, T)
            far = max(y for _, y in arm_poly(XI))
        else:
            A, yc, Ir, far, _ = open_arm(XI, T)
        arm = W3 * (off[1] + yc) * max(yc - XI, far - yc) / Ir * (1 if opt else KT)
        _, fd, fc = back_tail(opt, True)
        rows = [("sole along layers", sole, ALONG), ("arm root across layers" + ("" if opt else " (x2)"), arm, ACROSS),
                ("disc's four screws N", W3 * (tg.STACK5 - tg.DISC_GAP + tg.CAMERA_W[1] / 2) * fd, INSERT), ("clamp's two screws N", W3 * (tg.STACK5 - tg.DISC_GAP - DT + tg.CLAMP_SUNK5 + tg.CAMERA_W[1] / 2) * fc, INSERT)]
        if not opt:
            rows.insert(2, ("shaft across layers", KT * W3 * (tg.STACK5 + tg.CAMERA_W[1] / 2) / (shaft_I()[0] / (tg.SHAFT_D / 2)), ACROSS))
        for n, v, lim in rows:
            line(f"TLT-27 {tag} {n}", v <= lim, f"{v:.1f} of {lim:.0f}" + (" (ASSUMED limit: an M3 insert's pull-out, for square nuts and for a 1/4\" head on a 5 mm floor)" if n.endswith("N") and not opt else ""))
    kt, k = open_yaw(XI, T, L_all, pat)
    print(f"  note the open arm equals a torsion constant of {kt * L_all / G:.0f} mm4 over the {L_all:.0f} mm to the axis (each side wall {k:.0f} N/mm); Saint-Venant alone {open_arm(XI, T)[4]:.0f}; with the lid counted, Bredt {arm_section(XI, T)[4]:.0f}")
    for m in (2.0, 2.5):
        worst_u = max(((v / lim, n) for n, v, lim in pan21(m, off[1])), key=lambda q: q[0])
        line(f"pan PAN-21 {m} kg at {off[1]:.1f} mm", worst_u[0] <= 1.0, f"largest utilisation {100 * worst_u[0]:.0f} % ({worst_u[1]})")
    print("TLT-41 " + ("FAIL: " + ", ".join(bad) if bad else "ok"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
