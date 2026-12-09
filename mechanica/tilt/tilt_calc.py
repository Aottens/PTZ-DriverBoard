#!/usr/bin/env python3
"""The tilt stage's calculations (specs/modules/tilt.md).

  python3 mechanica/tilt/tilt_calc.py           form F174S, the head being built: the stop (TLT-09) and the sensor's
                                                stack of tolerances (TLT-19, TLT-20); exit 1 when a line is FAIL (S1-34)
  python3 mechanica/tilt/tilt_calc.py --pass2   the SECOND PASS, an old head (stop blocks at r 51.75, foot 13.4): kept
                                                for its record only, it is not the head being built

F174S's stiffness (TLT-26, TLT-37) is `form_e.py --back` (S1-29); its other sizes are `tilt_geom.py`'s group modes.

The second pass: stops (TLT-09), holding (TLT-14), sensor mount
(TLT-20), balance range (TLT-22), stiffness and frequency (TLT-26), the box's torsion (TLT-37) and the foot's strength
(TLT-27). Every input is written here, with what is assumed. Sizes come from tilt_geom.py; the few that live only in
build_tilt.py (which needs Fusion) are copies marked "build_tilt.py:" and must be kept in step by hand.

ponytail: hand formulas on idealised sections, in series, pure moments. Holes, slots and fits are left out or lumped into
a stated factor, screwed joints are springs of an ASSUMED stiffness, so the real head is softer where sections change
and its weak spots are the joints. A loaded print is the check. The bracket the owner hangs in the clamp is aluminium
of unknown stiffness and is taken as rigid here.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "base")]
import stiffness as st  # noqa: E402
import tilt_geom as tg  # noqa: E402

ALONG, ACROSS = 20.0, 10.0   # N/mm2 allowed in PETG along its layers and across them (as pan_calc.py)
E = st.E                     # N/mm2, PETG as printed (base/stiffness.py)
G = E / (2 * (1 + st.NU))
KT = 2.0                     # ASSUMED stress factor on a net section with holes or corners
KB = 20000.0                 # N/mm: ASSUMED radial stiffness of a 6806-2RS in its printed seat (pan_calc.py has none)
KS = 5000.0                  # N/mm: ASSUMED axial stiffness of one M3 in PETG with its insert, clamp stack and slip included
INSERT, M3_SHEAR = 400.0, 1700.0   # N: ASSUMED pull-out of a heat-set M3 insert in PETG; M3 shear (0.6 x the 2900 N proof of pan_calc.py)
G0 = 9.81
FAILS = []
f = tg.figures()


CONTACT = 45.0               # N/mm2: PETG yields at about this in compression (as pan_calc.py)
# --- F174S's sensor stack (TLT-19, TLT-20): every input that is not tilt_geom.py's ---
JOURNAL_PLAY = 0.15          # mm diametral: the printed journal in a 6806's bore (pan_calc.py's 0.15, ASSUMED)
SPIGOT_RUNOUT = 0.10         # mm: the magnet's pocket off the journal's axis, one print (ASSUMED printer error; the fit print shows it)
POST_FIT = tg.POST_FIT6      # mm a side: the bridge's collars on its two posts (S1-34: 0.05, was build_tilt.py's post_fit 0.15)
POST_PLACE = 0.10            # mm: the posts off the bearing seat's axis, one print with the bearings' block (ASSUMED)
BOARD_FIT = tg.BOARD_FIT6    # mm a side: the board in the bridge's slot (S1-34: 0.05; build_tilt.py:518 had 0.2, and 0.5 east from the header S1-35 took away: S1-36 builds BOARD_FIT6)
CHIP_ON_BOARD = 0.15         # mm: the chip's centre off the board's centre: module cut and chip placement (ASSUMED; the owner measures, tilt-fit-test.md)
AS5600_R = 0.25              # mm: AS5600 datasheet v1-06 p. 33: "The maximum allowed displacement of the rotational axis of the reference magnet from the center of the package is 0.25 mm" (a Ø6 magnet)


def f174s():
    """TLT-09, TLT-19, TLT-20 for form F174S, line by line, with their inputs. Returns the exit code."""
    fails = []

    def line(name, m, text):
        tag = "    " if m is None else "ok  " if m >= -1e-9 else "FAIL"
        print("  %s %s: %s%s" % (tag, name, "" if m is None else "%+.2f; " % m, text))
        if m is not None and m < -1e-9:
            fails.append(name)

    fo = tg.FORMS6[tg.CAB_FORM]
    dy = tg.rear6(fo) - tg.PULLEY5[1]                                    # the fifth pass's y to F174S's (as --sensor)
    print("FORM %s (the head being built). tilt_geom.py --form6, --cables, --sensor, --drive, --mount, --details hold its sizes; form_e.py --back its stiffness (TLT-26, TLT-37)" % tg.CAB_FORM)

    (g0, g1), gd, fa, ga = tg.STOP4
    ratio_max = max(t for t, _ in tg.SETUPS.values()) / 16
    T = 3 * tg.MOTOR_HOLD * ratio_max
    rc = (g0 + g1) / 2
    F = T * 1000 / rc
    wide, deep = 2 * math.radians(fa) * rc, g1 - g0 - 1.0                # the finger: its arc at mid radius, and 0.5 short of each groove wall
    reach = tg.DISC_GAP + gd - 0.5                                       # from the disc's back to 0.5 short of the groove's floor
    in_groove = gd - 0.5
    lever = tg.DISC_GAP + in_groove / 2                                  # the force at the middle of what stands in the groove
    print("TLT-09, the stop: a finger on the disc's back (STOP4) in a groove in the arm's face at r %.1f .. %.1f, %.1f deep, its ends filled by loose fillers (build_tilt.py stop_fit 0.2 a side)" % (g0, g1, gd))
    print("  inputs: 3 x %.2f N·m (MOTOR_HOLD, %s) x %.2f (%s, the larger ratio) = %.2f N·m at r %.1f: %.0f N. Finger %.1f wide (2 x %.0f degrees at r %.1f) x %.1f radial x %.1f long, %.1f of it in the groove; the force %.2f from its root"
          % (tg.MOTOR_HOLD, tg.MOTOR6["part"], ratio_max, max(tg.SETUPS, key=lambda n: tg.SETUPS[n][0]), T, rc, F, wide, fa, rc, deep, reach, in_groove, lever))
    sb = F * lever / (deep * wide ** 2 / 6)
    line("TLT-09 finger root, bending across layers", ACROSS - sb, "%.1f N/mm2 of %.0f (the disc prints flat, the finger stands on the build axis); with the force at the tip (%.1f) %.1f" % (sb, ACROSS, reach, F * reach / (deep * wide ** 2 / 6)))
    ss = F / (deep * wide)
    line("TLT-09 finger root, shear", ACROSS - ss, "%.1f N/mm2 on %.0f mm2, of %.0f (across layers taken, the lower)" % (ss, deep * wide, ACROSS))
    sc = F / (deep * in_groove)
    line("TLT-09 finger on the filler, contact", CONTACT - sc, "%.1f N/mm2 on %.1f x %.1f, of %.0f (PETG's yield, as pan_calc.py)" % (sc, deep, in_groove, CONTACT))
    fill = (g1 - g0 - 2 * 0.2) * gd
    line("TLT-09 fillers on the groove's end, contact", CONTACT - F / fill, "%.1f N/mm2: the chain of fillers carries the force round the arc to the groove's end over %.1f x %.1f" % (F / fill, g1 - g0 - 0.4, gd))
    line("TLT-09 every position of TLT-08 (information)", None, "the fillers set the travel in 15 degree steps; finger, groove and fillers keep their sections in every one, and the second print's finger (position L) is the same: the lines above hold for all. The chain presses %.1f N/mm on the groove's outer wall (%.1f N/mm2 over %.0f deep)"
         % (F / rc, F / rc / gd, gd))
    if abs(T - 9.45) > 0.01:
        line("TLT-09 the torque (information)", None, "the spec's 9.45 N·m is 3 x 0.42 x 7.5, the 38 mm motor; the 17HS15-1504S1 holds 0.45 (S1-32), so %.2f is used" % T)

    print("TLT-19, TLT-20, the magnet against the chip: what puts the magnet's axis off the package's centre (y in F174S's frame)")
    yf, yr = sum(tg.BEARING5_F) / 2, sum(tg.BEARING5_R) / 2 + dy
    span, ym = yr - yf, tg.MAGNET5 + dy - tg.MAGNET_H / 2
    lean = JOURNAL_PLAY / span
    stack = [("the journal in the rear ring", JOURNAL_PLAY / 2, "%.2f diametral (ASSUMED, pan_calc.py)" % JOURNAL_PLAY),
             ("the shaft leaning in both rings", lean * (ym - yr), "%.2f over %.1f between the rings (y %.1f, %.1f), times %.2f to the magnet's middle (y %.2f)" % (JOURNAL_PLAY, span, yf, yr, ym - yr, ym)),
             ("the magnet in its pocket", (tg.POCKET_D - tg.MAGNET_D) / 2, "Ø%.1f in Ø%.1f" % (tg.MAGNET_D, tg.POCKET_D)),
             ("the pocket off the journal's axis", SPIGOT_RUNOUT, "one print, ASSUMED"),
             ("the posts off the bearing seats' axis", POST_PLACE, "one print with the block, ASSUMED"),
             ("the bridge's collars on the posts", POST_FIT, "a side, POST_FIT6 (S1-34; was 0.15)"),
             ("the board in the bridge's slot", BOARD_FIT, "a side, BOARD_FIT6 (S1-34; was 0.2 and 0.5 east)"),
             ("the chip on the board", CHIP_ON_BOARD, "cut and placement, ASSUMED until measured")]
    for n, v, why in stack:
        print("    %.3f  %s: %s" % (v, n, why))
    worst, rss = sum(v for _, v, _ in stack), math.sqrt(sum(v * v for _, v, _ in stack))
    lim = min(AS5600_R, 0.3)
    line("TLT-19, TLT-20 the magnet off the chip's centre, root sum of squares", lim - rss, "%.3f mm (each cause independent and at its limit); all at once %.2f. Limit %.2f: the AS5600's %.2f (datasheet v1-06 p. 33) under TLT-19's 0.3"
         % (rss, worst, lim, AS5600_R, ))
    magnet_side = math.sqrt(sum(v * v for _, v, _ in stack[:4]))
    board_side = math.sqrt(sum(v * v for _, v, _ in stack[4:]))
    line("where it comes from (information)", None, "the magnet's side %.3f, the board's side %.3f: the board, on three fits in series (posts, collars, slot) and its own chip, is the larger" % (magnet_side, board_side))
    win = {n: 360 / 200 * 4 / (t / 16) / 2 for n, (t, _) in tg.SETUPS.items()}
    line("TLT-20 the window (information)", None, "the motor's electrical cycle is found after a restart within +-%s degrees (ENC-06). The datasheet gives no angle error against displacement: inside %.2f its stated accuracy applies, outside it no figure does. "
         "The offset is fixed while the head is assembled, so its error repeats with the angle and a table measured on the head (a firmware knob) takes it out until the bridge is taken off"
         % (" / ".join("%.2f at %s" % (w, n) for n, w in win.items()), AS5600_R))
    print("RESULT: %d FAIL%s" % (len(fails), ": " + "; ".join(fails) if fails else ""))
    print("TLT-41: F174S's TLT-26 and TLT-37 are form_e.py --back's (S1-29); --pass2 is an old head and is not the check")
    return 1 if fails else 0


if "--pass2" not in sys.argv:
    sys.exit(f174s())
print("SECOND PASS: AN OLD HEAD (stop blocks at r 51.75, a foot 13.4 thick, a camera 61 mm off the pan axis). Kept for its record; F174S is this file without --pass2")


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
circ = lambda x, y, d: [(x + d / 2 * math.cos(a * math.pi / 6), y + d / 2 * math.sin(a * math.pi / 6)) for a in range(12)]
Jthin = lambda b, t: b * t ** 3 / 3 * (1 - 0.63 * t / b)           # one thin rectangle in torsion
deg = math.degrees
bend = lambda L, I: 1000 * L / (E * I)                              # rad per N·m of a beam of length L mm
tor = lambda L, J: 1000 * L / (G * J)


def bredt(pts, ts):
    """Torsion constant of one closed cell: mid-line polygon pts (closed, in order) and the wall thickness of each edge."""
    ls = [math.dist(a, b) / t for (a, b), t in zip(zip(pts, pts[1:] + pts[:1]), ts)]
    return 4 * sect([(pts, 1)])[0] ** 2 / sum(ls)


def sd2(rb, cs):
    """Sum of d2 of screws at coordinates cs about the edge a rigid end turns about, rb away from the centre: the worse of the two senses."""
    return min(sum((rb + c) ** 2 for c in cs), sum((rb - c) ** 2 for c in cs))


# --- sizes: tilt_geom.py unless marked ---
BH, BW, BB, BE = tg.BOX_HALF, tg.BOX_WALL, tg.BOX_BACK, tg.BOX_EAST   # the box runs from x -BH (west wall outside) to +BE (east wall outside, wider: the wire lane)
Y_F = (tg.y_of(tg.WALL_I[1]), tg.y_of(tg.WALL_I[0]))                # 49.5 .. 57.5 (build_tilt.py: Y_F, same expression)
Y_M, Y_CB, CHX, CHE = tg.y_of(tg.MOTOR_FACE), tg.ARM_BACK - BB, BH - BW, BE - BW   # the motor's face 55.5; the room's back 94.3; the room's half width 21.65
UNDER, FOOT_R, BOSS_D, Y_OPEN = 3.6, 38.4, 62.8, 78.0              # build_tilt.py: UNDER, FOOT_R, BOSS_D, and the cut that leaves the arm open below z 8.2 behind y 78
MOUNT_HALF, CLAMP_PLATE_D = (46.0, 36.0), 55.6                      # build_tilt.py: the mount's plate 92 x 72; the clamp plate's boss (param clamp_plate_d)
TUNNEL_D = 4.0                                                      # build_tilt.py: key holes of 4 mm
BRG_O, BRG_I = sum(tg.BEARING_O) / 2, sum(tg.BEARING_I) / 2         # 3.5 and 29.0
SPAN = BRG_I - BRG_O                                                # 25.5
CAM_W = max(tg.CAMERA_W)                                            # 150: the widest camera, the worst for every lever
COM_T = tg.CAMERA_T + CAM_W / 2                                     # t of its centre of mass: 153.6 (bracket ASSUMED in tilt_geom)
COM_Y = tg.y_of(COM_T)                                              # -71.6, TLT-07 allows 72
ratio = lambda name: tg.SETUPS[name][0] / 16
W2, W3 = 2.5 * G0 * 2, 2.5 * G0 * 3                                 # N: 2.5 kg with a handling factor of 2 (foot, as asked) and the 3 of TLT-27 (the rest)

print("TLT-09, the stops, at three times the stall torque through the reduction")
for name in tg.SETUPS:
    T = tg.MOTOR_STALL * ratio(name) * 3
    rc = (tg.STOP_TAB_R + tg.STOP_RIM_R[1]) / 2                       # contact radius: middle of the finger's reach
    Fs = T * 1000 / rc
    w = 2 * rc * math.sin(math.radians(tg.STOP_TAB_HALF))             # finger's width, tangential, in the direction of the force
    dr = tg.STOP_RIM_R[1] - tg.STOP_TAB_R
    t_back = tg.STOP_RIM_T[1] + tg.STOP_TAB_GAP                       # build_tilt.py: the finger runs from here to the mount's face
    ln = tg.MOUNT[0] - t_back
    over = (min(tg.MOUNT[0], tg.STOP_BLOCK_T[1]) - t_back) * dr
    print(f" {name}: torque {T:.2f} N·m gives {Fs:.0f} N at r {rc:.2f}; finger {w:.1f} wide x {dr:.1f} deep x {ln:.1f} long")
    sb = Fs * ln / (dr * w * w / 6)
    print(f"  {ok('TLT-09 finger bending ' + name, sb, ACROSS)} finger root, bending with the force at the tip: {sb:.1f} N/mm2 (limit {ACROSS}, ACROSS layers: ASSUMED the mount prints flat, so the finger stands on the build axis); with the force at the middle of the contact ({ln / 2:.1f} mm): {sb / 2:.1f}")
    print(f"  {ok('TLT-09 finger shear ' + name, Fs / (w * dr), ALONG)} finger root, shear: {Fs / (w * dr):.1f} N/mm2 on {w * dr:.0f} mm2 (limit {ALONG})")
    print(f"  {ok('TLT-09 contact ' + name, Fs / over, 45.0)} contact pressure finger on block: {Fs / over:.1f} N/mm2 on {over:.0f} mm2 (PETG yields at about 45, as pan_calc.py)")
    pitch = 2 * tg.STOP_PCD_R * math.sin(math.radians(7.5))         # build_tilt.py: a block's two screws at +- 7.5 degrees
    half = tg.STOP_PCD_R * math.sin(math.radians(tg.STOP_BLOCK_HALF))
    tip = Fs * (tg.STOP_BLOCK_T[1] - tg.STOP_BLOCK_T[0]) / 2 / (half + pitch / 2)
    print(f"  {ok('TLT-09 block shear ' + name, Fs / 2, M3_SHEAR)} two M3 of a block, shear {Fs / 2:.0f} N each, block's friction on the rim ignored (limit {M3_SHEAR:.0f}, ASSUMED)")
    print(f"  {ok('TLT-09 block tip ' + name, tip, INSERT)} the block tips about its loaded edge: far screw {tip:.0f} N in tension (insert pull-out {INSERT:.0f}, ASSUMED); screws {pitch:.1f} mm apart")
print("  every position of TLT-08: the blocks move on the same circle in 15 degree steps, so the loads and sections are the same in all of them")

print("TLT-14, holding the 1.5 N·m of A3")
for name, (teeth, belt) in tg.SETUPS.items():
    fac = f[name][2]
    print(f"  {ok('TLT-14 ' + name, fac, 1.5, True)} {name}: {tg.MOTOR_STALL} N·m x {ratio(name):.2f} x {tg.EFFICIENCY} = {tg.MOTOR_STALL * ratio(name) * tg.EFFICIENCY:.2f} N·m against {tg.UNBALANCE}: factor {fac:.2f} (limit 1.5)")
print("  the spec states no acceleration, so none is tested")

print("TLT-20, what the sensor mount adds to the tilt angle")
fit, h = 0.15, BRG_O - sum(tg.MAGNET) / 2      # mm: diametral play of the printed journal in a bearing ring (as pan_calc.py's 0.15); magnet's centre beyond the outer bearing
lean = fit / SPAN
off = fit / 2 + lean * h
print(f"  the shaft plays in its two rings: {fit / 2:.3f} sideways and {lean * h:.3f} by leaning ({math.degrees(lean):.2f} degrees) over {h:.2f} mm to the magnet = {off:.3f} mm {ok('TLT-20 offset', off, 0.3)} (limit 0.3, TLT-19)")


def dipole(ex, gc, tm, tb):
    """Peak error in degrees of the in-plane field angle of a point dipole (diametric magnet), lateral offset ex, centre gap gc (mm), magnet tilted tm, board tilted tb (degrees)."""
    tm, tb, errs = math.radians(tm), math.radians(tb), []
    for k in range(360):
        a = math.radians(k)
        m = (math.cos(a) * math.cos(tm), math.sin(a), -math.cos(a) * math.sin(tm))
        r = (ex, 0.0, -gc)
        r2 = ex * ex + gc * gc
        d = sum(p * q for p, q in zip(m, r))
        b = [(3 * d * r[i] - m[i] * r2) / r2 ** 2.5 for i in range(3)]
        bx, by = b[0] * math.cos(tb) - b[2] * math.sin(tb), b[1]
        errs.append((math.degrees(math.atan2(-by, -bx) - a) + 180 + 360) % 360 - 180)   # the in-plane field of a dipole on its axis points against the moment: turned back
    return (max(errs) - min(errs)) / 2


g0 = tg.MAGNET[0] - tg.BOARD_T[1] - tg.CHIP_H     # gap with no shim under the board: 0.5
BT, LSB = 1.0, 360 / 4096                          # degrees: ASSUMED board seating tilt; one step of a 12-bit sensor (as pan_calc.py)
win = {n: 360 / 200 * 4 / ratio(n) / 2 for n in tg.SETUPS}
print(f"  gap {g0:.2f} mm with no shim, {tg.SHIM} per shim under the board up to {g0 + 5 * tg.SHIM:.1f}; board tilt {BT} degree ASSUMED")
worst = 0.0
for k in range(6):
    g = g0 + k * tg.SHIM
    e1 = dipole(off, g + (tg.MAGNET[1] - tg.MAGNET[0]) / 2, math.degrees(lean), BT)
    worst = max(worst, e1)
    print(f"  gap {g:.2f}: error of the field angle {e1:.2f} degrees with offset, lean and board tilt ({dipole(0, g + 1.25, 0, 0):.2f} with none)")
print(f"  {ok('TLT-20 window', worst + LSB, min(win.values()))} worst {worst:.2f} + one step {LSB:.2f} = {worst + LSB:.2f} degrees against the window +-{win['7.5:1']:.2f} (7.5:1) and +-{win['6.5:1']:.2f} (6.5:1), the smaller counts; the shims are the knob: the error at the larger gaps is lower")
print("  a point dipole is a far-field model; a magnet of 6 mm at 0.5 to 3 mm is not far-field, so this is a size of the effect and the sensor's own offset/gap chart is the check")

print("TLT-22 and TLT-07, the camera's centre of mass")
print("  the printed plate and its slot are gone (O1): the camera's place on the tilt axis now comes from the clamp, the bracket and the camera's own screw, whose")
print("  travel is the owner's (A9). What the three together must give (TLT-21): thread from 10 mm ahead of the axis to 70 behind, base 25 to 60 below it; not calculable from this file")
print(f"  {ok('TLT-07 COM 125', f['com_off_pan'][0], tg.COM_MAX[0])} centre of mass of a camera 125 mm wide: {f['com_off_pan'][0]:.1f} mm off the pan axis (limit {tg.COM_MAX[0]:.0f}; bracket ASSUMED in tilt_geom)")
print(f"  {ok('TLT-07 COM 150', f['com_off_pan'][1], tg.COM_MAX[1])} centre of mass of a camera 150 mm wide: {f['com_off_pan'][1]:.1f} mm off the pan axis (limit {tg.COM_MAX[1]:.0f})")
print(f"  {ok('TLT-07 arm', f['corner_r'], tg.ARM_R_MAX)} arm's back corner {f['corner_r']:.1f} mm from the pan axis (limit {tg.ARM_R_MAX:.0f})")

print("TLT-37, the box's torsion constant: tilt_geom.box_j() against an estimate made here from the wall mid-lines")
xw, xe = -BH + BW / 2, BE - BW / 2                  # mid-lines of the side walls (the east wall stands further out: the wire lane)
yb = tg.ARM_BACK - BB / 2                         # mid-line of the back wall
cell = lambda front_t, y0: [(xw, yb), (xe, yb), (xe, y0 + front_t / 2), (xw, y0 + front_t / 2)]   # a plain box: y0 is the front wall's outer face
J_plain = lambda front_t: bredt(cell(front_t, Y_F[0]), [BB, BW, front_t, BW])
xh, yh = tg.HOOD_HALF + tg.HOOD_WALL / 2, tg.y_of(sum(tg.HOOD_T) / 2)
yf = Y_F[0] + (Y_M - Y_F[0]) / 2                  # front wall at the motor: 6.0 thick, mid-line
hood_t = tg.HOOD_T[1] - tg.HOOD_T[0]              # the hood's front wall as printed: 2.5, where box_j() uses the 2.8 of its sides
J_hood = bredt([(xw, yb), (xe, yb), (xe, yf), (xh, yf), (xh, yh), (-xh, yh), (-xh, yf), (xw, yf)], [BB, BW, 6.0, tg.HOOD_WALL, hood_t, tg.HOOD_WALL, 6.0, BW])
mine = {"above the motor": J_plain(tg.WALL_I[1] - tg.WALL_I[0]), "at the motor's shaft": J_hood}
BJ = tg.box_j()
for k in BJ:
    d = 100 * (mine[k] - BJ[k]) / BJ[k]
    print(f"  {k}: box_j() {BJ[k]:.0f}, this file {mine[k]:.0f} mm4, difference {d:+.1f} %{'  <-- more than 10 %' if abs(d) > 10 else ''}; limit {tg.J_MIN:.0f}, the smaller of the two counts: {ok('TLT-37 J ' + k, min(BJ[k], mine[k]), tg.J_MIN, True)}")
J_motor_plain = J_plain(Y_M - Y_F[0])             # the box over the motor's room above the slit and hood: front wall 6.0
c1, c2 = tg.closed()
print(f"  closed over {100 * c2:.0f} % of {tg.BEARING_SEAT_Z - tg.BOX_Z[0]:.0f} mm with every slot and tunnel counted (limit {100 * tg.CLOSED_MIN:.0f} %, TLT-41) {ok('TLT-37 closed', c2, tg.CLOSED_MIN, True)}; {100 * c1:.0f} % if the slots are not counted; lids do not count. Hood walls stand in the bay block: both J are lower bounds")
print(f"  walls: sides {BW:.1f}, back {BB:.1f}, front 8.0 (6.0 at the motor's face, from the code); a box of {BH + BE:.1f} x {tg.ARM_BACK - Y_F[0]:.1f} outside, x {-BH:.2f} to {BE:.2f} (box_j() takes it as 2 x {BH:.2f} wide, the narrower)")

print("TLT-26, stiffness: degrees per N·m from the pan flange to the clamp's seat, printed parts, shaft and bearings; limit 0.08 in roll and in yaw")
# --- sections, (x, y) in the arm and (x, z) in the block ---
outer = rect(-BH, Y_F[0], BE, tg.ARM_BACK)
slit = (rect(-tg.SLIT_W / 2, Y_F[0], tg.SLIT_W / 2, Y_M), -1)
secs = {"open": sect([(rect(-BH, Y_F[0], BE, Y_OPEN), 1), (rect(-CHX, Y_M, CHE, Y_OPEN), -1)]),
        "motor": sect([(outer, 1), (rect(-CHX, Y_M, CHE, Y_CB), -1), slit]), "motor_above": sect([(outer, 1), (rect(-CHX, Y_M, CHE, Y_CB), -1)]),
        "hollow": sect([(outer, 1), (rect(-CHX, Y_F[1], CHE, Y_CB), -1)]), "solid": sect([(outer, 1)])}
J_open = Jthin(BH + BE, Y_M - Y_F[0]) + 2 * Jthin(Y_OPEN - Y_M, BW)  # front wall and two sides: a U, open behind and below; warping restraint by the block below is not counted
a_, b_ = BH + BE, tg.ARM_BACK - Y_F[0]
J_solid = a_ * b_ ** 3 * (1 / 3 - 0.21 * (b_ / a_) * (1 - b_ ** 4 / (12 * a_ ** 4)))   # a solid rectangle of the box's real width
z_slit = tg.OPENINGS[1][2]                       # the slit reaches up to here (33.2); above it the front wall is whole
zones = [("arm, open lower zone", tg.BOX_Z[0] - UNDER, "open", J_open), ("arm, motor zone (slit)", z_slit - tg.BOX_Z[0], "motor", min(BJ["at the motor's shaft"], mine["at the motor's shaft"])),
         ("arm, motor zone (above slit)", tg.MOTOR_ROOF - z_slit, "motor_above", J_motor_plain), ("arm, hollow box", tg.BOX_Z[1] - tg.MOTOR_ROOF, "hollow", min(BJ["above the motor"], mine["above the motor"])),
         ("bearing block, solid", tg.H - tg.BOX_Z[1], "solid", J_solid)]
arm = [(n, bend(L, secs[s][4]), bend(L, secs[s][3]), tor(L, J)) for n, L, s, J in zones]   # (name, roll about x, bending about y, yaw torsion)
# --- the bay block, a beam along y from the north screw line to the arm: (x, z) sections ---
by1, by2 = tg.BAY_Y[1], tg.BAY_Y[2]
y_scr = tg.YOKE_R * math.sin(math.radians(60))                      # 21.65: the north screws
blk = rect(-tg.BLOCK_HALF, UNDER, tg.BLOCK_HALF, tg.BLOCK_TOP)
ring = sect([(blk, 1), (rect(-tg.BAY_X, tg.BAY_Z[0], tg.BAY_X, tg.BAY_Z[1]), -1), (rect(-tg.CHANNEL_N[0] / 2, UNDER, tg.CHANNEL_N[0] / 2, tg.BAY_Z[0]), -1)])   # the bay's room (lid not counted) and the cut through its floor
keys = [(s * tg.MOTOR_SCREW_X, z) for s in (1, -1) for z in (10.0, 14.5)]   # ASSUMED: four key tunnels, in the band z 8 to 16.5 where build_tilt.py cuts the keys' slot
duct = (rect(tg.BOX_HALF, 9.0, tg.BOX_HALF + tg.DUCT[0], 23.0), -1)  # build_tilt.py: DUCT_X, DUCT_Z: the duct's tunnel through the east of the block
web = sect([(blk, 1), duct] + [(circ(x, z, TUNNEL_D), -1) for x, z in keys])
webs = sect([(rect(9.5, UNDER, tg.BLOCK_HALF, tg.BLOCK_TOP), 1), (rect(-tg.BLOCK_HALF, UNDER, -9.5, tg.BLOCK_TOP), 1)] + [(circ(x, z, TUNNEL_D), -1) for x, z in keys])
L_bay, L_web = by2 - y_scr, Y_F[0] - by2
bayblk = (bend(L_bay, ring[4]) + bend(L_web, web[4]), bend(L_bay, ring[3]) + bend(L_web, web[3]))                    # roll (about x, I of z), yaw (about z, I of x)
bayblk_alt = (bend(L_bay, ring[4]) + bend(L_web, webs[4]), bend(L_bay, ring[3]) + bend(L_web, webs[3]))
print(f"  bay block from the north screws: {L_bay:.2f} mm of the bay (ring {ring[4]:.0f} / {ring[3]:.0f} mm4, lid not counted, floor cut through) then {L_web:.1f} mm to the arm (section {web[4]:.0f} / {web[3]:.0f} mm4)")
print(f"  the builder's webs either side of a 19 mm passage are NOT in the code (it cuts only the duct's tunnel and the keys' slot there): that section would be {webs[4]:.0f} / {webs[3]:.0f} mm4, {deg(bayblk_alt[0]):.4f} roll, {deg(bayblk_alt[1]):.4f} yaw")
# --- joints and the rest ---
sx = [tg.YOKE_R * math.sin(math.radians(a)) for a in tg.YOKE_ANGLES]    # the six screws' coordinates, as sin and as cos
cx = [tg.YOKE_R * math.cos(math.radians(a)) for a in tg.YOKE_ANGLES]
jx, jy = [p[0] for p in tg.JOINT], [p[1] for p in tg.JOINT]            # the eight M3 x 20 that join sole and arm (tilt_geom.JOINT); the two printed pins are not credited
jxc, jyc = sum(jx) / len(jx), sum(jy) / len(jy)
joint = (1000 / (KS * sum((y - jyc) ** 2 for y in jy)), 1000 / (KS * sum((x - jxc) ** 2 + (y - jyc) ** 2 for x, y in zip(jx, jy))))   # (roll, yaw) ASSUMED: a pure moment about the pattern's centroid, each screw a spring of KS along its load (tension in roll, shear in yaw)
foot = 1000 / (KS * sd2(BOSS_D / 2, sx))                               # the foot's six screws, the end turning about the boss's edge
mount6 = 1000 / (KS * min(sd2(tg.MOUNT_BOSS_D / 2, sx), sd2(tg.MOUNT_BOSS_D / 2, cx)))
cs = [tg.PLATE_SCREW, -tg.PLATE_SCREW, tg.PLATE_SCREW, -tg.PLATE_SCREW]
dmax, S4 = tg.PLATE_SQ / 2 + tg.PLATE_SCREW, sd2(tg.PLATE_SQ / 2, cs)    # four corner screws about the flange's edge
Rc = math.hypot(tg.PLATE_SCREW, tg.PLATE_SCREW)


def stub(L, t):
    """A plate cantilever from a boss out to a corner screw: effective width 2 L (45 degree spread, ASSUMED); rad per N·m for the screws' tension."""
    b = 2 * L
    return 1000 * dmax / S4 * L ** 3 / (3 * E * b * t ** 3 / 12) / dmax


