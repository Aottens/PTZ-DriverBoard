#!/usr/bin/env python3
"""The tilt stage's calculations (specs/modules/tilt.md): stops (TLT-09), holding (TLT-14), sensor mount (TLT-20),
balance range (TLT-22), cable loops (TLT-25, TLT-36), stiffness (TLT-26) and strength (TLT-27). Every input is
written here, with what is assumed. All sizes of the layout come from tilt_geom.py; the detail sizes marked
"build_tilt.py:" are COPIES of constants in mechanica/tilt/build_tilt.py (which needs Fusion and cannot be imported)
and must be kept in step with it by hand.

  python3 mechanica/tilt/tilt_calc.py        (exit 1 when any line is FAIL)

ponytail: hand formulas on idealised sections; holes, notches, the fit of bearings in printed seats and the stiffness of
screwed joints are left out or lumped into a stated factor, so the real stage is softer and its weak spots are where
sections change. A loaded print is the check. Compliances are of pure moments, summed in series.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "base")]
import stiffness as st  # noqa: E402
import tilt_geom as tg  # noqa: E402

ALONG, ACROSS = 20.0, 10.0   # N/mm2 allowed in PETG along its layers and across them (TLT-27; as pan_calc.py)
E = st.E                     # N/mm2, PETG as printed (base/stiffness.py: 2000)
G = E / (2 * (1 + st.NU))
KT = 2.0                     # ASSUMED stress factor on a net section with holes, slots or grooves
KB = 20000.0                 # N/mm: ASSUMED radial stiffness of a 6806-2RS in its printed seat (pan_calc.py has none)
INSERT, M3_PROOF, M3_SHEAR = 400.0, 2900.0, 1700.0   # N: ASSUMED pull-out of a heat-set M3 insert in PETG; M3 8.8 proof (as pan_calc), shear
W = 2.5 * 9.81 * 3           # N: 2.5 kg times 3 (TLT-27)
FAILS = []


def ok(label, v, lim, ge=False):
    good = v >= lim if ge else v <= lim * (1 + 1e-9)
    if not good:
        FAILS.append(label)
    return "ok  " if good else "FAIL"


def sect(parts):
    """parts: [(polygon of (p, q), +1 solid or -1 hole)]. Returns area, centroid p, q and Ip = int (p-pc)^2, Iq = int (q-qc)^2."""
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


rect = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
perim = lambda pts: sum(math.dist(a, b) for a, b in zip(pts, pts[1:] + pts[:1]))
F = tg.figures()
CAM_W = max(tg.CAMERA_W)                                   # 150: the widest camera of A2, the worst for every lever below
T_MID = lambda span: sum(span) / 2
BRG_O, BRG_I = T_MID(tg.BEARING_O), T_MID(tg.BEARING_I)    # 3.5 and 29.0: t of the bearings' middles
SPAN = BRG_I - BRG_O                                       # 25.5
COM_T = tg.UPRIGHT[1] + tg.CAMERA_GAP + CAM_W / 2          # t of a 150 mm camera's centre of mass: 141.6
L_SHELF = tg.CAMERA_GAP + CAM_W / 2                        # 78: from the upright's face to it
COM_Y = tg.y_of(COM_T)                                     # world y of it: -61.6
M_TILT3 = tg.UNBALANCE * 3                                 # N·m: A3's 1.5 N·m times 3
# --- copies of build_tilt.py constants (keep in step) ---
UNDER, HEEL_TOP, STEP_Y, FOOT_HALF = 3.6, 16.9, 17.0, 38.4          # build_tilt.py: UNDER, HEEL_TOP, STEP_Y, FOOT_HALF
FRONT_Y = tg.y_of(tg.COVER[1])                                       # build_tilt.py: FRONT_Y (same expression)
CH_FLOOR = UNDER + 0.8                                               # build_tilt.py: CH_FLOOR
WALL_X = tg.MOTOR_SQ / 2 + 2.4                                       # build_tilt.py: WALL_X
Y_WI = (tg.y_of(tg.WALL_I[1]), tg.y_of(tg.WALL_I[0]))                # build_tilt.py: Y_WI
FINGER_BACK = 0.6                                                    # build_tilt.py: finger starts at STOP_RIM_T[1] + 0.6
BLOCK_SCREW_DEG, M3_CLEAR, INSERT_HOLE = 7.5, 3.4, 4.0               # build_tilt.py: block screws at a +- 7.5; params m3_clear_d, insert_hole_d
UPRIGHT_X_MAX, UPRIGHT_LOW = 56.0, 93.0                              # build_tilt.py: print_tilt_upright outline: x clipped at +-56, floor at 93
SIDE_WALL, WINDOW = 7.0, (12.75, 9.5, 10.0)                         # build_tilt.py: SIDE_WALL; WINDOW = half width in the top, in the bottom, depth of the top cut
SHELF_OUT = lambda w: [(-w, 0), (w, 0), (w, 16.0), (13.5, tg.SHELF_H), (-13.5, tg.SHELF_H), (-w, 16.0)]   # build_tilt.py: print_tilt_shelf; q = 0 is the TOP face
SHELF_IN = lambda w: [(-w + SIDE_WALL, 8.0), (w - SIDE_WALL, 8.0), (w - SIDE_WALL, 14.5), (12.3, tg.SHELF_H - 3), (-12.3, tg.SHELF_H - 3), (-w + SIDE_WALL, 14.5)]
PLATE_SLOT_D, PLATE_ROW_DY, PLATE_SCREW_DX = 6.6, 20.0, 28.0        # build_tilt.py: slot width; plate inserts at PLATE_YC +- 20 and SHELF_MID +- 28
SHELF_MID = sum(tg.SHELF_X) / 2
CROSS_Y, CROSS_X1 = (28.8, 43.0), 23.5                               # build_tilt.py: the cable channel's leg east across the heel
FLOOR_Z, BLOCK_Z0, SIDE_Z0 = (51.6, 54.6), 84.0, 8.2                 # build_tilt.py: floor over the motor; the bearing block's underside; side walls' foot
HEAD_D, CAM_THREAD = 11.0, 2000.0                                    # build_tilt.py: camera screw's button head; N ASSUMED pull-out of a brass 1/4" camera thread
ratio = lambda name: tg.SETUPS[name][0] / 16

print("TLT-09, the stops, at three times the stall torque through the reduction")
for name, (teeth, belt) in tg.SETUPS.items():
    T = tg.MOTOR_STALL * ratio(name) * 3
    rc = (tg.STOP_TAB_R + tg.STOP_RIM_R[1]) / 2                       # contact radius: middle of the finger's reach
    Fs = T * 1000 / rc
    w = 2 * rc * math.sin(math.radians(tg.STOP_TAB_HALF))             # finger's width, tangential
    dr = tg.STOP_RIM_R[1] - tg.STOP_TAB_R                             # and radial depth
    ln = tg.UPRIGHT[0] - (tg.STOP_RIM_T[1] + FINGER_BACK)             # finger's length from the upright's face
    over = (min(tg.UPRIGHT[0], tg.STOP_BLOCK_T[1]) - (tg.STOP_RIM_T[1] + FINGER_BACK)) * (tg.STOP_RIM_R[1] - tg.STOP_TAB_R)
    print(f" {name}: torque {T:.2f} N·m gives {Fs:.0f} N at r {rc:.1f}; finger {w:.1f} wide x {dr:.1f} deep x {ln:.1f} long, from the upright's face")
    sb = Fs * ln / (dr * w * w / 6)
    print(f"  {ok('TLT-09 finger bending ' + name, sb, ACROSS)} finger root, bending with the force at the tip: {sb:.1f} N/mm2 (limit {ACROSS}, ACROSS layers: ASSUMED the upright prints flat, so the finger stands on the build axis;")
    print(f"       with the force at the middle of the contact ({ln / 2:.1f} mm) it is {sb / 2:.1f}); that is the upright's one section that must bend across layers")
    print(f"  {ok('TLT-09 finger shear ' + name, Fs / (w * dr), ALONG)} finger root, shear: {Fs / (w * dr):.1f} N/mm2 on {w * dr:.0f} mm2 (limit {ALONG})")
    print(f"  {ok('TLT-09 contact ' + name, Fs / over, 45.0)} contact pressure finger on block: {Fs / over:.1f} N/mm2 on {over:.0f} mm2 (PETG yields at about 45, as pan_calc.py)")
    pitch = 2 * tg.STOP_PCD_R * math.sin(math.radians(BLOCK_SCREW_DEG))
    arm = (tg.STOP_BLOCK_T[0] + tg.STOP_BLOCK_T[1]) / 2 - tg.STOP_BLOCK_T[0]      # the force acts half way up the block
    half = tg.STOP_PCD_R * math.sin(math.radians(tg.STOP_BLOCK_HALF))
    # the block tips about its loaded lower edge: the far screw is (half + pitch/2) from it
    tip = Fs * arm / (half + pitch / 2)
    print(f"  {ok('TLT-09 block shear ' + name, Fs / 2, M3_SHEAR)} two M3 of a block, shear {Fs / 2:.0f} N each, if the block's friction on the rim is ignored (limit {M3_SHEAR:.0f}, ASSUMED 0.6 x proof)")
    print(f"  {ok('TLT-09 block tip ' + name, tip, INSERT)} the block tips about its loaded edge: far screw {tip:.0f} N in tension, into an insert (pull-out {INSERT:.0f}, ASSUMED); screws {pitch:.1f} mm apart")
print("  every position of TLT-08: the blocks move on the same circle in 15 degree steps, so the loads and sections are the same in all of them")

print("TLT-14, holding the 1.5 N·m of A3")
for name, (teeth, belt) in tg.SETUPS.items():
    c, mesh, fac = F[name]
    print(f"  {ok('TLT-14 ' + name, fac, 1.5, True)} {name}: {tg.MOTOR_STALL} N·m x {teeth / 16:.2f} x {tg.EFFICIENCY} = {tg.MOTOR_STALL * ratio(name) * tg.EFFICIENCY:.2f} N·m against {tg.UNBALANCE}: factor {fac:.2f} (limit 1.5)")
I_T = 2.5 * (150.0 ** 2 + 100.0 ** 2) / 12 * 1e-6
spare = tg.MOTOR_STALL * ratio("6.25:1") * tg.EFFICIENCY - tg.UNBALANCE
print(f"  the spec states no acceleration, so none is tested. For a camera of 2.5 kg, a 150 x 100 mm box (ASSUMED) balanced on the axis: {I_T * 1e3:.2f} g·m2;")
print(f"  what the 6.25:1 set-up has left over, {spare:.2f} N·m at stall, would give {spare / I_T:.0f} rad/s2 (stall torque; a stepper has far less at speed)")

print("TLT-20, what the sensor mount adds to the tilt angle")
fit, h = 0.15, BRG_O - (sum(tg.MAGNET) / 2)    # mm: diametral play of the printed journal in a bearing ring (as pan_calc.py's 0.15); magnet's centre beyond the outer bearing
lean = fit / SPAN                              # rad: the shaft leans at most this between the two rings
off = fit / 2 + lean * h
print(f"  the shaft plays in its two rings: {fit / 2:.3f} sideways and {lean * h:.3f} by leaning ({math.degrees(lean):.2f} degrees) over the {h:.2f} mm to the magnet = {off:.3f} mm {ok('TLT-20 offset', off, 0.3)} (limit 0.3, TLT-19)")


def dipole(ex, gc, tm, tb):
    """Peak error in degrees of the in-plane field angle of a point dipole (diametric magnet) at a lateral offset ex, centre gap gc (mm), tilted tm and a board tilted tb (degrees)."""
    tm, tb, errs = math.radians(tm), math.radians(tb), []
    for k in range(360):
        f = math.radians(k)
        m = (math.cos(f) * math.cos(tm), math.sin(f), -math.cos(f) * math.sin(tm))
        r = (ex, 0.0, -gc)
        r2 = ex * ex + gc * gc
        d = sum(a * b for a, b in zip(m, r))
        b = [(3 * d * r[i] - m[i] * r2) / r2 ** 2.5 for i in range(3)]
        bx, by = b[0] * math.cos(tb) - b[2] * math.sin(tb), b[1]
        errs.append((math.degrees(math.atan2(-by, -bx) - f) + 180 + 360) % 360 - 180)   # the in-plane field of a dipole on its axis points against the moment: turned back
    return (max(errs) - min(errs)) / 2


CHIP = 1.5      # mm: ASSUMED height of the sensor package above the board face (an 8-pin SOP); tilt_geom's own comment says "gap 1.0 mm"
nom = -tg.BOARD_T[1] + tg.MAGNET[0] - CHIP
BT, LSB = 1.0, 360 / 4096          # degrees: ASSUMED board seating tilt; one step of a 12-bit sensor (as pan_calc.py)
win = {n: 360 / 200 * 4 / ratio(n) / 2 for n in tg.SETUPS}
print(f"  gap magnet face to board face {-tg.BOARD_T[1] + tg.MAGNET[0]:.2f} mm, less the package {CHIP} = {nom:.2f} mm at the sensor (the shims move it 0.5 to 3); board tilt {BT} degree ASSUMED")
worst = 0.0
for g in (0.5, nom, 3.0):
    e0, e1 = dipole(0, g + 1.25, 0, 0), dipole(off, g + 1.25, math.degrees(lean), BT)
    worst = max(worst, e1)
    print(f"  gap {g:.2f}: error of the field angle {e1:.2f} degrees with offset, lean and board tilt ({e0:.2f} with none)")
print(f"  {ok('TLT-20 window', worst + LSB, min(win.values()))} worst {worst:.2f} + one step {LSB:.2f} = {worst + LSB:.2f} degrees against the window +-{win['7.5:1']:.2f} (7.5:1) and +-{win['6.25:1']:.2f} (6.25:1), the smaller counts")
print("  a point dipole is a far-field model; a magnet of 6 mm at 1 to 3 mm is not far-field, so this is a size of the effect and the sensor's own offset/gap chart is the check")

print("TLT-22, the camera's centre of mass onto the tilt axis, the corners of A2")
res = 0.0
for hh in (25.0, 60.0):
    for a in (-10.0, 70.0):
        d = min(tg.PLATE_DEPTHS, key=lambda D: abs(D - hh))
        rx = max(tg.SLOT_X[0] - a, a - tg.SLOT_X[1], 0.0)      # the thread must stand at x = a behind the axis (ahead is -x)
        res = max(res, abs(d - hh), rx)
        print(f"  COM {hh:.0f} above the base, {a:+.0f} ahead of the thread: plate top {d} below the axis, slot at {a:+.0f} behind the axis; residual {d - hh:+.0f} high, {rx:.0f} along")
sweep = max(min(abs(D - hh / 2) for D in tg.PLATE_DEPTHS) for hh in range(50, 121))  # hh in half millimetres: heights 25.0 to 60.0
print(f"  {ok('TLT-22 corners', res, 2.0)} worst corner residual {res:.1f} mm (limit 2.0); over every height 25 to 60 the worst is {sweep:.1f} mm (steps of {tg.PLATE_DEPTHS[1] - tg.PLATE_DEPTHS[0]})")
print(f"  slot {tg.SLOT_X[0]} to {tg.SLOT_X[1]} covers the whole range of A2, so the slot leaves no residual along the lens; only the depth steps do")

print("TLT-26, stiffness: degrees per N·m between the pan flange and the camera plate, 150 mm camera")
t_up = tg.UPRIGHT[1] - tg.UPRIGHT[0]
bw = 2 * UPRIGHT_X_MAX                                         # upright's width where the shelf sits
Lu = tg.PLATE_DEPTHS[-1] + tg.PLATE_T + tg.SHELF_H / 2 - tg.CRADLE_BOSS_D / 2   # the plate from the boss's edge down to the shelf's middle at the deepest setting
Jpl = bw * t_up ** 3 / 3 * (1 - 0.63 * t_up / bw)
Dsh = tg.SHAFT_D, tg.BORE_D
Itube = math.pi / 64 * (Dsh[0] ** 4 - Dsh[1] ** 4)
Lsh = tg.PULLEY[1] - BRG_I                                     # the shaft's overhang from the inner bearing to the cradle's face
bh, th, Lh = 2 * FOOT_HALF, HEEL_TOP - UNDER, Y_WI[0] - tg.YOKE_R                  # heel as a beam from the screws' line to the arm
deg = lambda rad_per_Nm: math.degrees(rad_per_Nm)
tor = lambda L, GJ: 1000 * L / GJ
bend = lambda L, I: 1000 * L / (E * I)
brg = 2 * 1000 / (KB * SPAN ** 2)
EA = 6000.0                                                    # N: GT2 6 mm belt, as pan_calc.py (ASSUMED there too)
Jthin = lambda b, t: b * t ** 3 / 3 * (1 - 0.63 * t / b)       # one thin rectangle in torsion


def arm(lid):
    """The arm above the foot in four zones by height (z 8.2 to H): open U of the motor, the floor, the bay (lid counted or not), the solid block.
    Returns compliances in rad per N·m: roll (about x), tilt-axis bending (about y), yaw (torsion about the vertical)."""
    u = [(rect(tg.MOTOR_SQ / 2, Y_WI[1], WALL_X, tg.Y_OUT), 1), (rect(-WALL_X, Y_WI[1], -tg.MOTOR_SQ / 2, tg.Y_OUT), 1), (rect(-WALL_X, Y_WI[0], WALL_X, Y_WI[1]), 1)]
    Ju = 2 * (tg.Y_OUT - Y_WI[1]) * 2.4 ** 3 / 3 + 2 * WALL_X * 8.0 ** 3 / 3              # sides and inner wall: open at the back
    lidr = [(rect(-tg.MOTOR_SQ / 2 - 0.05, tg.Y_OUT - tg.BAY_LID_T, tg.MOTOR_SQ / 2 + 0.05, tg.Y_OUT), 1)]
    dm, wm = tg.Y_OUT - Y_WI[0] - 5.2, 2 * WALL_X - 2.4
    Jc = 4 * (dm * wm) ** 2 / (2 * dm / tg.BAY_LID_T + wm / 8.0 + wm / tg.BAY_LID_T)    # Bredt, the lid as the fourth wall
    a, b = 2 * WALL_X, tg.Y_OUT - Y_WI[0]                                               # the floor and the block: the whole plan, solid
    Js = a * b ** 3 * (1 / 3 - 0.21 * (b / a) * (1 - b ** 4 / (12 * a ** 4)))
    so = sect([(rect(-WALL_X, Y_WI[0], WALL_X, tg.Y_OUT), 1)])
    zs = [(FLOOR_Z[0] - SIDE_Z0, sect(u), Ju), (FLOOR_Z[1] - FLOOR_Z[0], so, Js), (BLOCK_Z0 - FLOOR_Z[1], sect(u + lidr) if lid else sect(u), Jc if lid else Ju), (tg.H - BLOCK_Z0, so, Js)]
    return (sum(bend(L, s[4]) for L, s, _ in zs), sum(bend(L, s[3]) for L, s, _ in zs), sum(tor(L, G * J) for L, _, J in zs))


def shelf(plate):
    """The shelf as two zones along y: the box up to the window, then the window's section (two side walls 7 x 6 with the plate, `plate` of its width) to the camera's centre.
    Returns rad per N·m: roll, yaw (bending sideways), tilt (torsion), and the windowed section's second moment about x and its extreme fibre."""
    full = sect([(SHELF_OUT(40.0), 1), (SHELF_IN(40.0), -1)])
    Ao, Ai = sect([(SHELF_OUT(40.0), 1)])[0], sect([(SHELF_IN(40.0), 1)])[0]
    Pm = (perim(SHELF_OUT(40.0)) + perim(SHELF_IN(40.0))) / 2
    Jbox = 4 * ((Ao + Ai) / 2) ** 2 * ((Ao - Ai) / Pm) / Pm                              # thin-walled closed section (Bredt), mean wall thickness
    L1 = tg.y_of(tg.UPRIGHT[1]) - (tg.PLATE_YC + WINDOW[0])                              # from the upright's face to the window: 59
    L2 = L_SHELF - L1                                                                    # the part of the window under the camera's centre
    w = 40.0
    pc, pw = (sum(tg.PLATE_X) / 2 - SHELF_MID), (tg.PLATE_X[1] - tg.PLATE_X[0]) * plate
    wp = [(rect(w - SIDE_WALL, WINDOW[2], w, 16.0), 1), (rect(-w, WINDOW[2], -w + SIDE_WALL, 16.0), 1)]   # what is left of the sides below the top cut
    if plate:
        wp.append((rect(pc - pw / 2, -tg.PLATE_T, pc + pw / 2, 0.0), 1))
    ws = sect(wp)
    Jw = 2 * Jthin(SIDE_WALL, 16.0 - WINDOW[2]) + (Jthin(pw, tg.PLATE_T) if plate else 0.0)
    return ((bend(L1, full[4]) + bend(L2, ws[4]), bend(L1, full[3]) + bend(L2, ws[3]), tor(L1, G * Jbox) + tor(L2, G * Jw)), full, Jbox, ws, L1, L2, Jw)


