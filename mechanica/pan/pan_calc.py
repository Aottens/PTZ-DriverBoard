#!/usr/bin/env python3
"""The pan stage's calculations: the end stop (PAN-13), the sensor take-off's error (PAN-18), stiffness (PAN-20)
and strength (PAN-21). Every input is written here, with what is assumed.

  python3 mechanica/pan/pan_calc.py

ponytail: hand formulas on idealised sections; holes, notches and the fit of bearings in printed seats are left
out, so the real stage is softer and its weak spots are where sections change. A loaded print is the check.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "base"))
import stiffness as st  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pan_layout as L  # noqa: E402

ALONG, ACROSS = 20.0, 10.0   # N/mm2 allowed in PETG along its layers and across them (PAN-21; assumed)
ok = lambda v, lim: "ok  " if v <= lim else "FAIL"

print("PAN-13, the end stop")
T = 0.42 * 7.5 * 3           # N·m: the 42 Ncm motor stalled, at 7.5:1, times 3
BLOCK_IN = L.STOP_R[0] + 1.51          # mm: the block's inner face as build_pan.py draws it (PAN-32's 1.5 to the disc)
r = (BLOCK_IN + L.STOP_R[1]) / 2        # mm: where tooth and block meet
F = T / (r / 1000)
tw, tt = math.radians(2 * L.STOP_TOOTH) * L.STOP_R[0], L.DISC[1] - L.DISC[0]   # the tooth's root on the disc, and the disc's thickness
face = (L.DISC[1] - L.STOP_BLOCK_Z) * (L.STOP_R[1] - BLOCK_IN)                  # tooth against block: overlap in height x in radius
bw = math.radians(2 * L.STOP_BLOCK) * (BLOCK_IN + L.LEG_R[0]) / 2               # the block, from its inner face to the leg
bl, bh = L.LEG_R[0] - BLOCK_IN, L.PLATE[0] - L.STOP_BLOCK_Z
key = (L.GROOVE_W - 0.6) * (L.HUB_TOP - L.DISC[0])   # one of three tabs in the stop disc's hub
R_KEY = (L.GROOVE_R + L.SHAFT_D / 2) / 2000          # m: the middle of a tab
Fk = T / R_KEY / 3
print(f"  torque {T:.2f} N·m gives {F:.0f} N at r {r:.1f}")
print(f"  {ok(F / (tw * tt), ALONG)} tooth root, shear along layers: {F / (tw * tt):.1f} N/mm2 on {tw * tt:.1f} mm2 (limit {ALONG})")
bend = F * (r - L.STOP_R[0]) / (tt * tw ** 2 / 6)
print(f"  {ok(bend, ALONG)} tooth root, bending by the beam formula: {bend:.1f} N/mm2 (limit {ALONG}); the tooth is {r - L.STOP_R[0]:.1f} mm long and {tw:.1f} wide,")
print(f"       far too stubby for that formula, so the truth lies between the two; without the factor 3 it is {bend / 3:.1f}")
print(f"  {ok(F / face, 45.0)} contact pressure: {F / face:.1f} N/mm2 on {face:.1f} mm2 (PETG yields at about 45)")
tb = F / (bw * bl + bw * bh)   # the block is joined to the plate above it and to the east leg behind it
print(f"  {ok(tb, ACROSS)} block, shear on its two joined faces: {tb:.1f} N/mm2 on {bw * bl + bw * bh:.0f} mm2 (limit {ACROSS})")
print(f"  {ok(Fk / key, ALONG)} a tab in the disc's hub: {Fk:.0f} N on {key:.1f} mm2 = {Fk / key:.1f} N/mm2 (limit {ALONG})")

print("PAN-16, how far the magnet sits off the chip's centre")
fit, jl, h = 0.15, L.ARM[1] - L.ARM[0] - 0.4, L.S_TEETH[1] - L.ARM[1]    # mm: journal fit on diameter, journal length, magnet above the bore
print(f"  the belt pulls the pulley over in its bore: {fit / 2:.3f} sideways and {fit / jl * h:.3f} by leaning = {fit / 2 + fit / jl * h:.2f} mm {ok(fit / 2 + fit / jl * h, 0.3)} (limit 0.3)")

print("PAN-18, what the 1:1 take-off adds to the pan angle")
rp = L.RING_TEETH / math.pi       # mm, pitch radius of the shaft's and the sensor's pulley
tension, mu, rj = 5.0, 0.3, 4.0   # N per span, friction of PETG on PETG, journal radius: assumptions
EA = 6000.0                       # N: stiffness of a 6 mm GT2 belt per unit strain, an assumption (not from a data sheet)
slack = 0.05                      # mm: play of a belt tooth in a printed groove, an assumption
dF = mu * 2 * tension * rj / rp
stretch = math.degrees(dF * L.SENSOR_Y / EA / rp)
play = math.degrees(slack / rp)
print(f"  journal friction {mu * 2 * tension * rj:.0f} mN·m needs {dF:.2f} N in the belt: stretch {stretch:.3f} degrees")
print(f"  tooth play {slack} mm at r {rp:.1f}: {play:.2f} degrees when the direction reverses")
print(f"  sum {stretch + play:.2f} degrees, against 0.088 for one step of a 12-bit sensor, and a window of +-{360 / 200 * 4 / 7.5 / 2:.2f}")
print("  degrees at 7.5:1 to find the motor's electrical cycle after a restart (ENC-06)")

print("PAN-20, stiffness of the stage: flange against rim")
td, tp = L.DECK[1] - L.DECK[0], L.PLATE[1] - L.PLATE[0]
rb = L.BEARING[1] / 2
deck = [st.stiffness(td, h, A=L.RIM_R, B=L.LEG_R[1]) for h in (False, True)]    # deck: from the legs out to the rim screws
plate = [st.stiffness(tp, h, A=L.LEG_R[0], B=rb) for h in (False, True)]        # top plate: from the bearing out to the legs
both = [1 / (1 / a + 1 / b) for a, b in zip(deck, plate)]
print(f"  deck {td:.0f} mm, r {L.LEG_R[1]:.0f} to {L.RIM_R}: {deck[0]:.0f} to {deck[1]:.0f} N·m/rad;  top plate {tp:.0f} mm, r {rb} to {L.LEG_R[0]:.0f}: {plate[0]:.0f} to {plate[1]:.0f}")
print(f"  {ok(math.degrees(1 / both[0]), 0.03)} together {both[0]:.0f} to {both[1]:.0f} N·m/rad = {math.degrees(1 / both[1]):.4f} to {math.degrees(1 / both[0]):.4f} degrees per N·m (limit 0.03)")
floor = st.ribbed(9.0, 5.5, 2.4, 10.0)   # the shell's floor, BASE-19
shell = (st.stiffness(floor, False), st.stiffness(floor, True), st.stiffness(9.0, False))   # ribbed free and held, and the sector under the motor, free
for label, ks in (("with the shell's ribbed floor", shell[0]), ("towards the motor (floor without ribs)", shell[2])):
    k = 1 / (1 / both[0] + 1 / ks)
    print(f"  base and stage {label}: {math.degrees(1 / k):.3f} degrees per N·m, wobble about {math.sqrt(k / st.J) / (2 * math.pi):.0f} Hz")
print(f"  shell's floor: {shell[0]:.0f} to {shell[1]:.0f} N·m/rad with ribs, {shell[2]:.0f} under the motor")
print(f"  left out: the legs are two arcs of {L.LEGS[0][1] - L.LEGS[0][0]} degrees and not a ring, the plate has notches, bearings sit in printed seats, and the")
print(f"  deck is only {L.DECK[1] - L.SLIDE_Z[1]:.0f} mm over the slide plate's pocket (south, between the legs)")

print("PAN-21, strength, with 2.5 kg, 60 mm off the axis, times 3")
M, W = 2.5 * 9.81 * 0.060 * 3, 2.5 * 9.81 * 3      # N·m, N
span = ((L.BEARING_U[0] + L.BEARING_U[1]) - (L.BEARING_L[0] + L.BEARING_L[1])) / 2000
Fb = M / span
print(f"  moment {M:.2f} N·m, weight {W:.0f} N; each bearing {Fb:.0f} N of an ASSUMED static rating of at least 3650 N for a 6807 (a fifth is 730) {ok(Fb, 730)}")
Fs = M * 1000 / (L.SHAFT_D / 2 + L.TIE_R * 0.5)      # one tie screw in tension, the shaft's far edge in compression
print(f"  {ok(Fs, 2900)} a tie screw: {Fs:.0f} N of about 2900 N proof load (M3, 8.8); the printed shaft is then only pressed")
m_deck = M * 1000 / (math.pi * L.LEG_SCREW_R)      # N·mm per mm of circle where the legs stand
print(f"  {ok(6 * m_deck / td ** 2, ALONG)} deck at the legs: {6 * m_deck / td ** 2:.1f} N/mm2 in bending, along layers (limit {ALONG})")
sp = L.DECK[1] - L.SLIDE_Z[1]
print(f"  {ok(6 * m_deck / sp ** 2, ALONG)} the same if it had to cross the {sp:.0f} mm skin over the slide plate: {6 * m_deck / sp ** 2:.1f} N/mm2 (a bound: no leg stands there)")
m_plate = M * 1000 / (math.pi * rb)
print(f"  {ok(6 * m_plate / tp ** 2, ALONG)} top plate at the bearing: {6 * m_plate / tp ** 2:.1f} N/mm2 in bending, along layers (limit {ALONG})")
print(f"  rim screws: {2 * M / (6 * L.RIM_R / 1000):.0f} N each; yoke screws on r {L.YOKE_R:.0f}: {2 * M / (6 * L.YOKE_R / 1000):.0f} N each; leg screws: {M / (2 * L.LEG_SCREW_R / 1000) / 3:.0f} N each")
ledge = L.BEARING[1] - 4.0        # LEDGE_BORE in build_pan.py, on the bearing's ASSUMED shoulder
print(f"  seat of the upper bearing: {Fb / (L.BEARING[1] * L.BEARING[2]):.2f} N/mm2; ledge under it carries {W:.0f} N on {math.pi / 4 * (L.BEARING[1] ** 2 - ledge ** 2):.0f} mm2")