Lm, Lp = Rc - tg.MOUNT_BOSS_D / 2, Rc - CLAMP_PLATE_D / 2
mount_plate = stub(Lm, tg.MOUNT[1] - tg.MOUNT[0])
clamp_plate = 1000 / (KS * S4) + stub(Lp, tg.PLATE_FLANGE)
Itube = math.pi / 64 * (tg.SHAFT_D ** 4 - tg.BORE_D ** 4)
shaft = bend(tg.FACE - BRG_I, Itube)
brg = 2 * 1000 / (KB * SPAN ** 2)
boss = bend(tg.MOUNT[0] - tg.FACE, math.pi / 64 * tg.MOUNT_BOSS_D ** 4)
L_edge = tg.PLATE_SCREW - tg.CLAMP[1] / 2                         # the clamp (68 x 50, rigid) covers the flange up to its edge: in its narrow direction the corner screws stand this far outside it
clamp_alt = 1000 / (KS * S4) + stub(L_edge, tg.PLATE_FLANGE)
c_base = math.radians(0.067)                                        # base and pan stage, from PAN-20
SOLE = getattr(tg, "SOLE_CLOSED", False)                            # tilt_geom.py has no name for the closed sole yet: the builder sets SOLE_CLOSED = True there
ch = tg.CHANNEL
xch = ch[0] / 2