def joint():
    """The shelf's screws all in x 28 to 52: sum of d2 over the screws, d from the edge the end face turns about, worst case of every depth and both senses; and the largest d / sum d2."""
    r2 = t2 = 1e18; fr = ft_ = 0.0
    for D in tg.PLATE_DEPTHS:
        scr, top = tg.shelf_screws(D), D + tg.PLATE_T
        for piv, ds in ((top, [abs(v - top) for _, v in scr]), (top + tg.SHELF_H, [abs(top + tg.SHELF_H - v) for _, v in scr])):
            r2, fr = min(r2, sum(x * x for x in ds)), max(fr, max(ds) / sum(x * x for x in ds))
        for piv in tg.SHELF_X:
            ds = [abs(x - piv) for x, _ in scr]
            t2, ft_ = min(t2, sum(x * x for x in ds)), max(ft_, max(ds) / sum(x * x for x in ds))
    return r2, t2, fr, ft_


SCR_A, SCR_K = 40.0, E * 40.0 / (tg.UPRIGHT[1] - tg.UPRIGHT[0])    # ASSUMED: a screw clamps a cone of PETG of 40 mm2 over the upright's thickness: N/mm per screw
J_R2, J_T2, J_FR, J_FT = joint()
arm_o, arm_c = arm(False), arm(True)
sh_h, sh_n, sh_f = shelf(0.5)[0], shelf(0.0)[0], shelf(1.0)[0]
full, Jbox, wsec, L1, L2, Jw = shelf(0.5)[1:]
comp = {"roll (about the lens axis)": [("shelf (box, window at half plate)", sh_h[0]), ("shelf joint (screws x 28-52)", 1000 / (SCR_K * J_R2)), ("upright (plate bending)", bend(Lu, bw * t_up ** 3 / 12)),
                                       ("shaft overhang", bend(Lsh, Itube)), ("two bearings", brg), ("arm (4 zones, open lid)", arm_o[0]), ("heel (beam)", bend(Lh, bh * th ** 3 / 12))],
        "yaw (about the vertical)": [("shelf (bending sideways)", sh_h[1]), ("upright (plate torsion)", tor(Lu, G * Jpl)),
                                     ("shaft overhang", bend(Lsh, Itube)), ("two bearings", brg), ("arm (4 zones, open lid)", arm_o[2])]}
