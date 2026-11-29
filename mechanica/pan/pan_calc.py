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

ALONG, ACROSS = 20.0, 10.0   # N/mm2 allowed in PETG along its layers and across them (PAN-21; assumed)
ok = lambda v, lim: "ok  " if v <= lim else "FAIL"

print("PAN-13, the end stop")
T = 0.42 * 7.5 * 3           # N·m: the 42 Ncm motor stalled, at 7.5:1, times 3
r = 38.8                     # mm: where tooth and block meet (r 36.6 to 41)
F = T / (r / 1000)
tw, tt = math.radians(12.0) * 36.0, 2.3              # the tooth's root on the disc: 12 degrees at r 36, and the disc's thickness
face = (22.8 - 21.1) * (41.0 - 36.6)                 # tooth against block: overlap in height x in radius
bw, bl, bh = math.radians(8.0) * 39.8, 43.0 - 36.6, 23.5 - 21.1   # the block: 8 degrees wide, r 36.6 to the leg at 43, 2.4 tall
key = (5.2 - 0.6) * (25.3 - 20.5)                    # one of three tabs in the stop disc's hub
Fk = T / 0.014 / 3
print(f"  torque {T:.2f} N·m gives {F:.0f} N at r {r}")
print(f"  {ok(F / (tw * tt), ALONG)} tooth root, shear along layers: {F / (tw * tt):.1f} N/mm2 on {tw * tt:.1f} mm2 (limit {ALONG})")
bend = F * (r - 36.0) / (tt * tw ** 2 / 6)
print(f"  {ok(bend, ALONG)} tooth root, bending by the beam formula: {bend:.1f} N/mm2 (limit {ALONG}); the tooth is {r - 36.0:.1f} mm long and {tw:.1f} wide,")
print(f"       far too stubby for that formula, so the truth lies between the two; without the factor 3 it is {bend / 3:.1f}")
print(f"  {ok(F / face, 45.0)} contact pressure: {F / face:.1f} N/mm2 on {face:.1f} mm2 (PETG yields at about 45)")
tb = F / (bw * bl + bw * bh)   # the block is joined to the plate above it and to the east leg behind it
print(f"  {ok(tb, ACROSS)} block, shear on its two joined faces: {tb:.1f} N/mm2 on {bw * bl + bw * bh:.0f} mm2 (limit {ACROSS})")
print(f"  {ok(Fk / key, ALONG)} a tab in the disc's hub: {Fk:.0f} N on {key:.1f} mm2 = {Fk / key:.1f} N/mm2 (limit {ALONG})")

print("PAN-16, how far the magnet sits off the chip's centre")
fit, L, h = 0.15, 32.3 - 24.6, 40.0 - 32.3            # mm: journal fit on diameter, journal length, magnet above the bore
print(f"  the belt pulls the pulley over in its bore: {fit / 2:.3f} sideways and {fit / L * h:.3f} by leaning = {fit / 2 + fit / L * h:.2f} mm {ok(fit / 2 + fit / L * h, 0.3)} (limit 0.3)")

print("PAN-18, what the 1:1 take-off adds to the pan angle")
rp = 60 / math.pi                 # mm, pitch radius of a 60T pulley
tension, mu, rj = 5.0, 0.3, 4.0   # N per span, friction of PETG on PETG, journal radius: assumptions
EA = 6000.0                       # N: stiffness of a 6 mm GT2 belt per unit strain, an assumption (not from a data sheet)
slack = 0.05                      # mm: play of a belt tooth in a printed groove, an assumption
dF = mu * 2 * tension * rj / rp
stretch = math.degrees(dF * 45.0 / EA / rp)
play = math.degrees(slack / rp)
print(f"  journal friction {mu * 2 * tension * rj:.0f} mN·m needs {dF:.2f} N in the belt: stretch {stretch:.3f} degrees")
print(f"  tooth play {slack} mm at r {rp:.1f}: {play:.2f} degrees when the direction reverses")
print(f"  sum {stretch + play:.2f} degrees, against 0.088 for one step of a 12-bit sensor, and a window of +-{360 / 200 * 4 / 7.5 / 2:.2f}")
print("  degrees at 7.5:1 to find the motor's electrical cycle after a restart (ENC-06)")

print("PAN-20, stiffness of the stage: flange against rim")
deck = [st.stiffness(8.0, h, A=76.0, B=51.0) for h in (False, True)]     # deck: from the legs out to the rim screws
plate = [st.stiffness(9.0, h, A=43.0, B=21.0) for h in (False, True)]    # top plate: from the bearing out to the legs
both = [1 / (1 / a + 1 / b) for a, b in zip(deck, plate)]
print(f"  deck 8 mm, r 51 to 76: {deck[0]:.0f} to {deck[1]:.0f} N·m/rad;  top plate 9 mm, r 21 to 43: {plate[0]:.0f} to {plate[1]:.0f}")
print(f"  {ok(math.degrees(1 / both[0]), 0.03)} together {both[0]:.0f} to {both[1]:.0f} N·m/rad = {math.degrees(1 / both[1]):.4f} to {math.degrees(1 / both[0]):.4f} degrees per N·m (limit 0.03)")
shell = (3113.0, 4917.0, 981.0)   # mechanica/base/stiffness.py: ribbed floor free and held, and the sector under the motor
for label, ks in (("with the shell's ribbed floor", shell[0]), ("towards the motor (floor without ribs)", shell[2])):
    k = 1 / (1 / both[0] + 1 / ks)
    print(f"  base and stage {label}: {math.degrees(1 / k):.3f} degrees per N·m, wobble about {math.sqrt(k / st.J) / (2 * math.pi):.0f} Hz")
print("  left out: the legs are two arcs of 80 degrees and not a ring, the plate has two notches, bearings sit in printed seats")

print("PAN-21, strength, with 2.5 kg, 60 mm off the axis, times 3")
M, W = 2.5 * 9.81 * 0.060 * 3, 2.5 * 9.81 * 3      # N·m, N
span = 0.0255
Fb = M / span
print(f"  moment {M:.2f} N·m, weight {W:.0f} N; each bearing {Fb:.0f} N of 3650 N static rating (6806: a fifth is 730) {ok(Fb, 730)}")
Fs = M * 1000 / (15.0 + 11.6 * 0.5)                # one tie screw in tension, the shaft's far edge in compression
print(f"  {ok(Fs, 2900)} a tie screw: {Fs:.0f} N of about 2900 N proof load (M3, 8.8); the printed shaft is then only pressed")
m_deck = M * 1000 / (math.pi * 47.0)               # N·mm per mm of circle where the legs stand
print(f"  {ok(6 * m_deck / 64, ALONG)} deck at the legs: {6 * m_deck / 64:.1f} N/mm2 in bending, along layers (limit {ALONG})")
m_plate = M * 1000 / (math.pi * 21.0)
print(f"  {ok(6 * m_plate / 81, ALONG)} top plate at the bearing: {6 * m_plate / 81:.1f} N/mm2 in bending, along layers (limit {ALONG})")
print(f"  rim screws: {2 * M / (6 * 0.076):.0f} N each; yoke screws on r 25: {2 * M / (6 * 0.025):.0f} N each; leg screws: {M / 0.094 / 3:.0f} N each")
print(f"  seat of the upper bearing: {Fb / (42 * 7):.2f} N/mm2; ledge under it carries {W:.0f} N on {math.pi * 40.5 * 1.5:.0f} mm2")