def foot_stress(dH=0.0, ch_top=ch[1]):
    """[(N/mm2 across layers, y, N·m, through screws?)] of the foot at a tilt axis dH higher and a channel cut up to ch_top (dH is 0 in the plain run)."""
    top, res = tg.FOOT_TOP + dH, []
    for y_s, holes in ((by1, False), (0.0, True)):
        parts = [(rect(-FOOT_R, UNDER, FOOT_R, top), 1), (rect(-xch, UNDER, xch, ch_top), -1)]
        if holes:                                                   # the two screws on the x axis: clearance 3.4 through, and the head's pocket 0.5 deep (build_tilt.py: HEAD_TOP 6.5)
            parts += [(rect(s * tg.YOKE_R - 1.7, UNDER, s * tg.YOKE_R + 1.7, top), -1) for s in (1, -1)] + [(rect(s * tg.YOKE_R - 3.25, tg.FOOT_HEAD + dH, s * tg.YOKE_R + 3.25, top), -1) for s in (1, -1)]
        s_ = sect(parts)
        M = W2 * (y_s - (-tg.COM_MAX[1])) / 1000
        res.append((M * 1000 * max(s_[2] - UNDER, top - s_[2]) / s_[4], y_s, M, holes))
    return res


def foot_bend(dH=0.0, ch_top=ch[1], boss_help=True, edges=(1, -1)):
    """Roll compliance (rad per N·m) of the foot plate's own bending, ASSUMED model (the review's B2). The plate, channel cut out (two halves joined by the
    roof), with the boss's chord under it, is a cantilever fixed at the bay block's face (y = by1). A unit moment is taken by the six screws and the boss
    edge as in the rigid-end model: screw i pulls k (y_i - P) about the edge P, the edge takes the rest; the plate between block and loads bends. Worse of the two edges."""
    R, top, step = BOSS_D / 2, tg.FOOT_TOP + dH, 0.25
    ys = [tg.YOKE_R * math.sin(math.radians(a)) for a in tg.YOKE_ANGLES]

    def EI(y):
        w = math.sqrt(max(R * R - y * y, 0.0))
        return E * sect([(rect(-FOOT_R, UNDER, FOOT_R, top), 1), (rect(-xch, UNDER, xch, ch_top), -1)] + ([(rect(-w, 0.0, w, UNDER), 1)] if w and boss_help else []))[4]
    worst = 0.0
    for P in (e * R for e in edges):
        F = [(y, (y - P) / sum((v - P) ** 2 for v in ys)) for y in ys]
        loads = [(max(by1 - y, 0.0), q) for y, q in F] + [(max(by1 - P, 0.0), -sum(q for _, q in F))]   # (distance south of the block face, force per N·mm)
        c = sum(sum(q * (aj - a) for aj, q in loads if aj > a) ** 2 / EI(by1 - a) * step for a in [(i + 0.5) * step for i in range(int(max(aj for aj, _ in loads) / step) + 1)])
        worst = max(worst, c)
    return 1000 * worst