print(f"  shelf: box {full[4]:.0f} (vertical) / {full[3]:.0f} (sideways) mm4, J {Jbox:.0f} mm4 for the first {L1:.1f} mm; window section (sides 7 x 6 and the plate at half width) {wsec[4]:.0f} / {wsec[3]:.0f} mm4, J {Jw:.0f} mm4 for the last {L2:.1f} mm")
print(f"  shelf joint: screws all in x 28 to 52, so the end face turns about its far edge; sum of d2 {J_R2:.0f} (roll) and {J_T2:.0f} mm2 (about y), a screw {SCR_K:.0f} N/mm (ASSUMED: 40 mm2 of PETG cone over {tg.UPRIGHT[1] - tg.UPRIGHT[0]:.0f} mm); the yaw share of that joint (screws in shear) is left out")
pr = lambda ax, rows, lim: print(f"  {ok('TLT-26 ' + ax, deg(sum(r for _, r in rows)), 0.06)} {ax}: {deg(sum(r for _, r in rows)):.3f} degrees per N·m (limit 0.06); " + ", ".join(f"{n} {100 * r / sum(x for _, x in rows):.0f}%" for n, r in rows))
for ax, rows in comp.items():
    pr(ax, rows, 0.06)
print(f"       the arm's bay lid is on four screws and a screwed lid is not proven to carry shear, so the headline counts the arm open there. Closed: roll {deg(arm_c[0]):.4f} (open {deg(arm_o[0]):.4f}), about y {deg(arm_c[1]):.4f} (open {deg(arm_o[1]):.4f}), yaw {deg(arm_c[2]):.4f} (open {deg(arm_o[2]):.4f}) degrees per N·m;")
print(f"       the shelf's roll with the plate carrying nothing / half / all: {deg(sh_n[0]):.4f} / {deg(sh_h[0]):.4f} / {deg(sh_f[0]):.4f}, its torsion {deg(sh_n[2]):.4f} / {deg(sh_h[2]):.4f} / {deg(sh_f[2]):.4f}; the foot's yaw stiffness is left out")
tilt_rows = {}
for name, (teeth, belt) in tg.SETUPS.items():
    r = teeth * 2 / (2 * math.pi)                              # pitch radius of the output pulley, GT2 pitch 2 mm
    c = F[name][0]
    tilt_rows[name] = [("belt, one span", 1000 * (c / EA) / r ** 2), ("shelf (torsion, window)", sh_h[2]), ("shelf joint (screws x 28-52)", 1000 / (SCR_K * J_T2)),
                       ("upright (in-plane shear)", 1000 / (4 * math.pi * G * t_up) * (1 / (tg.CRADLE_BOSS_D / 2) ** 2 - 1 / 70.0 ** 2)),
                       ("arm (4 zones, about y)", arm_o[1])]
    print(f"  pulley r {r:.1f}, belt span {c:.1f} mm, EA {EA:.0f} N; with both spans carrying (preload over half the load) the belt term would halve to {deg(tilt_rows[name][0][1] / 2):.3f}")
    pr("tilt " + name, tilt_rows[name], 0.06)