def variant(H=tg.H, sole=SOLE, flange=tg.PLATE_FLANGE, edge=False, ch_top=ch[1], bend_foot=True):
    """TLT-26/27 with other sizes (the plain run calls it with what tilt_geom.py says). H: tilt axis height (the arm's solid bearing block grows with it, the foot top
    under the swing is H - 108); sole: the arm's lower zone closed by the foot's plate continued under the box; flange: the clamp plate's flange thickness; edge: the
    clamp covers that flange up to its edge. Returns roll rows, yaw rows [(name, rad per N·m)], head frequency, foot stress."""
    dH = H - tg.H
    z = [(n, L, s, J) for n, L, s, J in zones[:-1]] + [(zones[-1][0], H - tg.BOX_Z[1], "solid", J_solid)]
    if sole:                                                        # ASSUMED: the sole counts up to the box's floor z 8.2 only; what is left of the 4.6 mm stays an open U
        ts = min(tg.FOOT_TOP + dH - UNDER, z[0][1])
        z = [("arm, sole under the box", ts, "solid", J_solid), ("arm, open lower zone", z[0][1] - ts, "open", J_open)] + z[1:]
    a = [(n, bend(L, secs[s][4]), tor(L, J)) for n, L, s, J in z]
    cp = 1000 / (KS * S4) + stub(L_edge if edge else Lp, flange)
    tail = [("two bearings", brg), ("shaft overhang", shaft), ("mount: boss, six screws", mount6 + boss), ("mount: plate at the corner screws", mount_plate), ("clamp plate: screws and flange", cp)]
    roll = [("foot: six screws", foot)] + ([("foot plate bending", foot_bend(dH, ch_top))] if bend_foot else []) + [("bay block", bayblk[0]), ("sole-to-arm joint: eight M3", joint[0])] + [(n, r) for n, r, _ in a] + tail
    yaw = [("bay block", bayblk[1]), ("sole-to-arm joint: eight M3", joint[1])] + [(n, y) for n, _, y in a] + tail
    J_h = st.J + 2.0 * ((0.2 + dH / 1000) ** 2 - 0.2 ** 2)          # ASSUMED: the camera's 0.2 m rises with the axis, the head's 0.1 m does not
    fq_ = math.sqrt(1 / (c_base + sum(r for _, r in roll)) / J_h) / (2 * math.pi)
    return roll, yaw, fq_, max(foot_stress(dH, ch_top))[0]


H_roll, H_yaw, H_fq, H_sg = variant()                                # the headline: conservative clamp plate, foot bending in, the sole as tilt_geom.py says
C_roll, C_yaw, C_fq, _ = variant(edge=True)                          # the covered clamp plate, beside it
links = {"roll": H_roll, "yaw": H_yaw}
print(f"  headline: tilt axis {tg.H:.0f}, foot top {tg.FOOT_TOP:.1f}, channel top {ch[1]:.1f} (roof {tg.FOOT_TOP - ch[1]:.1f}), sole {'closed' if SOLE else 'open (tilt_geom.SOLE_CLOSED not set)'}, clamp plate's flange {tg.PLATE_FLANGE:.1f}; the foot's own bending is a link in roll ({deg(foot_bend()):.3f} here)")
for ax, rows in links.items():
    tot = sum(r for _, r in rows)
    print(f"  {ok('TLT-26 ' + ax, deg(tot), 0.08)} {ax}: {deg(tot):.3f} degrees per N·m (limit 0.08)")
    print("       " + "; ".join(f"{n} {100 * r / tot:.0f} % ({deg(r):.4f})" for n, r in rows if r))
print(f"  the deciding assumption is the clamp plate's flange: counted as a cantilever from its boss ({Lp:.1f} mm, as if the clamp did not stiffen it) it takes {deg(1000 / (KS * S4) + stub(Lp, tg.PLATE_FLANGE)):.4f}; if the rigid clamp covers it up to its")
print(f"  edge and only the {L_edge:.1f} mm to the corner screws can bend, it takes {deg(clamp_alt):.4f}: covered, roll {deg(sum(r for _, r in C_roll)):.3f}, yaw {deg(sum(r for _, r in C_yaw)):.3f} degrees per N·m, rocking {C_fq:.1f} Hz. The headline is the conservative one")
print("  conservative where uncertain: the arm's lower 34 mm stand beside the bay block and are not credited with it; the open lower zone is a U in St Venant torsion (its 4.6 mm fixed to the block would be stiffer); the bay's lid does not count; slots in the arm's walls (duct slot 14 x 7) are not taken out")
print(f"  section of the arm's hollow box {secs['hollow'][4]:.0f} / {secs['hollow'][3]:.0f} mm4 (about x / y); open lower zone {secs['open'][4]:.0f} / {secs['open'][3]:.0f} mm4, J {J_open:.0f}; solid block J {J_solid:.0f}")
print(f"  ASSUMED: pure moments in series; M3 {KS:.0f} N/mm each; bearings {KB / 1000:.0f} N/µm each; the end faces of mount and clamp plate turn rigidly about their far edge; corner-screw stubs of effective width 2 L (mount {Lm:.1f} mm x {tg.MOUNT[1] - tg.MOUNT[0]:.0f}, clamp plate {Lp:.1f} x {tg.PLATE_FLANGE:.0f});")
print("  the foot's yaw is a friction joint on six screws and a spigot, taken as rigid; the aluminium bracket and clamp are rigid; the pan flange is the reference; no play; the shaft is not in the tilt-axis path")