print("  the pan stage's 0.067 and these add for the whole head; ASSUMED: pure moments in series, bearings 20 N/µm each (pan_calc.py has no figure), no play, no motor stiffness (the tilt term is the belt's)")
# --- natural frequencies, 2 kg ---
m, L, Wd, Ht = 2.0, 150.0, CAM_W, 100.0       # kg; ASSUMED camera: a uniform 150 (lens) x 150 (wide) x 100 (high) box, balanced on the tilt axis
d = COM_T - (BRG_O + BRG_I) / 2               # from the bearings' middle to its centre
inertia = {"roll": m * (Wd ** 2 + Ht ** 2) / 12 + m * d ** 2, "yaw": m * (L ** 2 + Wd ** 2) / 12 + m * d ** 2, "tilt": m * (L ** 2 + Ht ** 2) / 12}
kk = {"roll": 1 / sum(r for _, r in comp["roll (about the lens axis)"]), "yaw": 1 / sum(r for _, r in comp["yaw (about the vertical)"]),
      "tilt": 1 / sum(r for _, r in tilt_rows["6.25:1"])}
for ax in kk:
    print(f"  first mode about {ax}: {inertia[ax] * 1e-6:.4f} kg·m2{f' (parallel axis {d:.0f} mm)' if ax != 'tilt' else ''}, stiffness {kk[ax]:.0f} N·m/rad: {math.sqrt(kk[ax] / (inertia[ax] * 1e-6)) / (2 * math.pi):.1f} Hz clamped at the flange")