# --- about the tilt axis, no limit ---
EA = 6000.0                                                         # N: GT2 6 mm belt, as pan_calc.py (ASSUMED there too)
m, Lc, Wd, Ht = 2.0, 150.0, CAM_W, 100.0                            # kg; ASSUMED camera: a uniform 150 (lens) x 150 (wide) x 100 (high) box, balanced on the tilt axis
I_tilt = m * (Lc ** 2 + Ht ** 2) / 12 * 1e-6
tilt = {}
for name in tg.SETUPS:
    r = tg.SETUPS[name][0] * 2 / (2 * math.pi)
    belt = 1000 * (f[name][0] / EA) / r ** 2
    tilt[name] = belt + sum(a[2] for a in arm)
    print(f"  about the tilt axis, {name}: belt, one span (pitch r {r:.1f}, span {f[name][0]:.1f} mm, EA {EA:.0f} N): {deg(belt):.3f} degrees per N·m ({deg(belt / 2):.3f} with both spans carrying), the arm's bending about y {deg(sum(a[2] for a in arm)):.4f}; total {deg(tilt[name]):.3f}, first mode {math.sqrt(1 / tilt[name] / I_tilt) / (2 * math.pi):.1f} Hz with a 2 kg camera (no limit, R-T1)")

# --- the head's lowest frequency ---
c_roll = sum(r for _, r in links["roll"])
c_all = c_roll + c_base
fq = math.sqrt(1 / c_all / st.J) / (2 * math.pi)
c_lim = 1 / (st.J * (2 * math.pi * 10.0) ** 2)
print(f"  {ok('TLT-26 frequency', fq, 10.0, True)} rocking of the head about the lens axis with a 2 kg camera: {deg(c_all):.3f} degrees per N·m ({deg(c_base):.3f} base and pan stage + {deg(c_roll):.3f} here) on J {st.J} kg·m2 (base/stiffness.py: 2 kg camera 0.2 m up, 1.5 kg head 0.1 m up): {fq:.1f} Hz (limit 10)")
print(f"       the aluminium bracket is taken as rigid; 10 Hz is lost with a bracket softer than {deg(c_lim - c_all):.3f} degrees per N·m in series" if c_lim > c_all else
      f"       the 10 Hz is already lost without any bracket: the budget for 10 Hz is {deg(c_lim):.3f} degrees per N·m, the head and base use {deg(c_all):.3f}")