print(f"  with the base and pan stage's 0.067 degrees per N·m in series, rocking about the base (J {st.J} kg·m2 as base/stiffness.py): {math.sqrt(1 / (math.radians(0.067) + sum(r for _, r in comp['roll (about the lens axis)'])) / st.J) / (2 * math.pi):.1f} Hz (spec: about 11)")
Msag = 2.5 * 9.81 * d / 1000
print(f"  static roll sag, 2.5 kg at the centre of a 150 mm camera, {d:.0f} mm from the bearings, {Msag:.2f} N·m on every part (an upper bound: the shelf sees only {L_SHELF} mm): "
      f"{Msag * deg(sum(r for _, r in comp['roll (about the lens axis)'])):.2f} degrees")
tw = deg(sum(r for n, r in tilt_rows["6.25:1"] if "belt" not in n)) * tg.UNBALANCE
print(f"  and the cradle (shelf, upright) twists {tw:.3f} degrees between shaft and camera at the 1.5 N·m; the sensor sees the shaft, so that is a load-dependent offset, not a mount error")

print("TLT-27, strength, with 2.5 kg times 3")
print(f"  weight {W:.0f} N at {L_SHELF} mm from the upright's face; the camera's centre is at y {COM_Y:.1f} (pan axis 0); tilt moment {M_TILT3:.1f} N·m")
My = W * (FRONT_Y - COM_Y) / 1000
ft = tg.FOOT_TOP_N - UNDER
cut_x1 = CROSS_X1 if CROSS_Y[0] <= FRONT_Y <= CROSS_Y[1] else tg.CHANNEL[0] / 2     # the channel's leg east crosses the heel's front
fs = sect([(rect(-FOOT_HALF, 0, FOOT_HALF, ft), 1), (rect(-tg.CHANNEL[0] / 2, CH_FLOOR - UNDER, cut_x1, ft), -1)])
sg = My * 1000 * max(fs[2], ft - fs[2]) / fs[4]
print(f"  {ok('TLT-27 foot', sg, ACROSS)} foot at the heel (y {FRONT_Y:.1f}, {ft:.1f} thick, cable channel cut to {CH_FLOOR - UNDER:.1f} from x {-tg.CHANNEL[0] / 2:.2f} to {cut_x1:.1f}): {My:.2f} N·m gives {sg:.1f} N/mm2 ACROSS layers (north face down; limit {ACROSS})")
tt = M_TILT3 * 1000 * (3 + 1.8 * ft / (2 * FOOT_HALF)) / (2 * FOOT_HALF * ft ** 2)
print(f"  {ok('TLT-27 foot torsion', tt, ALONG)} the same section in torsion from the tilt moment: {tt:.1f} N/mm2 along layers (limit {ALONG})")
Mu = W * L_SHELF / 1000
su, where = 0.0, ""
for D in tg.PLATE_DEPTHS:                       # every setting, every row of screws: the upright's section there, its chord less the heads in that row
    for v in {v for _, v in tg.shelf_screws(D)}:
        chord = 2 * min(UPRIGHT_X_MAX, math.sqrt(tg.UPRIGHT_R_MAX ** 2 - v ** 2))
        bnet = chord - 6.2 * sum(1 for _, vv in tg.shelf_screws(D) if vv == v) * 2        # both hands' columns are drilled in the upright
        s = KT * 6 * Mu * 1000 / (bnet * t_up ** 2)
        if s > su:
            su, where = s, f"depth {D}, row {v:.0f}: chord {chord:.1f}, less the heads {bnet:.1f}"