print(f"       about the lens axis the whole head with the bracket rigid would reach 10 Hz at a total of {deg(c_lim):.3f} degrees per N·m; yaw about the vertical is not a rocking mode and has no frequency here")

print("TLT-27, strength: the foot, at a handling factor of 2, the camera's centre 72 mm off the pan axis (P7)")
ft = tg.FOOT_TOP - UNDER
res = foot_stress()
sg, y_s, M, holes = max(res)
print(f"  {ok('TLT-27 foot', sg, ALONG)} foot at y {y_s:.1f}{', through two screws' if holes else ', where it meets the bay block'} ({ft:.1f} thick, a roof of {tg.FOOT_TOP - ch[1]:.1f} over the {ch[0]:.0f} mm channel): {M:.2f} N·m ({W2:.0f} N x {y_s + tg.COM_MAX[1]:.1f} mm) gives {sg:.1f} N/mm2 ALONG layers (the sole prints flat on the bed, so its bending runs along the layers; limit {ALONG}); both sections: " + ", ".join(f"y {r[1]:.1f}: {r[0]:.1f}" for r in res))
print("       the full moment is put on the thin foot (the load goes from the arm through the block to the boss; the foot's lever is conservative)")
tt = tg.UNBALANCE * 2 * 1000 * (3 + 1.8 * ft / (2 * FOOT_R)) / (2 * FOOT_R * ft ** 2)
print(f"  {ok('TLT-27 foot torsion', tt, ALONG)} the same plate in torsion from 2 x the 1.5 N·m: {tt:.1f} N/mm2 along layers (limit {ALONG}; not reduced for the roof's channel)")
d = COM_T - (BRG_O + BRG_I) / 2
Msag = 2.5 * G0 * d / 1000
sag = deg(Msag * c_roll)
print(f"  roll sag, 2.5 kg at the centre of a camera 150 mm wide, {d:.0f} mm from the bearings, {Msag:.2f} N·m on every link (an upper bound: nearer links see less; the bracket is rigid): {sag:.2f} degrees ({deg(c_roll):.3f} per N·m); at the clamp's seat alone the lever is {COM_T - tg.CLAMP_SEAT:.0f} mm")
so = secs["open"]                                                    # the arm's lowest zone, where it meets the sole at the joint: the U, open behind
c_ar = max(so[2] - Y_F[0], Y_OPEN - so[2])
Mar = max(Msag, W3 * d / 1000)                                       # the same lever as the sag; the handling case of the shaft (x3) when it is larger
sa = Mar * 1000 * c_ar / so[4]
print(f"  {ok('TLT-27 arm root', sa, ACROSS)} arm root at the joint (the arm prints standing, so bending about x crosses the layers): {Mar:.2f} N·m ({Msag:.2f} N·m at 2.5 kg, x3 handling {W3 * d / 1000:.2f}) on the open U of {so[4]:.0f} mm4, fibre at {c_ar:.1f} mm = {sa:.1f} N/mm2 ACROSS layers (limit {ACROSS}; x{KT} for the screw holes and corners would be {KT * sa:.1f}, not counted; the U is open behind, so the box's closed walls are not credited at the root)")
Ms = W3 * (COM_T - tg.BEARING_I[1]) / 1000
ss = KT * Ms * 1000 / (Itube / (tg.SHAFT_D / 2))
Fo, Fi = W3 * (COM_T - BRG_I) / SPAN, W3 * (COM_T - BRG_O) / SPAN
Fb = tg.UNBALANCE * 3 * 1000 / (min(v[0] for v in tg.SETUPS.values()) * 2 / (2 * math.pi)) * (39.5 - BRG_O) / SPAN
print(f"  {ok('TLT-27 shaft', ss, ACROSS)} shaft at the inner bearing, 2.5 kg x 3: {Ms:.2f} N·m, x{KT} for grooves and tie holes (ASSUMED) = {ss:.1f} N/mm2 ACROSS layers (ASSUMED printed standing; limit {ACROSS})")
print(f"  {ok('TLT-27 bearing', Fi + Fb, 730)} bearings: outer {Fo:.0f} N, inner {Fi:.0f} N from the weight, plus {Fb:.0f} N of belt pull on the inner one = {Fi + Fb:.0f} N (a fifth of 3650 N is 730)")
Mf = math.hypot(W3 * abs(COM_Y) / 1000, tg.UNBALANCE * 3)
Ff = Mf * 1000 * tg.YOKE_R / (len(tg.YOKE_ANGLES) * tg.YOKE_R ** 2 / 2)
print(f"  {ok('TLT-27 flange screws', Ff, INSERT)} six M3 on r {tg.YOKE_R:.0f}: moment {Mf:.2f} N·m (weight x {abs(COM_Y):.0f} mm and the tilt moment as vectors) gives {Ff:.0f} N in the worst screw, no preload, against {INSERT:.0f} (insert, ASSUMED)")