print(f"  {ok('TLT-27 upright', su, ALONG)} upright at the worst screw row ({where}) x {t_up:.0f}: {Mu:.2f} N·m, x{KT} for the holes (ASSUMED) = {su:.1f} N/mm2 along layers (limit {ALONG})")
Fr, Ft = Mu * 1000 * J_FR, M_TILT3 * 1000 * J_FT
print(f"  {ok('TLT-27 shelf inserts', Fr + Ft, INSERT)} shelf, 4 x M3 all in x 28 to 52: the worst screw takes {Fr:.0f} N from the weight's moment (end face turning about its far edge) and {Ft:.0f} N from the tilt moment, added straight = {Fr + Ft:.0f} N,")
print(f"       against an insert's {INSERT:.0f} (ASSUMED) and the screw's {M3_PROOF:.0f}; shear {W / 4:.0f} N each")
Mw = W * (L_SHELF - L1) / 1000                  # at the window's first section, where the moment of the weight is largest
for lab, pf in (("no plate", 0.0), ("plate at half width, headline (ASSUMED)", 0.5), ("plate whole", 1.0)):
    ws = shelf(pf)[3]
    q0, q1 = (-tg.PLATE_T if pf else WINDOW[2]), 16.0
    sw = KT * Mw * 1000 * max(ws[2] - q0, q1 - ws[2]) / ws[4]
    print(f"  {ok('TLT-27 shelf window ' + lab[:8], sw, ALONG) if pf == 0.5 else ('ok  ' if sw <= ALONG else 'FAIL') + ' (info)'} shelf at the window's first section, {lab}: {Mw:.2f} N·m, I {ws[4]:.0f} mm4, x{KT} for the corners (ASSUMED) = {sw:.1f} N/mm2, along layers (ASSUMED printed on its top; limit {ALONG})")
bp = tg.SLOT_X[1] - (SHELF_MID + PLATE_SCREW_DX)   # slot's far end past the plate's far screws
Mp = W * bp / 1000
bnp = tg.PLATE_W - 2 * PLATE_SLOT_D - 2 * INSERT_HOLE
sp = KT * 6 * Mp * 1000 / (bnp * tg.PLATE_T ** 2)
print(f"  {ok('TLT-27 plate', sp, ALONG)} plate at the slots, {bp:.0f} mm out from its screws, net width {bnp:.1f} x {tg.PLATE_T:.0f}: {Mp:.2f} N·m, x{KT} = {sp:.1f} N/mm2 along layers (limit {ALONG}; ASSUMED printed flat)")
Tc, wc = 0.0, ""
for h in (25.0, 60.0):                          # the camera's screw at 90 degrees of tilt: weight along the plate at height h, the camera tipping about the plate's end edge
    for a in (tg.SLOT_X[0], tg.SLOT_X[1]):      # the thread stands at x = a (TLT-22), so the centre of mass is on the axis
        for edge in tg.PLATE_X:
            s = abs(a - edge)
            if W * h / s > Tc:
                Tc, wc = W * h / s, f"COM {h:.0f} above the base, thread at x {a:+.0f}, tipping about the plate's edge at x {edge:+.0f}, {s:.0f} mm away"