def variants():
    big = lambda rows: max(rows, key=lambda r: r[1])
    r0 = variant(bend_foot=False)
    print(f"\nVARIANTS (calculation only; tilt_geom.py unchanged). Check: the sizes of tilt_geom.py (headline sizes) without the foot bending give roll {deg(sum(r for _, r in r0[0])):.3f} yaw {deg(sum(r for _, r in r0[1])):.3f}, as the headline above less the foot link")
    print(f"foot plate's own bending at tilt_geom's H: {deg(foot_bend()):.3f} degrees per N·m (the review estimated about 0.04); with the boss's chord left out it would be {deg(foot_bend(boss_help=False)):.3f}; turning about the north edge {deg(foot_bend(edges=(1,))):.3f}, about the south edge {deg(foot_bend(edges=(-1,))):.3f}")
    print("limits: roll 0.08, yaw 0.08 degrees per N·m, head 10 Hz with 2 kg, foot 20 N/mm2 along layers; sole = the foot continued under the box; cov = the clamp covers the flange to its edge; the foot-bending link is in roll")
    for H in (115, 118, 121, 125):
        dH = H - tg.H
        print(f"\nH {H}: foot top {tg.FOOT_TOP + dH:.1f}, plate above the boss {tg.FOOT_TOP + dH - UNDER:.1f}, roof over the channel {tg.FOOT_TOP + dH - ch[1]:.1f}, solid bearing block {H - tg.BOX_Z[1]:.0f} mm, foot bending {deg(foot_bend(dH)):.3f}")
        print("  sole  flange model    roll   yaw    Hz   N/mm2  largest share in roll / yaw                                       pass")
        for sole in (False, True):
            for fl in (3, 5, 7):
                for edge in (False, True):
                    roll, yaw, fq_, sg_ = variant(H, sole, fl, edge)
                    tr, ty = sum(r for _, r in roll), sum(r for _, r in yaw)
                    br, by_ = big(roll), big(yaw)
                    good = deg(tr) <= 0.08 and deg(ty) <= 0.08 and fq_ >= 10 and sg_ <= ALONG
                    print(f"  {'closed' if sole else 'open  '} {fl:>3}   {'cov' if edge else 'cons'}   {deg(tr):6.3f} {deg(ty):6.3f} {fq_:5.1f} {sg_:6.1f}  {br[0]} {100 * br[1] / tr:.0f} % / {by_[0]} {100 * by_[1] / ty:.0f} %".ljust(142) + ("PASS" if good else "fail"))
    print("\nsmallest whole-mm H (115 to 140) at which roll, yaw, 10 Hz and the foot all pass:")
    for sole in (True, False):
        for edge in (False, True):
            for fl in (3, 5, 7):
                hs = [H for H in range(115, 141) if (lambda v: deg(sum(r for _, r in v[0])) <= 0.08 and deg(sum(r for _, r in v[1])) <= 0.08 and v[2] >= 10 and v[3] <= ALONG)(variant(H, sole, fl, edge))]
                print(f"  {'closed' if sole else 'open  '} sole, flange {fl}, {'covered' if edge else 'conservative'}: " + (f"H {hs[0]}" if hs else "none up to 140"))


if "--variants" in sys.argv:
    variants()

print("\nFAIL: " + ", ".join(FAILS) if FAILS else "\nall ok")
print("TLT-41 FAIL" if any(x.startswith(("TLT-26", "TLT-27", "TLT-37")) for x in FAILS) else "TLT-41 ok")   # TLT-20's shim FAIL does not block the build
sys.exit(1 if FAILS else 0)