print(f"  {ok('TLT-27 camera thread', Tc, CAM_THREAD)} camera screw, 1/4-20 x 3/8 button head, 5 mm into the camera: worst corner ({wc}): {Tc:.0f} N in tension (screw: 20.5 mm2) against {CAM_THREAD:.0f} (brass thread, ASSUMED)")
yh = (math.pi / 4 * HEAD_D ** 2) - 2 * (3.3 * math.sqrt((HEAD_D / 2) ** 2 - 3.3 ** 2) + (HEAD_D / 2) ** 2 * math.asin(3.3 / (HEAD_D / 2)))   # the head's circle outside the slot's 6.6 width
print(f"  {ok('TLT-27 head bearing', Tc / yh, 45.0)} its head bears on the ledge beside the slot: {yh:.0f} mm2, {Tc / yh:.1f} N/mm2 (PETG yields at about 45)")
Ms = W * (COM_T - tg.BEARING_I[1]) / 1000
Zs = Itube / (tg.SHAFT_D / 2)
ss = KT * Ms * 1000 / Zs
print(f"  {ok('TLT-27 shaft', ss, ACROSS)} shaft at the collar: {Ms:.2f} N·m on a tube {tg.SHAFT_D} x {tg.BORE_D}, x{KT} for grooves and tie holes (ASSUMED) = {ss:.1f} N/mm2 ACROSS layers (ASSUMED printed standing; limit {ACROSS})")
Fo = W * (COM_T - BRG_I) / SPAN
Fi = W * (COM_T - BRG_O) / SPAN
Fb = M_TILT3 * 1000 / (min(tg.SETUPS.values())[0] * 2 / (2 * math.pi)) * (39.5 - BRG_O) / SPAN     # belt pull from the tilt moment on the inner bearing (smallest pulley), worst direction
print(f"  {ok('TLT-27 bearing', Fi + Fb, 730)} bearings: outer {Fo:.0f} N, inner {Fi:.0f} N from the weight, plus {Fb:.0f} N of belt pull on the inner one added straight = {Fi + Fb:.0f} N (a fifth of 3650 N is 730)")
Mf = math.hypot(W * abs(COM_Y) / 1000, M_TILT3)
Ff = Mf * 1000 * tg.YOKE_R / (len(tg.YOKE_ANGLES) * tg.YOKE_R ** 2 / 2)
print(f"  {ok('TLT-27 flange screws', Ff, INSERT)} six M3 on r {tg.YOKE_R:.0f}: moment {Mf:.2f} N·m (weight x {abs(COM_Y):.0f} mm and the tilt moment, added as vectors): {Ff:.0f} N in the worst screw, no preload, shear {W / 6:.0f} N each; against {INSERT:.0f} (insert, ASSUMED) and {M3_PROOF:.0f}")

print("TLT-25 and TLT-36, the loops for +-90 degrees")
SLACK = 20.0                                                   # mm: ASSUMED tie-off and lay at the two ends
RUN = tg.UPRIGHT[1] + tg.SHELF_Y_LEN - tg.COVER[1]             # clamp at the shelf's free end to the belt cover's face, if run free the whole way
for lab, dia, rmin, rmax in (("HDMI or power, Ø8, clamp in the middle of the shelf's free end", 8.0, math.hypot(SHELF_MID, tg.PLATE_DEPTHS[0] + tg.PLATE_T + tg.SHELF_H / 2),
                              math.hypot(SHELF_MID, tg.PLATE_DEPTHS[-1] + tg.PLATE_T + tg.SHELF_H / 2)),
                             ("16 wires, Ø6 bundle ASSUMED, clamp in the lens-side inserts", 6.0, math.hypot(tg.SHELF_X[0], tg.PLATE_DEPTHS[0] + tg.PLATE_T + 12.5),
                              math.hypot(tg.SHELF_X[1], tg.PLATE_DEPTHS[-1] + tg.PLATE_T + 12.5))):   # build_tilt.py: the side inserts are 12.5 below the shelf's top
    bend_r = 6 * dia
    print(f"  {lab}: clamp radius {rmin:.0f} to {rmax:.0f} mm; arc over 180 degrees {math.pi * rmin:.0f} to {math.pi * rmax:.0f} mm, plus {SLACK:.0f} slack = {math.pi * rmin + SLACK:.0f} to {math.pi * rmax + SLACK:.0f} mm;")
    print(f"    with the {RUN:.0f} mm straight run to the yoke if it hangs free all the way: {math.pi * rmin + SLACK + RUN:.0f} to {math.pi * rmax + SLACK + RUN:.0f} mm.")
    print(f"    {ok('TLT-25/36 bend ' + lab[:6], bend_r, rmin)} smallest bend radius needed {bend_r:.0f} mm (6 x diameter, ASSUMED) against the loop's {rmin:.0f}")
    print(f"    {ok('TLT-25/36 reach', rmax, tg.CRADLE_R_MAX)} the clamp is inside r {tg.CRADLE_R_MAX}: {rmax:.0f}")
rb, nb, wd = 1.75, 12, 1.0
for lab, t0 in (("from the inner wall's inner face", tg.WALL_I[0]), ("from the outer wall's inner face", tg.WALL_O[1])):
    Lt = tg.PULLEY[1] - t0
    eps = math.sqrt(1 + (rb * math.pi / 2 / Lt) ** 2) - 1
    print(f"  six pairs through the shaft's bore, tied {lab} (t {t0}) to the cradle's face (t {tg.PULLEY[1]}): {Lt:.1f} mm; 90 degrees = {90 / Lt:.1f} degrees per mm; outer wire at r {rb} ({nb} wires of {wd} mm, ASSUMED) stretches {100 * eps:.2f} % {ok('TLT-25 twist ' + lab[5:11], 100 * eps, 2.0)} (limit 2 %, ASSUMED)")
print("  the bay and the bore are not designed to the point of a tie position for the 16 wires; the length above is the free twist length if they are tied at that wall")
print("\nFAIL: " + ", ".join(FAILS) if FAILS else "\nall ok")
sys.exit(1 if FAILS else 0)
