#!/usr/bin/env python3
"""The tilt stage's layout in numbers (specs/modules/tilt.md, third pass). The one place they live: build_tilt.py,
check_tilt.py and tilt_calc.py read this file. Run it to print the derived figures: python3 mechanica/tilt/tilt_geom.py

The fourth pass (form E) is the block "the fourth pass" near the end: FORM_*, DISC_*, STACK and the layout inside the
arm, in world y. The third pass's names above it stay, because form_e.py and tilt_calc.py read them; the stack along
the tilt axis (t) is kept, only its origin moves: world y = Y4_T0 - t. `python3 mechanica/tilt/tilt_geom.py --form4`
prints the fourth pass's figures and what the form does not hold yet.

Frame: x east, y north, z up from the pan flange's top face (pan_layout.FLANGE above the shell's rim). The lens looks west
(-x); the tilt axis runs along y at x = 0, z = H; the arm stands north of the camera. For the other hand
(TLT-35) the whole yoke turns half a turn on the flange; the clamp's mount is symmetric in x and serves both.

Along the tilt axis everything is given as t: mm from the outer bearing's outer face towards the camera.
World y = Y_T0 - t.

The design, from the outside in:
- a lid and the sensor board in the bearing's own well; the magnet in a cap on the shaft's end (TLT-18);
- the yoke is two prints (O7). The SOLE is the foot: a flat plate on the pan flange, solid under the camera's swing,
  the bay block and the box. The ARM is bay block and box in one piece, standing on the sole and bolted to it from
  below; two printed pins locate the joint;
- the arm's box is closed all round and by the sole below (TLT-37). Its front wall carries the inner 6806 above and
  the motor below; the motor goes in from below before the sole goes on, its shaft through a slit in the front
  wall. A hood round the motor's pulley and the lower motor screws, printed with the box, closes that slit;
- on the camera side of the front wall: spacer, pulley, belt and a flat belt cover in two halves. The pulley's
  face is the mounting face: six inserts on r 25, and the shaft's collar 0.1 mm proud of it (TLT-17);
- the clamp's mount on that face, with the stop finger, the carrier holes of TLT-25, a cable clamp and a stop for
  the bracket; on it a clamp plate that takes the SmallRig clamp's own threads from behind and bolts on by four
  screws in a square, so it goes on a quarter turn round as well (A10, TLT-38);
- under the mount, in front of the belt, the bay: three walls of the arm on the sole, closed by one L-shaped lid
  in front and on top. The cables from the pan bore come up through the sole into it (TLT-04).

A chosen size is a starting value (TLT-40): the least sizes below are asserted when this file is read.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pan"))
import belts  # noqa: E402
import pan_layout as PAN  # noqa: E402

# --- the pan stage, as modelled (A8) ---
RIM_TO_FLANGE = PAN.FLANGE[1]  # 53.9: the flange's face above the shell's rim, the pan stage's own number (S1-20; 49.8 on the base of 165)
PAN_COVER_TOP = 2.1
PAN_FLANGE_D, PAN_LID_HOLE_D = 62.0, 66.0
YOKE_R, YOKE_ANGLES = 25.0, [0, 60, 120, 180, 240, 300]
CENTRE_D, CENTRE_H = 20.0, 1.2
KEY_HOLES, KEY_R = [56, 124, -30, -150, -65, -115], 76.0   # the pan cover's key holes over the rim screws
PAN_ANGLES = (-170, 0, 170)   # TLT-33
BASE_H = 9.0 + PAN.INTERIOR_H  # the base under the rim: build_base.py's floor_t and the layout's interior
assert RIM_TO_FLANGE == PAN.FLANGE[1], "the tilt stage stands on a flange at %.1f above the rim, the pan stage's is at %.1f (pan_layout.FLANGE)" % (RIM_TO_FLANGE, PAN.FLANGE[1])
assert abs(PAN.COVER[2] - PAN.FLANGE[1] - PAN_COVER_TOP) < 1e-9 and (PAN_FLANGE_D, PAN_LID_HOLE_D, YOKE_R, YOKE_ANGLES, CENTRE_D, CENTRE_H) == (PAN.FLANGE_D, PAN.COVER_HOLE_D, PAN.YOKE_R, PAN.YOKE, PAN.CENTRE_D, PAN.CENTRE_H), "the flange the sole stands on is not pan_layout's"

# --- the axis ---
H = 125.0                     # tilt axis above the flange's face (TLT-06, O5: at most 125)
SWING_R = 105.0               # the cylinder of TLT-08
SWING_CLR = 3.0
FOOT_TOP = H - SWING_R - SWING_CLR   # 17.0: the sole's top; under the camera it may be no higher than this
ARM_BACK = 97.0               # the arm's back face, north of the pan axis
ARM_R_MAX = 100.0             # TLT-07 (P6)
FOOT_R_MAX = 82.5             # the foot, below FOOT_Z: inside Ø165
FOOT_Z = 8.0
COM_MAX = (64.0, 76.0)        # TLT-07 (P7, third pass): the camera's centre off the pan axis, 125 and 150 mm wide
Y_T0 = 82.0                   # world y of t = 0
# --- the sole (TLT-40, O7) ---
SOLE_CLOSED = True            # one solid sole under the camera's swing, the bay block and the whole box: nothing of the arm hangs open over the flange
SOLE_UNDER = 3.6              # its underside outside the boss: 1.5 mm above the pan cover
SOLE_BOX_TOP = 13.9           # its top in the pocket under the motor: the motor's underside comes down to 14.42 (6.25:1, belt tensioned)
FOOT_PLATE_MIN, CHANNEL_ROOF_MIN, SOLE_BOX_MIN, FLANGE_MIN = 12.0, 8.0, 10.0, 5.0   # least sizes of what carries (TLT-40; 10 under the box by the owner, 2026-12-02)


def y_of(t):
    return Y_T0 - t


# --- the stack along the tilt axis (t) ---
WELL_T = -15.0                # the arm's back face: the well is cut from here
LID = (-13.5, -11.9)
SHIM, SHIMS = 0.5, 7          # printed shims round the board: under it they open the gap, the rest fill up over it
BOARD_T = (-8.25, -6.65)      # the sensor board with no shim under it: gap 0.5 mm; five shims under it: 3.0 (TLT-19)
CHIP_H = 1.55
MAGNET = (-4.6, -2.1)         # Ø6 x 2.5, flush in the cap's outer face
CAP = (-4.6, -0.6)
BEARING_O = (0.0, 7.0)
WALL_O = (WELL_T, 8.0)        # the outer wall, with the well for bearing, cap and sensor; ledge at 7..8
WALL_I = (24.5, 32.5)         # the box's front wall at the bearing; ledge at 24.5..25.5
BEARING_I = (25.5, 32.5)      # 25.5 mm centre to centre (TLT-15)
SPACER = (32.5, 34.0)
FACE = 45.0                   # the mounting face: the shaft's collar
PULLEY = (34.0, FACE - 0.1)   # belt plane at 39.5; the collar stands 0.1 mm proud of it, so the mount seats on the shaft (review K14)
MOTOR_FACE = 26.5             # the motor's face: sunk 2 mm in the front wall, so the whole stack stands 2 mm nearer the pan axis
MOTOR_LEN, MOTOR_SQ, MOTOR_SHAFT = 38.0, 42.3, 24.0
MOTOR_LANE, MOTOR_BACK = 0.5, 0.8   # clear beside the motor, per side (review B8), and behind it
COVER = (46.5, 48.1)          # the flat belt cover: 1.5 mm from the pulley's face
MOUNT = (49.6, 55.6)          # the mount's plate: 1.5 mm from the cover (TLT-31)
PLATE_BOSS, PLATE_FLANGE = 5.0, 5.0   # the clamp plate: a boss sunk in the mount, and a flange on it
CLAMP_SEAT = MOUNT[1] + PLATE_FLANGE  # 60.6
# --- the owner's clamp, SmallRig 2280 (A9). Sizes from the shop; holes as CameraMount in the owner's PanTilt-v3 ---
CLAMP = (68.0, 50.0, 14.0)
CLAMP_SIDE = (13.8, 11.8)     # the two 1/4"-20 holes: 27.6 mm apart, 11.8 mm off the centre; the 3/8"-16 is in the centre
CLAMP_KNOB = (13.0, 22.0)     # ASSUMED: its knob, diameter and how far it stands out of the middle of a 68 mm side. Not known
PLATE_SQ, PLATE_SCREW = 68.0, 29.5    # the clamp plate and its four screws: a square, so a quarter turn fits (A10)
CLAMP_R_MAX = 104.0           # mount, clamp plate, clamp and knob stay inside this from the tilt axis, both ways round
# --- what the owner hangs in the clamp. ASSUMED, for the pictures and the camera's place only: no size of the head hangs on it ---
BRACKET = (38.0, 8.0, 100.0, 150.0)   # width, thickness, upright leg, leg under the camera
BRACKET_SUNK, BRACKET_GAP = 5.0, 3.0  # its dovetail sits this deep in the jaws; the camera's side this far from it
CAMERA_T = CLAMP_SEAT + CLAMP[2] - BRACKET_SUNK + BRACKET[1] + BRACKET_GAP   # 80.6
CAMERA_Y = y_of(CAMERA_T)             # the camera's near side
CAMERA_W = (125.0, 150.0)
SWING_T = CLAMP_SEAT + CLAMP[2]       # the swing cylinder starts at the clamp's face: all beyond it is the owner's

# --- shaft, as the pan stage's ---
SHAFT_D, BORE_D, RING_D = 29.9, 16.0, 33.0
TIE_R, TIES, TIE_LEN = 12.0, [30, 150, 270], 45.0   # M3 x 45, A2: nuts in the cap
COLLAR_D, COLLAR_T = 38.0, 4.5                      # 4.5: the tie heads' seats stay inside the collar (review K10; was 3.0)
TIE_SINK = 4.0                # the head's seat under the collar's face: the head is flush with the centring recess' floor, the tip ends 0.6 mm inside the cap's outer face (second review S9: was 0.2)
GROOVES = [90, 210, 330]
MOUNT_BOSS_D = 62.0           # through the belt cover's hole of 66

# --- drive: both set-ups on one slot (TLT-11) ---
SETUPS = {"7.5:1": (120, 320), "6.5:1": (104, 300)}   # teeth, belt length; both belts in STOCK. The second set-up was 6.25:1 (100T) until S1-27: under an axis of 130.0 a 100T runs on a 290, which no shop stocks,
#   or on a 280 with a slot of 15.6 (the jack and the cable route fail); 104T on the 300 runs 0.19 from the 120T on the 320, so the slot of S1-23 serves both and the arm does not change
STOCK = (280, 300, 320)       # closed GT2 belts, 6 mm wide, a normal shop sells (TinyTronics, looked up 2026-12-09). Owner, 2026-12-09: bought parts in standard sizes only, the layout follows the part
TRAVEL = 1.5                  # tension travel beyond each nominal centre distance
SLACK = 1.0                   # and this much nearer the axis than the shortest, to lay the belt on (second review B11; was 0.5)
MOTOR_STALL, EFFICIENCY, UNBALANCE = 0.45, 0.9, 1.5   # N·m, -, N·m (A1, A3). 0.45: the 17HS15-1504S1 (S1-32, MOTOR6 below; it was 0.42)
MOTOR_WALL, MOTOR_SCREW = 3.0, 6.0   # what is left of the front wall under a motor screw's head; M3 x 6: 3 mm in the motor
MOTOR_SCREW_X = 15.5          # NEMA 17: holes on a 31 mm square
TOOL_TILT = 0.0               # every key reaches its screw with the mount level and the bracket out of the clamp

# --- the arm's box (TLT-37) ---
BOX_WALL, BOX_BACK, BOX_CHAMFER = 3.0, ARM_BACK - (y_of(MOTOR_FACE) + MOTOR_LEN + MOTOR_BACK), 1.9   # sides; back 2.7; outer back corners: 1.7 mm is left beside the sensor's well
BOX_HALF = MOTOR_SQ / 2 + MOTOR_LANE + BOX_WALL      # 24.65
WIRE_LANE = 3.4               # beside the motor on the east side only: its four leads run down here to the notch (second review K1)
BOX_EAST, BOX_CHAMFER_E = MOTOR_SQ / 2 + WIRE_LANE + BOX_WALL, 4.8   # so the east wall stands at 27.55; the calculation takes the box as 2 x BOX_HALF wide, the narrower
ROOF_RISE = 1.2               # the motor room's roof is a gable of 50 degrees (48 on its wider east side), its ridge at BOX_Z[1]: the arm prints standing, with no bridge over the room
MOTOR_ROOF = 63.0             # the gable's eaves: 1.45 mm over the motor at the slot's upper end
BOX_Z = (FOOT_TOP, MOTOR_ROOF + ROOF_RISE * (MOTOR_SQ / 2 + MOTOR_LANE))   # the box's walls stand on the sole; the gable's ridge at 88.98: solid above
SLIT_W = 6.5                  # the slit in the front wall for the motor's shaft, from the box's lower end up
HOOD_HALF, HOOD_WALL, HOOD_T = 19.5, 2.8, (51.5, 54.0)   # the hood round the motor's pulley and the lower motor screws: half width inside, walls, its front wall
HOOD_TOP = 52.0               # its roof's top: the 16T's flange is 2 mm under the roof at the slot's upper end
KEY_NOTCH = (4.4, 26.0)       # in the hood's front wall under each lower motor screw, open below: width, and up to this height. A straight key through the bay
WIRE_NOTCH = (8.0, 22.0, (57.0, 65.0))   # in the box's east wall, open below: the motor's wires are laid in before the sole goes on. Width along y, height to, and where
J_MIN, CLOSED_MIN = 250000.0, 0.80
BEARING_SEAT_Z = H - 21.0     # the bearings' seats start here: the top of "between the foot and the bearings"
_C = [belts.center_distance(b, 16, t) for t, b in SETUPS.values()]
_UP, _LOW = H - (min(_C) - SLACK), H - (max(_C) + TRAVEL)            # the motor's axis at the two ends of its slot: 40.40 and 35.57
# Every opening through the box's wall between the sole and the bearings (TLT-37): name, from z, to z, width, what closes it, and
# whether it counts as open: True for every opening that is not closed by material printed in one piece with the box
OPENINGS = [
    ("the lower end, where the motor goes in", BOX_Z[0], BOX_Z[0], 43.3, "the sole, bolted on: the box's end, not an opening in its wall", False),
    ("slit for the motor's shaft, front wall", BOX_Z[0], _UP + SLIT_W / 2, SLIT_W, "the hood, printed with the box", False),
    ("two T-slots for the lower motor screws, front wall", BOX_Z[0], _UP - MOTOR_SCREW_X + 3.2, 6.4, "the same hood, printed with the box", False),
    ("two key notches in the hood's front wall, to the lower motor screws", BOX_Z[0], KEY_NOTCH[1], KEY_NOTCH[0], "nothing: they lead into the bay, which a screwed lid closes", True),
    ("notch for the motor's wires, east wall", BOX_Z[0], WIRE_NOTCH[1], WIRE_NOTCH[0], "the sole below it and a groove under the arm: screwed, so it counts", True),
    ("two slots for the upper motor screws, front wall", _LOW + MOTOR_SCREW_X - 1.7, _UP + MOTOR_SCREW_X + 1.7, 3.4, "the screws; behind them the belt's room, which a screwed cover closes", True),
]
# the sensor's wires leave the well on the arm's outside, in a groove 5 mm deep in the 23 mm outer wall: no opening in the box
FOOT_HEAD = 6.5               # the foot screws' seats: M3 x 12 DIN 912 in a counterbore from the sole's top, 5.5 mm in the flange, a 2.5 mm key (TLT-02)
# the joint of sole and arm (O7): M3 DIN 7991 from below into inserts in the arm, heads flush in the sole's underside, none under the boss
JOINT = [(41.0, 32.3), (-41.0, 32.3), (41.0, 45.5), (-41.0, 45.5), (32.2, 76.5), (32.2, 87.5), (-29.3, 62.0), (-29.3, 87.5)]
JOINT_SCREW = 20.0            # M3 x 20: 13.4 mm of sole, 6.6 in the arm's insert
PINS, PIN_D, PIN_L = [(40.75, 38.9), (-40.75, 38.9)], 4.0, 8.0   # two loose printed pins locate it, 81.5 mm apart, 2.1 mm of wall on either side of each: the screws do not

# --- stops (TLT-08) ---
STOP_RIM_R = (46.0, 56.0)     # the arm's rim round the upper half of the pulley; the mount's finger runs over its face
STOP_RIM_T = (32.5, 38.0)
STOP_BLOCK_T = (38.0, 46.2)   # a block: from the rim's face to 0.3 mm under the belt cover, so the cover's halves slide out over it (second review B7)
STOP_TAB_R = 47.5             # the finger: 1.5 mm from the belt's enclosure and the cover's edge (review K11)
STOP_TAB_GAP = 1.5            # and from the rim's face
STOP_PCD_R = 51.0
STOP_TAB_HALF, STOP_BLOCK_HALF = 9.0, 13.0   # degrees. The finger is 16.1 x 8.5 mm at r 51.75 (first pass: 14.2 x 8.0)
STOP_SETTINGS = [30, 45, 60, 75, 90]

# --- cables (TLT-04, TLT-25, TLT-36, TLT-39) ---
PLUG = (12.5, 5.75, 9.8)      # JST XHP-4 housing: width and thickness from PAN-11 (13.8 across); 9.8 along its wires is from
#   memory of JST's drawing: neither build_pan.py nor pan-build.md gives a length
WIRES = (6.0, 5.75)           # beside the sixth plug: the 20 wires of the five cables already through, 1.3 mm each (ASSUMED)
PAIR = (28.0, 13.0, 7.0)      # ASSUMED: a mated wire-to-wire pair with its latch; its wires leave at both ends of the 28 mm
CHANNEL = (24.0, 7.0)         # in the sole's underside, from the pan bore north: width, height above the flange. The roof over it is 10.0 mm: the plug turns from the bore into it under that roof
CHANNEL_N = (14.5, 8.0)       # between the two north foot screws, where the foot is thick: the plug rises here into the bay
BAY_Y = (12.4, 14.8, 28.0)    # the bay block: its lid's outer face, 3 mm from the swing; the room behind the lid
BAY_X, BAY_Z = 42.6, (FOOT_TOP, 48.0)   # the bay's room: its floor is the sole, its roof the lid's upper leg
BLOCK_HALF, BLOCK_TOP = 45.0, 48.0
DUCT = (7.0, 6.0)             # the groove under the arm for the motor's wires, open below until the sole is on: width, height
DUCT_X = 29.5                 # its west side: along the box's east wall and through the block into the bay
CABLE_D = (5.0, 8.0)          # what the mount's cable clamp holds (TLT-36)
PORT_MAX = 80.0               # TLT-36: the clamp within this of the camera's port side


def centres(teeth, belt):
    return belts.center_distance(belt, 16, teeth)


def box_j():
    """Torsion constant of the box's closed wall (Bredt, one cell, wall mid-lines), above the motor and where the motor's
    shaft slits the front wall. There the cell runs round the hood: its walls counted HOOD_WALL thick although they stand
    in the solid of the bay block for most of their height, so this is a lower bound. Screw slots are not counted."""
    w = 2 * BOX_HALF - BOX_WALL
    back = ARM_BACK - BOX_BACK / 2
    front = WALL_I[1] - MOTOR_FACE          # 6 mm from the sole to the gable's ridge
    d = back - (y_of(WALL_I[1]) + front / 2)
    out = {"above the motor": 4 * (w * d) ** 2 / (2 * d / BOX_WALL + w / front + w / BOX_BACK)}
    front = WALL_I[1] - MOTOR_FACE
    d = back - (y_of(WALL_I[1]) + front / 2)
    hw, hd = 2 * HOOD_HALF + HOOD_WALL, (HOOD_T[0] + HOOD_T[1]) / 2 - (WALL_I[1] - front / 2)
    out["at the motor's shaft"] = 4 * (w * d + hw * hd) ** 2 / (2 * d / BOX_WALL + (w - hw) / front + w / BOX_BACK + (2 * hd + hw) / HOOD_WALL)
    return out


def closed():
    """Share of the height between the sole and the bearings' seats over which the box's wall is closed. Second figure, the one
    TLT-37 and TLT-41 ask: every opening counts except those closed by material printed in one piece with the box (the
    shaft's slit and the T-slots, behind the hood). First figure: the same without the screws' slots and key notches,
    openings up to 4.5 mm wide."""
    span = BEARING_SEAT_Z - BOX_Z[0]

    def covered(rows):
        zs = sorted((max(a, BOX_Z[0]), min(b, BEARING_SEAT_Z)) for a, b in rows if b > a)
        total, end = 0.0, BOX_Z[0]
        for a, b in zs:
            total, end = total + max(0.0, b - max(a, end)), max(end, b)
        return 1 - total / span
    return covered([(o[1], o[2]) for o in OPENINGS if o[5] and o[3] > 4.5]), covered([(o[1], o[2]) for o in OPENINGS if o[5]])


def loops(up):
    """The two loops, as points: (the 16 wires of TLT-25, the camera's cables of TLT-36), with the mount at +90 degrees
    (up) or -90. Each is one cable: its fixed end is tied where both ends of travel are equally far, so the two
    drawn shapes mirror each other and have one length."""
    s = 1 if up else -1
    wires = [(-60.5, 40.9, H), (-66.0, 38.0, H + s * 12), (-66.0, 30.0, H + s * 40), (-42.0, 24.0, H + s * 62), (-12.0, 24.4, H + s * 62), (0.0, 24.4, H + s * 45)]
    cam = [(-s * 49.0, 22.0, H - s * 7.0), (-s * 64.0, 22.0, H - 18.0), (-s * 62.0, 27.0, H - 42.0), (-s * 38.0, 29.5, H - 58.0), (-s * 10.0, 29.5, 62.6), (0.0, 29.5, 62.6)]
    return wires, cam


# Wires that lie still, each with the step of the build notes in which it is laid (TLT-42, second review K1): name, diameter,
# the parts that are there at that step (prefixes), and its legs: from, to, and the way the hand brings it in. The check sweeps
# each leg back along that way and wants it free of the parts that are there.
E, U, D, N = (1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0)
RUN_X = 31.75                 # where the 16 wires pass between the belt's enclosure and the bay lid's ear, on the block's top
NOTCH_X = (22.4, 32.4)        # in the rear edge of the bay lid's upper leg, on either side: open to the rear, so no wire is threaded (second review S7)
WIRE_RUNS = [
    ("motor", 3.0, "step 2: the motor is in the arm, the arm lies on its back, the sole is not on yet", ("print_tilt_arm", "ref_tilt_motor"),
     [((22.85, 88.0, 38.0), (22.85, 72.0, 21.0), D), ((22.85, 72.0, 21.0), (22.85, 61.0, 19.5), D), ((22.85, 61.0, 19.5), (32.5, 61.0, 19.5), D),
      ((32.5, 61.0, 19.5), (32.5, 40.0, 20.0), D), ((32.5, 40.0, 20.0), (32.5, 26.0, 20.0), D), ((32.5, 26.0, 20.0), (32.5, 21.0, 30.0), D)]),
    # the sensor's wires: out of the well, down the arm's east wall, over the upper motor screw's bump and down in front of the hood into the bay
    ("sensor", 3.5, "step 9: everything is on but the sensor's lid and the bay's lid", ("print_tilt_", "koop_tilt_", "ref_tilt_motor", "ref_tilt_belt"),
     [((23.4, 94.0, H - 3.46), (29.6, 94.0, H - 10.87), N), ((29.6, 94.0, H - 10.87), (30.4, 91.0, 108.0), E), ((30.4, 91.0, 108.0), (30.4, 88.2, 100.0), E), ((30.4, 88.2, 100.0), (30.4, 88.2, 69.5), E),
      ((30.4, 88.2, 69.5), (30.4, 57.0, 68.0), E), ((30.4, 57.0, 68.0), (29.0, 37.0, 68.0), E), ((29.0, 37.0, 68.0), (29.0, 32.0, 68.0), E), ((29.0, 32.0, 68.0), (30.6, 29.5, 60.0), U), ((30.6, 29.5, 60.0), (30.6, 25.0, 54.0), U), ((30.6, 25.0, 54.0), (30.6, 25.0, 40.0), U)]),
    ("16 wires", 6.0, "step 12: the mount is on; the bay's lid goes on after them", ("print_tilt_", "koop_tilt_", "ref_tilt_motor", "ref_tilt_belt"),
     [((-25.4, 24.8, 40.0), (-25.4, 24.8, 53.6), U), ((-25.4, 24.8, 53.6), (-25.4, 29.5, 53.6), U), ((-25.4, 29.5, 53.6), (-RUN_X, 30.9, 53.5), (-1, 0, 1)), ((-RUN_X, 30.9, 53.5), (-RUN_X, 36.0, 51.5), (-1, 0, 1)), ((-RUN_X, 36.0, 51.5), (-RUN_X, 45.5, 51.5), (-1, 0, 1)),
      ((-RUN_X, 45.5, 51.5), (-52.0, 45.0, 64.0), (-1, 0, 1)), ((-52.0, 45.0, 64.0), (-62.0, 41.0, 98.0), (-1, 0, 0)), ((-62.0, 41.0, 98.0), (-60.5, 40.9, H), (-1, 0, 0))]),
]
PAIRS_AT = [(sx * 16.0, z) for z in (29.0, 36.5, 44.0) for sx in (-1, 1)]   # six pairs in the bay: two columns, three high, their wires leaving at both ends (second review B8)
LENS = (90.0, 25.0, 94.0)     # TLT-24: a lens of 90 mm, from 25 to 94 mm ahead of the tilt axis (its rim then stays inside the swing), its side flush with the camera's near side
CAMERA = (125.0, 120.0, 60.0, 35.0)   # ASSUMED, for the hand's room only: wide, long, its base this far below the tilt axis, its top above


def length(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def figures():
    f = {}
    for name, (teeth, belt) in SETUPS.items():
        c = centres(teeth, belt)
        f[name] = (c, belts.teeth_in_mesh(c, 16, teeth), MOTOR_STALL * teeth / 16 * EFFICIENCY / UNBALANCE)
    cs = [v[0] for v in f.values()]
    f["slot"] = (min(cs) - SLACK, max(cs) + TRAVEL)                    # motor axis below the tilt axis
    f["motor_bottom"] = H - f["slot"][1] - MOTOR_SQ / 2             # above the flange's face
    f["width"] = [ARM_BACK - CAMERA_Y + w for w in CAMERA_W]
    f["com_off_pan"] = [abs(CAMERA_Y - w / 2) for w in CAMERA_W]
    f["corner_r"] = max(math.hypot(ARM_BACK, BOX_HALF - BOX_CHAMFER), math.hypot(ARM_BACK - BOX_CHAMFER, BOX_HALF),
                        math.hypot(ARM_BACK, BOX_EAST - BOX_CHAMFER_E), math.hypot(ARM_BACK - BOX_CHAMFER_E, BOX_EAST))
    f["tighten"] = sorted(c + d for c in cs for d in (0.0, TRAVEL))   # where the motor's screws are tightened: belt on and tensioned
    f["swing_full"] = H - FOOT_TOP - SWING_CLR
    f["clamp_port"] = [CAMERA_T + w - MOUNT[1] for w in CAMERA_W]   # the mount's cable clamp to the camera's port side, along the axis
    return f


# --- the fourth pass: form E (specs/modules/tilt.md, "Fourth pass"; owner's sizes of 2026-12-03) ---
R_BASE = 82.5                 # the base's cylinder: the sole's rim and the arm's back (TLT-43 a, b, c)
FORM_XI, FORM_T, FORM_HALF = 9.5, 3.0, 45.0     # the arm's inner face from the pan axis; its wall; its half width and the head's radius
DISC_D, DISC_T, DISC_GAP = 90.0, 17.5, 1.5      # the tilting disc: as wide as the head, 17.5 thick (8 sunk clamp + 5 floor + 4.5 shaft flange; owner, 2026-12-03), a shadow gap before the arm's face
CLAMP_SUNK = 8.0              # the clamp of 14 sits this deep in the disc: its jaws 6 proud, a floor of 8 under it
BRACKET_PROUD, CAMERA_GAP = BRACKET[1] - BRACKET_SUNK, BRACKET_GAP   # 3 + 3: ASSUMED with the bracket, as in the block model
STACK = DISC_GAP + DISC_T + (CLAMP[2] - CLAMP_SUNK) + BRACKET_PROUD + CAMERA_GAP   # 31.0: the arm's face to the camera's near side
MOTOR_HOLD = 0.45             # N·m, the 17HS15-1504S1 of 39 +-1 mm (TLT-09, TLT-14; S1-32, it was the 38 mm motor's 0.42)
COM_MAX4 = (84.0, 97.0)       # TLT-07, fourth pass
Y4_T0 = FORM_XI + WALL_I[1]   # 42.0: world y of t = 0 in the fourth pass


def y4(t):
    return Y4_T0 - t


# Inside the arm, from the face back (form_e.py's proud layout a), world y:
FRONT_WALL = (FORM_XI, y4(WALL_I[0]))            # 9.5 .. 17.5: carries the front 6806 (9.5 .. 16.5), ledge behind it
CLR4 = 1.5                                       # round the pulley and the belt (TLT-31)
BELT_Y = y4(BEARING_I[0] - CLR4 - (PULLEY[1] - PULLEY[0]) / 2)   # 23.45: the belt's plane, as far forward as the clearance allows
BELT_ROOM = (FRONT_WALL[1], BELT_Y + (PULLEY[1] - PULLEY[0]) / 2 + CLR4)   # 17.5 .. 30.4: one slot from the arm's lower end up into the head
PARTITION = (BELT_ROOM[1] + 0.05, BELT_Y + 13.0)  # 30.45 .. 36.45: the motor's wall, 6 thick; the belt's plane is 13 mm before the motor's face (16T on a 24 mm shaft)
MOTOR_Y = (PARTITION[1], PARTITION[1] + MOTOR_LEN)   # 36.45 .. 74.45
CELL_FRONT = PARTITION[0]                        # the arm's closed cell (TLT-37) starts here: partition, two sides, the cylinder's back
DOOR = ((-42.0, 42.0), (FOOT_TOP, 76.0), 2.4)    # the door in the arm's face under the disc (x, z) and its thickness: bay, 16T, motor screws, tension cam behind it
DOOR_LAND = 0.8                                  # the rebate's top is upright over this depth, then 45 degrees: no ledge to print, no knife edge on the door
GABLE_Z = DOOR[1][1] - (DOOR[2] - DOOR_LAND)     # 74.4: the peak of the opening behind the door, where the rebate's sloped top ends
DOOR_WALL = 15.0                                 # behind the door the arm's face is a wall to this y, its opening a gable of 45 degrees with its peak at the door's top: no bridge (TLT-28)
LANE_X = 18.0                                    # the belt's lane behind the door: half width, the upper motor screws (x 15.5) inside it
RIB = 1.6                                        # two ribs on the door's inside wall the lane off from the bay's rooms on either side
BAY4 = ((LANE_X + RIB, FORM_HALF - FORM_T), (FORM_XI + DOOR[2], BELT_ROOM[1]), (FOOT_TOP, DOOR[1][1]))   # each room: x 19.1 .. 42, y 11.9 .. 30.4, z 17 .. 72
CAM_Z, CAM_R, CAM_E = 68.1, 9.0, 2.5             # belt tension: a printed cam over the motor's top, turned from the front behind the door (B2); 5.0 mm of travel
SHAFT_FLANGE = (72.0, 4.5)                       # the shaft's flange, sunk in the disc's back (owner, 2026-12-03): the disc is screwed to it outside the clamp's footprint
# what follows are the fourth pass's details (build_tilt.py builds them, check_tilt.py reads them), world y unless said otherwise
BEARING_F, BEARING_R = (FORM_XI + 1.0, FORM_XI + 8.0), (36.0, 43.0)   # both 6806 go in from the belt's room: the front one against a lip at the arm's face, the rear one against a ledge behind it,
#   so the shaft is held both ways. 25.5 mm centre to centre (TLT-15); the rear one stands 1 mm further back than form_e.py's
PULLEY4 = (BELT_Y - 4.4, BELT_Y + 4.4)           # the tilt pulley, 8.8 wide: 1.55 mm from the front bearing's seat (TLT-31), a 6 mm belt on it
CAP4 = (BEARING_R[1] + 0.6, BEARING_R[1] + 4.6)  # the cap with the magnet in its outer face; the ties' nuts in it
BOARD4 = CAP4[1] + 0.5 + CHIP_H                  # the sensor board's front face with no shim before it: gap 0.5 mm (TLT-19)
WELL4 = BOARD4 + 1.6 + SHIM * SHIMS + 0.1        # the well's floor: board, seven shims, 0.1 to spare
TIES4, TIE4_LEN, TIE4_SEAT = [60, 180, 300], 40.0, FORM_XI - 2.0   # the pan shaft's three ties, turned 30 degrees so the clamp's two screws miss them; M3 x 40, heads in the flange
DISC_SCREWS = [(sx * 30.0, sz * 12.0) for sx in (1, -1) for sz in (1, -1)]   # disc to flange (x, z from the tilt axis): M3 x 10 from the camera's side into square nuts in the flange's back
JOINT4 = [(38.0, 35.0), (-38.0, 35.0), (38.0, 49.0), (-38.0, 49.0), (38.0, 63.0), (-38.0, 63.0), (30.0, 71.0), (-30.0, 71.0)]   # sole to arm, from below: eight, where the arm is solid.
#   The rear pair stands beside the motor's room: a screw behind it (0, 78.9) would break its counterbore out of the rim's chamfer
JOINT4_SCREW, JOINT4_HEAD, JOINT4_HOLE = 16.0, 3.4, 8.0   # M3 x 16 DIN 912: head in a counterbore of 3.4, 10.0 of sole, 6.0 in the arm; the arm's hole is 8.0 deep (third review K1)
PINS4 = [(38.0, 56.0), (-38.0, 56.0)]
DOOR_SCREWS = [(37.5, 21.5), (-37.5, 21.5), (36.0, 66.0), (-36.0, 66.0)]   # (x, z): M3 x 8 DIN 7991 into inserts in two pillars and the gable
STOP4 = ((36.5, 41.5), 4.0, 11.0, 101.0)         # the stop's groove in the arm's face behind the disc: radii, depth, the finger's half angle, the groove's half angle from the top
CHANNEL4 = (15.0, 30.0, 45.0)                    # two cable channels in the sole's underside, one to each bay room: width, degrees from east and west, length from the pan axis
RISE4 = ((22.0, 33.0), (14.5, 28.5))             # where each comes up through the sole into its room (|x|, y)
MOTOR_SINK = 2.0                                 # the motor screws' heads sit this deep in the partition: M3 x 8 DIN 912, 4 mm of wall, 4 in the motor
LANE_E = 4.5                                     # beside the motor on the east side: its leads and the sensor's wires run forward here to the notch in the partition
ROOM_X = (-(MOTOR_SQ / 2 + MOTOR_LANE), MOTOR_SQ / 2 + LANE_E)   # the motor's room: x -21.65 .. 25.65
ROOM_Y = (PARTITION[1], MOTOR_Y[1] + MOTOR_BACK)
DUCT4 = (15.0, 52.0, 5.0)                        # the sensor's wires: a vertical hole from the well down into the motor's room (x, y, diameter)
PAIRS4 = [(s * (LANE_X + RIB + 0.4 + PAIR[2] * (k + 0.5)), 22.9, 40.5) for s in (1, -1) for k in range(3)]   # six pairs standing, three in each room, over the door's lower pillar: centre x, y, z
WIRE_NOTCH4 = (5.15, 27.0)                       # in the partition's east end, open below: width, height above the flange. Both runs pass it, the motor's under the sensor's
WIRE_RUNS4 = [("motor", 3.0, [(23.4, 70.0, 30.0), (23.4, 60.0, 19.6), (23.4, 29.0, 19.6), (27.0, 24.0, 22.0)]),
              ("sensor", 3.5, [(14.0, 52.5, H - 9.0), (DUCT4[0], DUCT4[1], H - 12.0), (DUCT4[0], DUCT4[1], 70.0), (23.6, 50.0, 60.0), (23.6, 38.0, 24.6), (23.6, 29.0, 24.6), (31.0, 24.0, 30.0)])]
HEAT = (1.5, 2.3)                                # the 17HS15-1504S1 (S1-32): A peak a phase, ohm a phase. Loss at full current, sine drive: I^2 R = 5.2 W. ASSUMED that the rated current is the sine's peak:
#                                                  if the driver gives it as rms (the drawing's holding torque is with both phases at the rated current) the loss is twice this (sixth review B5, S4-03)


def form4():
    """The fourth pass's figures and fits, and what the form does not hold yet: [(name, margin mm or None, text)]. A negative margin is a finding."""
    a, out = MOTOR_SQ / 2, []
    slot = figures()["slot"]
    top = (H - slot[1] + a, H - slot[0] + a)                     # the motor's top at the two ends of its slot: 56.72 .. 61.55
    out.append(("camera's centre, 125 / 150 mm", min(m - (w / 2 + STACK - FORM_XI) for m, w in zip(COM_MAX4, CAMERA_W)), "%.1f / %.1f mm off the pan axis (TLT-07: %.0f / %.0f)" % (*(w / 2 + STACK - FORM_XI for w in CAMERA_W), *COM_MAX4)))
    out.append(("motor's far corner", (R_BASE - FORM_T) - math.hypot(a, MOTOR_Y[1]) - MOTOR_BACK, "motor y %.2f .. %.2f, its corner %.1f from the pan axis, the wall's inside at %.1f" % (*MOTOR_Y, math.hypot(a, MOTOR_Y[1]), R_BASE - FORM_T)))
    out.append(("motor over the sole's pocket", H - slot[1] - a - SOLE_BOX_TOP - 0.5, "underside %.2f, pocket %.1f (sole %.1f thick there, least %.0f)" % (H - slot[1] - a, SOLE_BOX_TOP, SOLE_BOX_TOP - SOLE_UNDER, SOLE_BOX_MIN)))
    out.append(("120T and belt in the head", (FORM_HALF - FORM_T) - (120 / math.pi + 1.13) - CLR4, "belt's back r %.1f, the head's inside r %.1f" % (120 / math.pi + 1.13, FORM_HALF - FORM_T)))
    out.append(("pulley and bearing up the belt's slot", (BELT_ROOM[1] - BELT_ROOM[0]) - (PULLEY[1] - PULLEY[0]) - 1.0, "slot %.2f deep; pulley %.1f, bearing 7, cap 4: they go in from the arm's lower end, before the sole" % (BELT_ROOM[1] - BELT_ROOM[0], PULLEY4[1] - PULLEY4[0])))
    out.append(("tension cam's travel", 2 * CAM_E - (slot[1] - slot[0]), "cam r %.1f, eccentric %.1f at z %.1f: reaches the motor's top from %.2f down to %.2f (the motor's top runs %.2f .. %.2f)" % (CAM_R, CAM_E, CAM_Z, CAM_Z - CAM_R + CAM_E, CAM_Z - CAM_R - CAM_E, *top)))
    out.append(("cam's head under the door's upper edge", DOOR[1][1] - (CAM_Z + 2.0), "a 4 mm key straight in at z %.1f; the opening ends at z %.0f, the disc's lower edge is at %.0f" % (CAM_Z, DOOR[1][1], H - DISC_D / 2)))
    out.append(("six pairs in the bay", (BAY4[0][1] - BAY4[0][0]) - 3 * PAIR[2] - 1.0, "two rooms of %.1f x %.2f x %.0f beside the belt's lane, three pairs standing in each (%.0f x %.0f x %.0f, ASSUMED)" % (BAY4[0][1] - BAY4[0][0], BAY4[1][1] - BAY4[1][0], BAY4[2][1] - BAY4[2][0], *PAIR)))
    out.append(("upper motor screws behind the door", LANE_X - (MOTOR_SCREW_X + 2.0), "x %.1f, z %.1f .. %.1f; a 2.5 mm key of 4 mm straight in through the opening (z %.0f .. %.0f), beside the door's ribs" % (MOTOR_SCREW_X, H - slot[1] - MOTOR_SCREW_X, H - slot[0] + MOTOR_SCREW_X, *DOOR[1])))
    out.append(("the same key under the opening's gable", (GABLE_Z - MOTOR_SCREW_X - (H - slot[0] + MOTOR_SCREW_X)) / math.sqrt(2) - 2.0, "the opening is as wide as %.0f - z above z %.0f; the screw's highest place is z %.1f" % (GABLE_Z, GABLE_Z - DOOR[0][1], H - slot[0] + MOTOR_SCREW_X)))
    out.append(("motor's shaft tip to the door", MOTOR_Y[0] - MOTOR_SHAFT - (FORM_XI + DOOR[2]) + 0.8 - CLR4, "tip at y %.2f, the door's inside at %.1f with a dimple of 0.8: %.2f mm, wanted %.1f (TLT-31); a shaft of 22 mm or shorter has it" % (MOTOR_Y[0] - MOTOR_SHAFT, FORM_XI + DOOR[2], MOTOR_Y[0] - MOTOR_SHAFT - (FORM_XI + DOOR[2]) + 0.8, CLR4)))
    out.append(("bearings centre to centre", (BEARING_R[0] + BEARING_R[1] - BEARING_F[0] - BEARING_F[1]) / 2 - 25.0, "front y %.1f .. %.1f, rear %.1f .. %.1f (TLT-15: at least 25)" % (*BEARING_F, *BEARING_R)))
    out.append(("tilt pulley to the front bearing's seat", PULLEY4[0] - BEARING_F[1] - CLR4, "pulley y %.2f .. %.2f, %.2f from the partition" % (*PULLEY4, PARTITION[0] - PULLEY4[1])))
    (g0, g1), gd, fa, ga = STOP4
    force = 3 * MOTOR_STALL * 7.5 / ((g0 + g1) / 2000)
    wide, deep, lever = 2 * math.radians(fa) * (g0 + g1) / 2, g1 - g0 - 1.0, DISC_GAP + (gd - 0.5) / 2
    out.append(("stop finger, bending across layers (TLT-09)", 10.0 - force * lever / (deep * wide ** 2 / 6), "%.0f N at r %.1f on a finger %.1f wide x %.1f deep, %.2f mm from its root: %.1f N/mm2 (limit 10, the disc prints flat so the finger stands); shear %.1f; contact on the filler %.1f N/mm2 (PETG yields at about 45)"
                % (force, (g0 + g1) / 2, wide, deep, lever, force * lever / (deep * wide ** 2 / 6), force / (deep * wide), force / (deep * (gd - 0.5)))))
    # what the form does not hold (negative margins): reported to the owner before the build
    covered = [(YOKE_R * math.cos(math.radians(g)), YOKE_R * math.sin(math.radians(g))) for g in YOKE_ANGLES]
    under = sum(1 for x, v in covered if abs(x) <= CLAMP[1] / 2 + 2.75 and abs(v) <= CLAMP[0] / 2 + 2.75)
    floor = DISC_T - CLAMP_SUNK - SHAFT_FLANGE[1]
    out.append(("the disc's floor under the clamp", floor - FLANGE_MIN,
                "the clamp has threads in its base only (A9): it is screwed on from behind the disc, so the disc cannot go on the shaft by screws under the clamp afterwards (%d of the six on r %.0f lie under it, and the three tie screws). "
                "Screws beside the clamp need a shaft flange of Ø%.0f x %.1f in the disc's back: the floor under the clamp is then %.1f mm (least %.0f, TLT-40). A disc of %.1f keeps %.0f: stack %.1f, camera %.1f / %.1f mm (TLT-07: %.0f / %.0f)"
                % (under, YOKE_R, *SHAFT_FLANGE, floor, FLANGE_MIN, DISC_T + FLANGE_MIN - floor, FLANGE_MIN, STACK + FLANGE_MIN - floor, *(w / 2 + STACK + FLANGE_MIN - floor - FORM_XI for w in CAMERA_W), *COM_MAX4)))
    rim = FORM_HALF - (120 / math.pi + 1.13 + 1.2)
    out.append(("settled (owner, 2026-12-03): no belt cover in the arm's face", None,
                "an opening for the 120T behind the disc leaves a rim of %.1f mm to the head's r %.0f; an M3 insert needs %.1f. No screwed cover fits behind the disc: the face is one piece, pulley, belt, bearings, cap and sensor go in from the arm's lower end, "
                "and the belt's lane opens to the front behind the bay's door (opening %.0f x %.0f)" % (rim, FORM_HALF, 4.0 + 2 * 1.6, DOOR[0][1] - DOOR[0][0], DOOR[1][1] - DOOR[1][0])))
    out.append(("settled (owner, 2026-12-03): motor out", None, "the motor leaves by the arm's lower end only: door 4, the 16T's 2 grub screws, the yoke off the flange 6, the sole off the arm 8, the motor 4: 24 screws, the shaft stays in. "
                "Through the front it would need the partition as a bolted plate of 46 x 50 mm: the closed cell of TLT-37 then hangs on screws"))
    out.append(("belt out", None, "door 4, disc 4, tie screws 3: the shaft comes out to the front, the 120T stays in its slot and is turned by hand while the belt is peeled off it through the door's opening; the yoke stays on the pan"))
    return out


def heat(share):
    """The motor's loss at `share` of its full current and the rise of its room's outer wall over the air, K, at 10 and at 5 W/m2K (ASSUMED film figures, the wall round the
    motor only: the back's arc and the two sides over the motor's height; what spreads into the head, the sole and the pan stage is not counted)."""
    p = HEAT[0] ** 2 * HEAT[1] * share ** 2
    area = (2 * R_BASE * math.asin(FORM_HALF / R_BASE) + 2 * (math.sqrt(R_BASE ** 2 - FORM_HALF ** 2) - CELL_FRONT)) * (MOTOR_ROOF - FOOT_TOP) / 1e6
    return p, p / (10 * area), p / (5 * area)


# --- the fifth pass: the parts enter from the back (specs/modules/tilt.md, "Fifth pass"; a proposal, waits for gate 1) ---
# Form E and its outside stay. Inside, the order along the tilt axis turns round: both bearings in one block at the arm's face, the tilt pulley on the
# shaft's end behind them, the motor under the block with its shaft to the back, on a plate bolted in from the back. The arm's whole back is a lid:
# with it off, pulley, belt, 16T, tension, sensor and the ties' heads are in sight. The fourth pass's names above stay until the build replaces them.
LID_T = FORM_T                                   # the lid: the base's cylinder between the chamfers, r 79.5 .. 82.5, from the sole's top to the head's crown
LID_SCREWS = {"A": 4, "B": 2}                    # A: four countersunk M3 x 8 that show on the back; B: a hook under the head's rim and two screws low (TLT-31: at most four)
LID_BOSS = {"A": [(38.0, 27.0), (-38.0, 27.0), (38.0, 95.0), (-38.0, 95.0)], "B": [(38.0, 27.0), (-38.0, 27.0)]}   # (x, z): inserts in bosses on the side walls, clear of the 120T's way out
CLAMP_SUNK5 = 0.0                                # the clamp stands on the disc's face: its jaw moves freely (K3), the knob needs no scallop
DISC_T5 = CLAMP_SUNK5 + FLANGE_MIN + SHAFT_FLANGE[1]   # 9.5: the floor of 5 under the clamp (TLT-40) over the shaft's flange of 4.5
STACK5 = DISC_GAP + DISC_T5 + (CLAMP[2] - CLAMP_SUNK5) + BRACKET_PROUD + CAMERA_GAP   # 31.0 however deep the clamp sits: the disc thins by what the clamp rises
MOTOR5_Y = (FORM_XI + FORM_T + MOTOR_BACK, FORM_XI + FORM_T + MOTOR_BACK + MOTOR_LEN)   # 13.3 .. 51.3: tail behind the front wall, face and shaft to the back
PLATE5, PLATE5_HALF = (MOTOR5_Y[1], MOTOR5_Y[1] + 4.0), 30.0   # the motor's plate: the motor on its front by four M3 x 8 from behind, the plate on two rails by four M3 x 10 in slots
T16 = (1.0, 7.0, 6.0, 7.0)                       # ASSUMED GT2 16T for a 6 mm belt: flange thickness, width between the flanges, hub, flange radius. Hub and grub screws at the shaft's free end
FACE_BELT5 = PLATE5[1] - PLATE5[0] + CLR4 + T16[0] + T16[1] / 2   # 10.0: the motor's face to the belt's plane (13.0 with the hub at the motor)
BELT5_Y = MOTOR5_Y[1] + FACE_BELT5               # 61.3
PULLEY5, PULLEY5_R = (BELT5_Y - 4.4, BELT5_Y + 4.4), 40.0      # the tilt pulley, 8.8 wide, behind the rear bearing; its flanges' radius (ASSUMED, printed)
BEARING5_F, BEARING5_R = (FORM_XI, FORM_XI + 7.0), (PULLEY5[0] - CLR4 - 7.0, PULLEY5[0] - CLR4)   # 9.5 .. 16.5 from the camera's face, 48.4 .. 55.4 from the back: each pressed against
#   its side of the rib between them with a draw bar, and driven out by a punch through the other's bore (the rib's bore leaves the rings free)
RIB5_BORE = 36.0
TIE5 = 60.0                                      # three M3 x 60 from the back: heads in the pulley's hub, nyloc nuts captive in the shaft flange's front. No spacer between the inner
#   rings: the ties draw them together against the rib, so they set the axial play (TLT-16, review B1); the pulley drives by the shaft's grooves (TLT-13)
MAGNET5 = PULLEY5[1] + 1.0                       # the magnet's face: in a plug in the shaft's end, 1 mm proud of the pulley (no cap)
BOARD5 = MAGNET5 + 0.5 + CHIP_H                  # the board's front at a gap of 0.5; five shims behind it open the gap to 3.0 (TLT-19)
BRIDGE5 = (BOARD5 + 1.6 + 5 * SHIM, BOARD5 + 1.6 + 5 * SHIM + 2.4)   # the sensor's bridge: a V from two bosses on the side walls up to the axis, two M3 x 8 and two pins
BRIDGE5_FEET = [(12.0, 81.5), (-12.0, 81.5)]     # (x, z): two posts of 7 mm from the bearings' block back to the bridge, inside the belt's loop under the 120T. On the side walls
#   (x 38, the layout's first place) the lid's inside is at y 69.8, in front of the bridge's plane: no flat bridge reaches them
POST5_D = 7.0
JOINT5 = [(s * 38.0, y) for y in (16.0, 35.0, 49.0, 63.0) for s in (1, -1)]   # sole to arm: JOINT4 without its rear pair, which stood in the wall that is now the lid, and with a
#   pair at the front, where the door's opening was
BAY5 = ((25.0, FORM_HALF - FORM_T), (FORM_XI + FORM_T, MOTOR5_Y[1]), FOOT_TOP)   # a room either side of the motor (x, y, floor), entered from the back beside the plate
FIN5 = (PLATE5_HALF + 0.5, 1.6)                  # two fins from the rails back to the lid, as high as the motor's room: wires on their outside, belt and 16T inside (B6)
RISE5, SKIN5 = ((25.5, 32.5), (13.5, 27.5)), 0.6  # where the plugs come up into each bay (|x|, y): beside the rail and clear of the joint's flange along the side wall (x 33.5 on), so the
#   flange runs unbroken from the face back and the arm prints lying on its face; a skin under channel and hole outside the boss (B7)
PORT5 = (33.5, 30.0, 10.0)                       # the camera's wires leave the east bay through the arm's face: x, z, diameter. The bay's door is gone
CHANNEL_ROOF5 = 6.0                              # least roof over the cable channel where the skin closes it (owner's knob, fifth pass): form_e.py --back, line "TLT-40 roof over the cable channel"
OPENINGS5 = [("the arm's back", "84 wide from the sole's top to the head's crown", "the lid, hooked under the head, two M3 low; it carries nothing in the calculation"),
             ("wire port in the arm's face", "Ø10 at x 33.5, z 30", "a printed grommet round the camera's cable; open"),
             ("two rise holes through the sole into the bays", "14 x 10 each", "nothing: they lie under the bays, inside the arm"),
             ("front bearing's seat in the arm's face", "Ø42", "the bearing itself, behind the disc"),
             ("hole for the motor's leads over the east rail", "6 x 6", "nothing: inside the arm")]
FOOT_NORTH = (12.5, 21.65)                       # the two foot screws under the arm (|x|, y): under the motor in this layout
KEY_ARM = 18.0                                   # ASSUMED: the short arm of a 2.5 mm L-key


def over_flange(c, teeth, belt_r=T16[3] + 1.13):
    """Belt length needed to lie on the tilt pulley and over the 16T's flange at centre distance c (fourth review K2: its radius 7 + 1.13)."""
    big = teeth * 2 / (2 * math.pi)
    d = big - belt_r
    return 2 * math.sqrt(c * c - d * d) + math.pi * (big + belt_r) + 2 * d * math.asin(d / c)


def fit_centre(teeth, belt):
    """The largest centre distance at which the belt goes over the 16T's flange without stretch."""
    lo, hi = teeth / math.pi, centres(teeth, belt)
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if over_flange(mid, teeth) < belt else (lo, mid)
    return lo


SLOT5 = (min(fit_centre(t, b) for t, b in SETUPS.values()) - 0.3, max(centres(t, b) for t, b in SETUPS.values()) + TRAVEL)   # the plate's travel, motor axis below the tilt axis
CAM5_E = 4.5                                     # the tension cam on the east rail, its hex to the back
ROOF5 = H - SLOT5[0] + MOTOR_SQ / 2 + 1.45       # the motor room's eaves; a gable above them, as the third pass's (no bridge)
RIDGE5 = ROOF5 + MOTOR_SQ / 2 + MOTOR_LANE       # solid above: the bearings' block

# --- the fifth pass's details: what the layout above left open. Each is a knob (TLT-40) with its reason; build_tilt.py builds them, check_tilt.py and the notes read them ---
# The arm prints lying on its face: every room is a pocket that opens upward, the bearings' bores stand upright (the spec's open point "lying printed bores"),
# and the head's shell over the pulley's room is a standing wall, not a ceiling. What hangs then is named in tilt-build.md.
LID_W5, SEAM5 = 43.6, 0.4                        # the lid's half width at the seam and the seam, as the block model (build_form_e.py)
INNER5 = FORM_HALF - FORM_T                      # 42: the side walls' inside
RAIL5 = (MOTOR_SQ / 2 + MOTOR_LANE, BAY5[0][0])  # 21.65 .. 25: the wall between the motor's room and each bay, 3.35 thick
RAIL5_END = (FIN5[0] + FIN5[1], 41.0)            # its thick end, to |x| 32.1 from y 41 back, under a gusset of 45 degrees: 5.1 mm round each of the plate's inserts
PLATE5_Z, PLATE5_DIP = (-18.5, 21.0, 23.0), 0.7  # the plate from the motor's axis: lower edge of its ears, upper edge, top of its lug; and the dip between the ears that holds the lower motor screws' countersinks.
#   The upper edge is a knob: the belt pulls the motor up, so its screws bear on the plate above their holes; at 19 that was 1.8 mm above the upper pair (check_print.py), at 21 it is 3.8. The lower edge is held by the sole: 2.0 below the lower pair
PLATE5_SCREW = (26.0, 11.0)                      # the plate's four screws: |x|, and above and below the middle of the slot; slots of 3.4 x (travel + 3.4) in the plate
MOTOR_MID5 = H - (SLOT5[0] + SLOT5[1]) / 2       # the motor's axis at the middle of the slot
CAM5 = (70.5, 8.0, 5.0, 12.0)                    # the cam: its pin's z in the block's rear face (inside the belt's loop, over the 16T), disc radius, pin diameter and length. The plate's lug
#   stands under it. Larger does not fit: its sweep must stay under the 120T's flange and between the bridge's posts. A 4 mm hex in the disc's middle, to the back
FLANGE5 = (33.5, 26.0)                           # the joint's flange along each side wall's foot, from |x| 33.5 up to z 26: JOINT5's inserts and the two pins stand in it
PINS5 = PINS4                                    # (+-38, 56)
MOTOR_DIAG = 54.0                                # the motor across its chamfered corners (ASSUMED until the owner measures his motor)
POCKET5 = (MOTOR_DIAG / math.sqrt(2) - MOTOR_SQ / 2 + 0.5, PLATE5[1] + 0.3)   # the pocket under the motor follows its chamfered corners: flat to |x| 17.53, then 45 degrees up to the sole's top; back to y 55.6
LID_BLOCK5, LID_INSERT5 = (FIN5[0], 31.5, 57.0), 6.0     # the lid's two bosses: a block from the fin to the side wall up to z 31.5, from y 57 back, on 45 degrees; insert hole 6.0 deep along the screw
HOOK5 = (13.0, 41.6, 40.5, 37.4, 8.5 * math.sin(math.radians(15.0)))   # the hook (lid B): half angle of the tongue, the bead's radius, the lip's, the tongue's underside, and how far the tongue's tip,
#   8.5 mm before the lid's upper edge, drops with the lid leaning 15 degrees about that edge
CHANNEL5, CHANNEL5_RAMP = (15.0, 30.0, 36.0), (23.6, 29.0)   # the cable channels: width, degrees from east and west, length from the pan axis; and where the roof climbs
CHANNEL5_TOP = (CHANNEL[1], SOLE_UNDER + SKIN5 + PLUG[1] + 0.75)   # 7.0 on the flange (the roof 10, 6.9 under the motor's pocket), 10.7 over the skin
PAIRS5 = [(s * (INNER5 - 0.5 - PAIR[2] / 2), 36.8, FLANGE5[1] + 0.5 + PAIR[1] * (k + 0.5)) for s in (1, -1) for k in range(3)]   # centre x, y, z: on edge against the side wall
CONNECTOR5 = "sized on a mated 4-pole in-line pair of the JST SM kind, from memory: measure the chosen type before buying"
TIE_POST5 = (30.0, 42.0, 10.0)                   # TLT-36 inside: a post in the east bay behind the port (x, z, length from the front wall); the camera's cable is tied to it
DISC_TIE5 = (40.5, (-20.0, -38.0))             # TLT-25, TLT-36 on what tilts: two holes of 3.5 through the disc's rim (radius, degrees from +x), a groove between them in its back, for a tie-wrap
WIRE_RUNS5 = [("motor's leads", 3.0, [(21.4, 30.0, 63.3), (27.5, 30.0, 63.3), (29.5, 34.0, 56.0), (34.3, 40.0, 46.0)]),
              ("sensor's wire", 3.5, [(13.5, 70.6, H), (20.0, 70.6, 112.0), (26.0, 69.8, 90.0), (28.0, 69.0, 78.0), (34.5, 68.0, 78.0), (37.0, 62.0, 66.0), (37.0, 52.0, 60.0)])]
HOOK5_BREAK = 0.5                                # the bead's rear corner is broken this much: swinging shut about the lid's upper edge, the square corner met the lip by 0.1 mm at 10 degrees (check_tilt.py)
PLUG_POSE5 = (34.0, 23.8)                        # how a plug climbs from the flange over the skin's edge (TLT-39): its lean and where its tail's lower corner is, from the pan axis
KEY_LONG, KEY_RELIEF5 = 56.0, (68.5, 42.0)        # the long arm of a 2.5 mm L-key (ASSUMED: ISO 2936); the motor room's roof lifted to this z, back to this y, so that key stands in a north foot screw and turns:
#   with its short arm in the screw the long arm swings 52 degrees between rail and fin (check_tilt.py), and a hex needs 60
SCREWS5 = [  # name, size, count, where it bears and how much thread holds
    ("foot", "M3 x 12 DIN 912", 6, "head on z %.1f in the sole, 5.5 mm in the pan flange's inserts" % FOOT_HEAD),
    ("joint, sole to arm", "M3 x 16 DIN 912", 8, "head sunk %.1f in the sole's underside, 10.0 of sole, 6.0 in an insert of 5.7; the hole is %.1f deep" % (JOINT4_HEAD, JOINT4_HOLE)),
    ("disc to the shaft's flange", "M3 x 10 DIN 7991", 4, "flush in the disc's face, 5.0 of floor, through a square nut DIN 562 (1.8) in the flange, its tip 0.5 proud of the flange's back"),
    ("clamp to the disc", "1/4\"-20 x 3/8\" button head", 2, "head on the floor's back in the flange, 5.0 of floor, 4.5 in the clamp's base (ASSUMED deep enough: fit test)"),
    ("ties", "M3 x %.0f DIN 912" % TIE5, 3, "head on the pulley's web (3.0 thick), through pulley and shaft, the whole of a nyloc nut (4.0) in the flange's front"),
    ("motor to its plate", "M3 x 8 DIN 7991", 4, "flush in the plate's back, 4.0 of plate, 4.0 in the motor (tapped 4.5 MIN, the 17HS15-1504S1's drawing)"),
    ("plate to the rails", "M3 x 10 DIN 912", 4, "head on the plate, 4.0 of plate, 6.0 in an insert of 5.7; hole 8.0 deep"),
    ("sensor bridge", "M3 x 8 DIN 7991", 2, "flush in the bridge's back, 2.4 of bridge, 5.6 in an insert in each post's end"),
    ("lid", "M3 x 8 DIN 7991", 2, "flush in the lid, 3.0 of lid, 5.0 in an insert of 5.7; hole %.1f deep" % LID_INSERT5),
]


def channel_roof5():
    """The thinnest roof over a cable channel, mm: the sole's top, or the floor of the motor's pocket where the channel passes under it, less the channel's top there."""
    cw, ca, cl = CHANNEL5
    c, sn, worst = math.cos(math.radians(ca)), math.sin(math.radians(ca)), 99.0
    for i in range(0, int(cl * 20) + 1):
        t = i / 20
        top = CHANNEL5_TOP[0] + (CHANNEL5_TOP[1] - CHANNEL5_TOP[0]) * min(1.0, max(0.0, (t - CHANNEL5_RAMP[0]) / (CHANNEL5_RAMP[1] - CHANNEL5_RAMP[0])))
        for j in range(-30, 31):
            x, y = t * c - j / 60 * cw * sn, t * sn + j / 60 * cw * c
            flat = POCKET5[0]
            above = max(SOLE_BOX_TOP, SOLE_BOX_TOP + abs(x) - flat) if (abs(x) < flat + FOOT_TOP - SOLE_BOX_TOP and FORM_XI + FORM_T <= y <= POCKET5[1]) else FOOT_TOP
            worst = min(worst, above - top)
    return worst


def heat5(share):
    """B5, an estimate: the motor's loss at `share` of its full current; the rise of the arm's outer wall round its room over the air at 10 and at 5 W/m2K, and of the motor's case
    over that wall through the still air of its closed room at 5 W/m2K. ASSUMED: HEAT's motor, those film figures, the wall round the room only (face, two sides and the lid over the
    room's height), nothing counted for what spreads into the head, the sole and the plate."""
    p = HEAT[0] ** 2 * HEAT[1] * share ** 2
    h = ROOF5 - FOOT_TOP
    wall = (2 * FORM_HALF + 2 * (math.sqrt(R_BASE ** 2 - FORM_HALF ** 2) - FORM_XI) + 2 * R_BASE * math.asin(FORM_HALF / R_BASE)) * h / 1e6
    case = (4 * MOTOR_SQ * MOTOR_LEN + 2 * MOTOR_SQ ** 2) / 1e6
    return p, p / (10 * wall), p / (5 * wall), p / (5 * case)


ORDER5 = [
    "sole to arm from below: eight M3 x 16 and two pins (bench, once)",
    "front 6806 from the camera's face, rear 6806 from the back, each against the rib with a draw bar through both seats",
    "clamp on the disc from behind (two 1/4\"), three nyloc nuts and four square nuts in the shaft's flange, shaft in from the front, disc on its flange (four M3 x 10 into the square nuts)",
    "head on the pan: six M3 x 12; the two under the arm by L-key in the motor's empty room, its long arm in the screw, its short arm turning under the relieved roof. Plugs up into the bays, mated in the open, laid in",
    "motor on its plate on the bench (four M3 x 8), 16T on with its hub outward; plate in from the back onto the rails, four M3 x 10 loose, at the top of its slots; leads over the east rail into the bay",
    "120T with the belt round it onto the shaft's end, the belt over the 16T's free end (slot's top: it clears the flange by calculation)",
    "three M3 x 60 through pulley and shaft into the flange's nuts: drawn up until the play is gone; magnet plug in the shaft's end",
    "cam turned until the belt is tight, the plate's four screws tightened",
    "sensor bridge with board and shims in its slot: two M3 x 8 onto the two posts, a collar round each post locating it; its wire through the east fin's notch and down outside the fin into the bay",
    "lid: A four M3 x 8, or B hooked under the head and two M3 x 8",
]


def screws5(v):
    """Screws out for each service with the head on the pan, lid variant v; what is only slackened is named, not counted."""
    n = LID_SCREWS[v]
    return {"sensor out": (n + 2, "lid, bridge; the belt is not touched (TLT-19)"),
            "belt out": (n + 2, "lid, bridge; the plate's four screws slackened and the cam turned back"),
            "motor out": (n + 4, "lid, plate; the belt lifted off the 16T first, the bridge stays"),
            "axial play": (n + 2, "lid, bridge; then the three ties' heads"),
            "head off the pan": (n + 4 + 6, "lid, plate with the motor, six foot screws: the two north ones lie under the motor")}


def form5():
    """The fifth pass's layout: [(name, margin mm or None, text)]. A negative margin is a finding for the owner, not something to tune away."""
    a, out = MOTOR_SQ / 2, []
    lid = lambda x: math.sqrt((R_BASE - LID_T) ** 2 - x * x)     # the lid's inside at x
    out.append(("clamp on the disc's face", min(m - (w / 2 + STACK5 - FORM_XI) for m, w in zip(COM_MAX4, CAMERA_W)),
                "sunk %.0f: disc %.1f, stack %.1f, camera's centre %.1f / %.1f mm (TLT-07: %.0f / %.0f). Sunk 4: disc 13.5; sunk 8: disc 17.5; the stack is %.1f in all three, the floor under the clamp %.0f"
                % (CLAMP_SUNK5, DISC_T5, STACK5, *(w / 2 + STACK5 - FORM_XI for w in CAMERA_W), *COM_MAX4, STACK5, FLANGE_MIN)))
    out.append(("front wall before the motor's tail", MOTOR5_Y[0] - MOTOR_BACK - FORM_XI - FORM_T, "wall %.1f .. %.1f, motor %.1f .. %.1f, plate to %.1f, belt at %.1f, pulley %.1f .. %.1f" % (FORM_XI, FORM_XI + FORM_T, *MOTOR5_Y, PLATE5[1], BELT5_Y, *PULLEY5)))
    out.append(("120T's rear flange to the lid", lid(PULLEY5_R) - PULLEY5[1] - CLR4, "flange r %.0f at y %.1f, the lid's inside there at %.2f: the whole chain from the arm's face has this much to spare" % (PULLEY5_R, PULLEY5[1], lid(PULLEY5_R))))
    out.append(("120T out through the open back", (FORM_HALF - FORM_T) - 1.0 - PULLEY5_R, "the opening is %.0f wide less a ledge of 1.0 either side for the lid" % (2 * (FORM_HALF - FORM_T))))
    out.append(("bearings centre to centre", sum(BEARING5_R) / 2 - sum(BEARING5_F) / 2 - 25.0, "front y %.1f .. %.1f, rear %.1f .. %.1f: %.1f mm (TLT-15: at least 25; the fourth pass had 25.5)" % (*BEARING5_F, *BEARING5_R, sum(BEARING5_R) / 2 - sum(BEARING5_F) / 2)))
    out.append(("belt to the block and the plate", PULLEY5[0] + 1.4 - max(BEARING5_R[1], PLATE5[1]) - CLR4, "belt y %.1f .. %.1f (TLT-11: 1.5 from fixed parts)" % (BELT5_Y - 3, BELT5_Y + 3)))
    out.append(("motor's shaft tip to the lid", lid(2.5) - (MOTOR5_Y[1] + MOTOR_SHAFT) - CLR4, "tip at y %.1f, 16T's hub ends at %.1f" % (MOTOR5_Y[1] + MOTOR_SHAFT, PLATE5[1] + CLR4 + 2 * T16[0] + T16[1] + T16[2])))
    out.append(("sensor bridge to the lid", lid(11.0) - BRIDGE5[1] - 0.5, "magnet's face %.1f, board %.2f, bridge %.2f .. %.2f, the lid's inside at x 11: %.2f" % (MAGNET5, BOARD5, *BRIDGE5, lid(11.0))))
    out.append(("tie heads to the board", BOARD5 - MAGNET5 - CLR4, "M3 x %.0f: head seat y %.1f, its top level with the magnet's face, tip %.1f in a nut at %.1f .. %.1f in the flange" % (TIE5, MAGNET5 - 3.0, MAGNET5 - 3.0 - TIE5, FORM_XI - DISC_GAP - SHAFT_FLANGE[1] + 0.2, FORM_XI - DISC_GAP - 0.3)))
    for name, (teeth, belt) in SETUPS.items():      # K2, by calculation: the belt on the tilt pulley and over the 16T's flange, at the slot's top and where the fourth pass had it
        c = centres(teeth, belt)
        out.append(("%s belt over the 16T's flange (K2)" % name, belt - over_flange(SLOT5[0], teeth), "needs %.1f mm at the slot's top (centres %.2f), the belt is %d; at the fourth pass's %.2f it needs %.1f. Runs at %.2f, tight to %.2f"
                    % (over_flange(SLOT5[0], teeth), SLOT5[0], belt, min(centres(t, b) for t, b in SETUPS.values()) - SLACK, over_flange(min(centres(t, b) for t, b in SETUPS.values()) - SLACK, teeth), c, c + TRAVEL)))
    out.append(("cam's travel", 2 * CAM5_E - (SLOT5[1] - SLOT5[0]), "slot %.2f .. %.2f below the tilt axis: %.2f mm" % (*SLOT5, SLOT5[1] - SLOT5[0])))
    out.append(("motor over the sole's pocket", H - SLOT5[1] - a - SOLE_BOX_TOP - 0.5, "underside %.2f at the slot's lower end; it enters at the top (underside %.2f, the sole's top is %.0f) and comes down with the tension" % (H - SLOT5[1] - a, H - SLOT5[0] - a, FOOT_TOP)))
    out.append(("motor room's ridge under the bearings' block", BEARING_SEAT_Z - 3.0 - RIDGE5, "eaves %.2f, ridge %.2f, seats from %.0f" % (ROOF5, RIDGE5, BEARING_SEAT_Z)))
    out.append(("plate between the fins", FIN5[0] - PLATE5_HALF, "plate %.0f wide, %.0f between the fins and between the blocks of the lid's bosses" % (2 * PLATE5_HALF, 2 * LID_BLOCK5[0])))
    out.append(("bridge posts clear of the 120T's flange", min(math.hypot(x, H - z) for x, z in BRIDGE5_FEET) - POST5_D / 2 - PULLEY5_R - CLR4, "posts of %.0f mm at x +-%.0f, z %.1f, inside the belt's loop; the cam's sweep (r %.1f about z %.1f) passes them at %.2f" % (POST5_D, *BRIDGE5_FEET[0], CAM5[1] + CAM5_E, CAM5[0], math.hypot(BRIDGE5_FEET[0][0], BRIDGE5_FEET[0][1] - CAM5[0]) - POST5_D / 2 - CAM5[1] - CAM5_E)))
    out.append(("six pairs in the bays", min(ROOF5 - PAIRS5[2][2] - PAIR[1] / 2, INNER5 - FLANGE5[0] - PAIR[2] - 1.0), "two rooms of %.0f x %.1f; three pairs on edge in each, stacked on the joint's flange against the side wall, z %.1f .. %.1f under a roof at %.2f (%.0f x %.0f x %.0f, ASSUMED: %s); entered from the back through %.1f mm beside the plate, over the lid's boss (z %.1f)"
                % (BAY5[0][1] - BAY5[0][0], BAY5[1][1] - BAY5[1][0], PAIRS5[0][2] - PAIR[1] / 2, PAIRS5[2][2] + PAIR[1] / 2, ROOF5, *PAIR, CONNECTOR5, BAY5[0][1] - FIN5[0] - FIN5[1], LID_BLOCK5[1])))
    out.append(("accepted (owner, 2026-12-03): north foot screws by L-key with the motor in", None, "short by %.2f mm: they lie at x +-%.1f, y %.2f, under the motor (y %.1f .. %.1f): the key's long arm needs z %.1f, the motor's underside is at %.2f at best. "
                "The head goes on and off the pan with the motor's plate out" % (FOOT_HEAD + 3.0 + KEY_ARM - (H - SLOT5[0] - a), *FOOT_NORTH, *MOTOR5_Y, FOOT_HEAD + 3.0 + KEY_ARM, H - SLOT5[0] - a)))
    out.append(("roof over the cable channel with a skin under it (B7)", channel_roof5() - CHANNEL_ROOF5, "the rise holes (|x| %.1f .. %.1f, y %.1f .. %.1f) reach outside the boss's r %.1f: a skin of %.1f under channel and hole there keeps the wires off the pan cover. The channel is %.1f high on the flange and climbs over "
                "%.1f .. %.1f mm from the pan axis to %.1f, beside the motor's pocket: the thinnest roof is %.2f mm (least %.1f, by form_e.py --back; TLT-40 asked %.0f: the pull between B7 and that size, settled by that calculation). No rise hole of 6.5 x 13.5 fits inside the boss beside the motor"
                % (*RISE5[0], *RISE5[1], 62.8 / 2, SKIN5, CHANNEL5_TOP[0], *CHANNEL5_RAMP, CHANNEL5_TOP[1], channel_roof5(), CHANNEL_ROOF5, CHANNEL_ROOF_MIN)))
    th, tail = math.radians(PLUG_POSE5[0]), PLUG_POSE5[1]
    roof = lambda t: CHANNEL5_TOP[0] + (min(max(t, CHANNEL5_RAMP[0]), CHANNEL5_RAMP[1]) - CHANNEL5_RAMP[0]) * (CHANNEL5_TOP[1] - CHANNEL5_TOP[0]) / (CHANNEL5_RAMP[1] - CHANNEL5_RAMP[0])
    over = (math.sqrt((62.8 / 2) ** 2 - (PLUG[0] / 2) ** 2) - tail) * math.tan(th) - (SOLE_UNDER + SKIN5)   # its underside over the skin's edge, at the plug's corners: the edge is the boss's circle
    knee = roof(CHANNEL5_RAMP[0]) - (PLUG[1] / math.cos(th) + (CHANNEL5_RAMP[0] - tail) * math.tan(th))   # its top under the knee where the roof starts to climb
    corner = (tail - PLUG[1] * math.sin(th) + PLUG[2] * math.cos(th), PLUG[1] * math.cos(th) + PLUG[2] * math.sin(th))
    out.append(("a plug over the skin's edge (TLT-39)", min(over, knee, roof(corner[0]) - corner[1]), "leaning %.0f degrees, its tail on the flange %.1f mm from the pan axis: %.2f over the skin's edge, %.2f under the roof's knee, its upper corner at %.2f, %.2f under the climbing roof"
                % (PLUG_POSE5[0], tail, over, knee, corner[1], roof(corner[0]) - corner[1])))
    out.append(("L-key on the north foot screws, its long arm in the screw (TLT-02)", KEY_RELIEF5[0] - (FOOT_HEAD + 3.0 + KEY_LONG + 1.25), "the motor room's roof is %.2f: relieved to %.1f from the front wall back to y %.1f, on 45 degrees, so the key's short arm (%.0f) turns over the head at z %.1f, its long arm (%.0f, ASSUMED: ISO 2936) in the screw; lid, plate and motor out"
                % (ROOF5, KEY_RELIEF5[0], KEY_RELIEF5[1], KEY_ARM, FOOT_HEAD + 3.0 + KEY_LONG, KEY_LONG)))
    out.append(("cam on the plate's lug", min(CAM5[0] + CAM5_E - CAM5[1] - (H - SLOT5[0] + PLATE5_Z[2]), H - SLOT5[1] + PLATE5_Z[2] - (CAM5[0] - CAM5_E - CAM5[1])), "pin at z %.1f in the block's rear face, disc r %.1f: it reaches from %.2f down to %.2f, the lug's top runs %.2f .. %.2f; its sweep ends %.2f under the 120T's flange"
                % (CAM5[0], CAM5[1], CAM5[0] + CAM5_E - CAM5[1], CAM5[0] - CAM5_E - CAM5[1], H - SLOT5[1] + PLATE5_Z[2], H - SLOT5[0] + PLATE5_Z[2], H - PULLEY5_R - CAM5[0] - CAM5_E - CAM5[1])))
    out.append(("plate over the sole at the slot's lower end", H - SLOT5[1] + PLATE5_Z[0] - FOOT_TOP, "its ears end %.1f under the motor's axis; between them it dips %.1f more, into the motor's pocket" % (-PLATE5_Z[0], PLATE5_DIP)))
    out.append(("hook under the head (lid B)", HOOK5[4] - (HOOK5[1] - HOOK5[2]) - 0.3, "a tongue on the lid's inside, +-%.0f degrees at the crown, r %.1f .. %.1f with a bead to r %.1f behind a lip of r %.1f on the head's wall: the bead holds %.1f mm on its square face, its corner broken so that it swings in past the lip; the lid goes in leaning %.0f degrees, when the tongue's tip is %.1f lower"
                % (HOOK5[0], HOOK5[3], HOOK5[2] - 0.4, HOOK5[1], HOOK5[2], HOOK5[1] - HOOK5[2] - HOOK5_BREAK, 15.0, HOOK5[4])))
    for name, size, n, text in SCREWS5:
        out.append(("%d x %s, %s" % (n, size, name), None, text))
    return out


assert abs(over_flange(84.60, 120) - 325.5) < 0.1 and abs(over_flange(84.60, 100) - 301.4) < 0.1, "the fourth review's K2 figures"
assert abs(STACK5 - STACK) < 1e-9 and DISC_T5 - CLAMP_SUNK5 - SHAFT_FLANGE[1] >= FLANGE_MIN, "the fifth pass's stack, and the floor under the clamp (TLT-40)"
assert max(LID_SCREWS.values()) <= 4, "TLT-31: the cover comes off with at most four screws"
assert channel_roof5() >= CHANNEL_ROOF5, "the roof over the cable channel is under the fifth pass's least size"
assert PLATE5[1] - PLATE5[0] >= 4.0 and RAIL5[1] - RAIL5[0] >= 3.0 and INNER5 - FLANGE5[0] >= 8.0 and FLANGE5[1] - FOOT_TOP >= JOINT4_HOLE + 1.0, "plate, rails and the joint's flange (TLT-40: least sizes of what carries)"
assert CAM5[0] + CAM5_E + CAM5[1] <= H - PULLEY5_R - CLR4 and 2 * CAM5_E >= SLOT5[1] - SLOT5[0], "the cam under the 120T's flange, and its travel"

# --- the sixth pass: room before form (specs/modules/tilt.md, "Sixth pass", R1 .. R6; a proposal, waits for gate 1) ---
# Outer numbers only. The room is the fifth pass's chain with R1's motor and R3's clearances in it; nothing inside is designed here.
PAN_BORE_D = PAN.CABLE_BORE_D                                # the pan shaft's cable bore (build_pan.py, cable_bore_d)
R1_MOTOR, R1_TAIL = 40.0, 2.0                    # R1: the motor's body, and the room behind its tail
R2_ROUND = 2.0                                   # R2: round a mated pair in its bay and in every opening on its way
R3_PASS, R3_BELT = 1.0, 3.0                      # R3: a part passing another during assembly; the belt over a pulley's flange
MESH_MIN = 6.0                                   # TLT-11: teeth in mesh on the 16T, without idlers
RAIL_MIN = 3.0                                   # the wall between the motor's room and a bay (asserted above for RAIL5)
SWING = SWING_R + SWING_CLR                      # 108: the tilt axis over the sole's top (TLT-08)
FORMS6 = {  # sole: its radius. xi: the arm's face from the pan axis. back: the radius of the back's cylinder, or with rc (the column's corner radius) the flat back's y.
    #         half: the arm's half width and its head's radius. h: the tilt axis above the pan flange. top: the sole's top
    "E": dict(name="as built: the fifth pass's outline", sole=R_BASE, xi=FORM_XI, back=R_BASE, rc=0.0, half=FORM_HALF, h=H, top=FOOT_TOP),
    "F": dict(name="form E grown outwards", sole=84.0, xi=FORM_XI, back=84.0, rc=0.0, half=47.0, h=127.0, top=19.0),
    "G": dict(name="form E moved inwards", sole=R_BASE, xi=-11.0, back=R_BASE, rc=0.0, half=47.0, h=125.0, top=17.0),
    "H": dict(name="a tower on the disc", sole=R_BASE, xi=-11.0, back=62.5, rc=20.0, half=47.0, h=125.0, top=17.0),
    "F174": dict(name="form F flush on the base of 174", sole=87.0, xi=FORM_XI, back=87.0, rc=0.0, half=47.0, h=127.0, top=19.0),   # box and vol come from form6() like the others
    # waist: the arm's half width at the sole's top; each flank then runs straight to where it is tangent to the head's circle (half, about the tilt axis)
    "F174T": dict(name="F174 with a waist", sole=87.0, xi=FORM_XI, back=87.0, rc=0.0, half=47.0, h=127.0, top=19.0, waist=36.0),
    # rb: the back rim rounded, up both sides and over the head. fil: a concave fillet between the sole's top and the two flanks. sr: the sole's upper outer edge
    "F174S": dict(name="F174 with soft edges", sole=87.0, xi=FORM_XI, back=87.0, rc=0.0, half=47.0, h=130.0, top=20.5, rb=10.0, fil=15.0, sr=6.0, slot_top=77.0),   # axis 130.0 (owner, 2026-12-09, S1-23: the 320 belt gives 7.5:1 its 6 teeth and the motor stays R3 over the sole; it was 128.5). Sole 1.5 higher than F174 (owner, 2026-12-04): an XHP-4 passes the channel over the skin (--cables)
}
ALT6 = {"G": ("the face at 7.5, as far as the depth alone asks", dict(xi=7.5)),          # what the other side of a pull gives: printed, not built
        "H": ("the column as far north as a ledge of 8 allows", dict(xi=-6.5, back=67.0))}


def waist6(f):
    """A waisted arm: (z above the flange where the flank meets the head's circle, |x| there, dx/dz of the flank). The flank starts at (waist, the sole's top) and is tangent to the circle of r half about the tilt axis."""
    px, pz = f["waist"], f["top"] - f["h"]                    # the foot's corner from the axis
    t = math.acos(f["half"] / math.hypot(px, pz)) - math.atan2(-pz, px)       # px cos t + pz sin t = half  ->  t = acos(half / d) - atan2(-pz, px)
    tx, tz = f["half"] * math.cos(t), f["half"] * math.sin(t)
    return f["h"] + tz, tx, (tx - px) / (tz - pz)


def half6(f, z):
    """The arm's half width at z above the flange (the head's circle above the flank's tangent point)."""
    if not f.get("waist"):
        return f["half"]
    zt, xt, slope = waist6(f)
    if z <= zt:
        return f["waist"] + slope * (z - f["top"])
    return math.sqrt(max(f["half"] ** 2 - (z - f["h"]) ** 2, 0.0))


def outline6(f, x, inset=0.0, z=None):
    """(front y, back y) of the arm's plan at x, moved `inset` inwards; None beside it. z: the height, for an arm whose width changes with it (else its widest)."""
    half = (f["half"] if z is None else half6(f, z)) - inset
    if abs(x) > half:
        return None
    if f.get("rb"):         # the back rim rounded, where the flank meets the back (taken as a right angle: the safe side, the real corner is blunter)
        r = f["rb"] - inset
        drop = r - math.sqrt(r * r - max(abs(x) - (half - r), 0.0) ** 2)
        return f["xi"] + inset, math.sqrt((f["back"] - inset) ** 2 - x * x) - drop
    if not f["rc"]:
        return f["xi"] + inset, math.sqrt((f["back"] - inset) ** 2 - x * x)
    r = f["rc"] - inset
    drop = r - math.sqrt(r * r - max(abs(x) - (half - r), 0.0) ** 2)
    return f["xi"] + inset + drop, f["back"] - inset - drop


def under6(f, cx, cy, r):
    """Where a hole of radius r about (cx, cy) in the sole lies: inside the arm's walls, outside the arm, or under a wall."""
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(0, 360, 10)]
    within = lambda inset: [bool(o) and o[0] <= y <= o[1] for (x, y) in pts for o in [outline6(f, x, inset)]]
    return "inside" if all(within(FORM_T)) else "outside" if not any(within(0.0)) else "under a wall"


def chain6(motor=R1_MOTOR, tail=R1_TAIL, lift=R3_PASS):
    """The fifth pass's chain along the tilt axis from the arm's face: [(what, |x| where it meets the back, depth it needs inside the lid)]."""
    plate = FORM_T + tail + motor + (PLATE5[1] - PLATE5[0])
    pulley = plate + (PULLEY5[1] - PLATE5[1])
    return [("motor's shaft tip", 2.5, FORM_T + tail + motor + MOTOR_SHAFT + CLR4),
            ("sensor bridge", 11.0, pulley + (BRIDGE5[1] - PULLEY5[1]) + lift),
            ("120T's rear flange", PULLEY5_R, pulley + CLR4)]


def belts6(f):
    """Per ratio: the longest closed belt in stock (STOCK) that keeps the motor's underside R3 clear of the sole's top when tight; then the plate's slot."""
    low = f["h"] - f["top"] - MOTOR_SQ / 2 - R3_PASS             # the motor's axis below the tilt axis, at most
    pick = {n: max(b for b in STOCK if centres(t, b) + TRAVEL <= low) for n, (t, _) in SETUPS.items()}
    top = min(math.floor(2 * min(fit_centre(t, pick[n] - R3_BELT) for n, (t, _) in SETUPS.items())) / 2, f.get("slot_top", math.inf))   # a form may keep its slot's top nearer the axis than the belts ask
    return pick, (top, max(centres(t, pick[n]) for n, (t, _) in SETUPS.items()) + TRAVEL)


def wall6(f):
    """The wall's thickness measured across, as a horizontal distance: a sloping flank's FORM_T is a little more than that sideways."""
    return FORM_T / math.cos(math.atan(waist6(f)[2])) if f.get("waist") else FORM_T


def bay6(f):
    """The room beside the motor's wall: ((x, y, z) from the joint's flange to the eaves, the eaves' z, the rail's |x|)."""
    eaves = f["h"] - belts6(f)[1][0] + MOTOR_SQ / 2 + 1.45
    rail = MOTOR_SQ / 2 + R3_PASS + RAIL_MIN
    corner = f["xi"] + FORM_T - outline6(f, rail + PAIR[2] + 2 * R2_ROUND, FORM_T)[0] if f["rc"] else 0.0   # a column's front corner takes this off the bay's length (a pair on edge against the rail)
    return (half6(f, f["top"] + FLANGE5[1] - FOOT_TOP) - wall6(f) - rail, R1_TAIL + R1_MOTOR + PLATE5[1] - PLATE5[0] + corner, eaves - (f["top"] + FLANGE5[1] - FOOT_TOP)), eaves, rail


def heat6(f, share):
    """heat5's estimate on form f's own walls (S1-29): (loss W, outer wall over the air at 10 and at 5 W/m2K, the motor's case over that wall, the wall's area m2, the case's m2).
    The wall is the arm's outline (face, two flanks, the rounded rim and the lid) over the motor room's height, the sole's top to the eaves; the case is R1's motor. ASSUMED as heat5."""
    p = HEAT[0] ** 2 * HEAT[1] * share ** 2
    xs = [f["half"] * (i / 200 - 1) for i in range(401)]
    back = [(x, outline6(f, x)[1]) for x in xs]
    wall = (2 * f["half"] + 2 * (back[0][1] - f["xi"]) + sum(math.dist(a, b) for a, b in zip(back, back[1:]))) * (bay6(f)[1] - f["top"]) / 1e6
    case = (4 * MOTOR_SQ * R1_MOTOR + 2 * MOTOR_SQ ** 2) / 1e6
    return p, p / (10 * wall), p / (5 * wall), p / (5 * case), wall, case


def form6(k, f=None):
    """The room one outer form gives: [(name, margin mm or None, text)]. A negative margin is a finding for the owner."""
    f, out, inner = f or FORMS6[k], [], (f or FORMS6[k])["half"] - FORM_T
    low = f["h"] - belts6(f)[1][1] - MOTOR_SQ / 2             # the motor's underside, its lowest position (z above the flange)
    need = max(d for _, _, d in chain6())
    for what, x, d in chain6():
        back = outline6(f, x, LID_T)[1]
        out.append(("R1 depth, %s" % what, back - f["xi"] - d, "needs %.2f inside the lid at |x| %.1f, the lid's inside there is %.2f from the face" % (d, x, back - f["xi"])))
    out.append(("head round the 120T (R3)", f["half"] - (PULLEY5_R + R3_BELT + FORM_T), "flange r %.0f, %.0f clear, wall %.0f: head radius %.1f" % (PULLEY5_R, R3_BELT, FORM_T, f["half"])))
    out.append(("120T out through the open back (R3)", inner - 1.0 - PULLEY5_R - R3_PASS, "the opening is %.0f wide less a ledge of 1.0 either side" % (2 * inner)))
    pick, slot = belts6(f)
    room, eaves, rail = bay6(f)
    lay = {"on edge": (PAIR[2], PAIR[0], 3 * PAIR[1]), "flat": (PAIR[1], PAIR[0], 3 * PAIR[2])}
    best = max(lay, key=lambda n: min(a - b - 2 * R2_ROUND for a, b in zip(room, lay[n])))
    out.append(("R2 bay for three pairs, each side", min(a - b - 2 * R2_ROUND for a, b in zip(room, lay[best])), "beside the motor's wall (|x| %.2f) a room of %.2f x %.1f x %.1f high, from the joint's flange to the motor room's eaves at %.1f; three pairs %s with %.0f round the stack need %.0f x %.0f x %.0f"
                % (rail, *room, eaves, best, R2_ROUND, *(b + 2 * R2_ROUND for b in lay[best])) + ("; OBSOLETE: the plug pairs went for a harness (TLT-04 as changed); the room is taken at the bay's lowest edge, where the flank is narrowest" if f.get("waist") else "")))
    if f.get("waist"):      # a plug of the harness passing beside the motor's wall, between it and the flank's inside
        zs = (low, f["h"] - belts6(f)[1][0] - MOTOR_SQ / 2)
        wide = [half6(f, z) - wall6(f) - rail for z in zs]
        out.append(("harness plug beside the motor's wall (waist)", min(wide) - (5.95 + R3_PASS), "between the wall (|x| %.2f) and the flank's inside: %.2f at the lowest position's underside (z %.1f), %.2f at the highest position's underside (z %.1f); an XHP-4 plug 5.95 thick passing with R3's %.0f needs %.2f"
                    % (rail, wide[0], zs[0], wide[1], zs[1], R3_PASS, 5.95 + R3_PASS)))
    fin = PLATE5_HALF + R3_PASS + FIN5[1]
    out.append(("R2 entry for a pair, beside the plate", half6(f, low) - wall6(f) - fin - PAIR[2] - 2 * R2_ROUND, "%.1f wide between the fin (plate %.0f, %.1f clear, fin %.1f) and the side wall; a pair on edge with %.0f round it needs %.0f x %.0f" % (half6(f, low) - wall6(f) - fin, 2 * PLATE5_HALF, R3_PASS, FIN5[1], R2_ROUND, PAIR[2] + 2 * R2_ROUND, PAIR[1] + 2 * R2_ROUND)))
    out.append(("camera's swing over the sole (TLT-08)", f["h"] - SWING - f["top"], "axis %.1f, the sole's top %.1f: %.0f for the swing and %.0f clear" % (f["h"], f["top"], SWING_R, SWING_CLR)))
    for n, (t, old) in SETUPS.items():
        out.append(("%s belt over the 16T's flange (R3)" % n, pick[n] - over_flange(slot[0], t) - R3_BELT, "a closed GT2 belt of %d mm: needs %.1f at the slot's top (centres %.1f), runs at %.2f, tight to %.2f. Today's %d has %.2f at 81.33 and wants the axis at %.1f"
                    % (pick[n], over_flange(slot[0], t), slot[0], centres(t, pick[n]), centres(t, pick[n]) + TRAVEL, old, old - over_flange(SLOT5[0], t), f["top"] + R3_PASS + MOTOR_SQ / 2 + centres(t, old) + TRAVEL)))
    for n in SETUPS:                        # TLT-11: both lengths for sale. The margin is the distance to the nearest length in stock, 0 when it is one
        out.append(("%s belt is a length in stock (TLT-11)" % n, 0.0 - min(abs(pick[n] - b) for b in STOCK), "a closed GT2 belt of %d mm; in stock: %s (STOCK)" % (pick[n], ", ".join(map(str, STOCK)))))
    for n, (t, _) in SETUPS.items():        # TLT-11, as a margin of centre distance: the mesh is 6 where the belt's strands leave the 16T 45 degrees apart
        c, c6 = centres(t, pick[n]), (t - 16) * 2 / math.pi / math.radians(180 - MESH_MIN * 360 / 16)
        out.append(("%s teeth in mesh on the 16T (TLT-11)" % n, c - c6, "%.2f teeth at the running centres %.2f on the %d belt (at least %.0f, without idlers): centres of %.2f or more give them" % (belts.teeth_in_mesh(c, 16, t), c, pick[n], MESH_MIN, c6)))
    out.append(("motor's underside over the sole's top (R3)", f["h"] - slot[1] - MOTOR_SQ / 2 - f["top"] - R3_PASS, "underside %.2f at the slot's lower end, the sole's top %.1f, no pocket; one slot for both ratios %.1f .. %.2f below the axis, %.2f of travel (the fifth pass's cam gives %.1f)"
                % (f["h"] - slot[1] - MOTOR_SQ / 2, f["top"], *slot, slot[1] - slot[0], 2 * CAM5_E)))
    out.append(("motor room's ridge under the bearings' block", f["h"] - 21.0 - 3.0 - (eaves + MOTOR_SQ / 2 + R3_PASS), "eaves %.2f, ridge %.2f, the seats from %.0f" % (eaves, eaves + MOTOR_SQ / 2 + R3_PASS, f["h"] - 21.0)))
    com = [STACK5 + w / 2 - f["xi"] for w in CAMERA_W]
    out.append(("R5 camera's centre off the pan axis (TLT-07)", min(m - c for m, c in zip(COM_MAX4, com)), "%.1f / %.1f mm for a camera of %.0f / %.0f (at most %.0f / %.0f): the face, the stack of %.1f and half the camera" % (*com, *CAMERA_W, *COM_MAX4, STACK5)))
    bore = under6(f, 0.0, 0.0, PAN_BORE_D / 2)
    out.append(("pan bore not under a wall", None if bore != "under a wall" else min(abs(f["xi"] - PAN_BORE_D / 2), abs(f["xi"] + FORM_T + PAN_BORE_D / 2)) * -1, "the bore of %.0f lies %s" % (PAN_BORE_D, {"inside": "inside the arm: the wires rise straight into it, no channel under the sole", "outside": "outside the arm: a cable channel under the sole", "under a wall": "under the arm's front wall"}[bore])))
    if bore != "inside":
        out.append(("R5 roof over the cable channel (TLT-40)", f["top"] - CHANNEL5_TOP[1] - CHANNEL_ROOF_MIN, "the sole's top %.1f, the channel's top %.1f where it climbs: %.1f (at least %.0f, as written)" % (f["top"], CHANNEL5_TOP[1], f["top"] - CHANNEL5_TOP[1], CHANNEL_ROOF_MIN)))
    feet = [under6(f, YOKE_R * math.cos(math.radians(a)), YOKE_R * math.sin(math.radians(a)), 2.75) for a in YOKE_ANGLES]
    out.append(("foot screws on r %.0f" % YOKE_R, None, ", ".join("%d %s" % (feet.count(w), w) for w in ("inside", "under a wall", "outside") if feet.count(w)) + " (the arm's footprint; head of 5.5)"))
    if f["rc"]:
        ledge = f["sole"] - max(math.hypot(f["half"] - f["rc"], y) for y in (f["xi"] + f["rc"], f["back"] - f["rc"])) - f["rc"]
        out.append(("ledge of sole round the column", ledge - 8.0, "%.1f at its narrowest (at least 8), corners of r %.0f" % (ledge, f["rc"])))
    xs = [i / 10 for i in range(-int(f["half"] * 10) + 1, int(f["half"] * 10))]
    area = sum(o[1] - o[0] for o in map(lambda x: outline6(f, x), xs)) * 0.1
    vol = (math.pi * f["sole"] ** 2 * (f["top"] - SOLE_UNDER) + area * (f["h"] - f["top"]) + area * math.pi * f["half"] / 4) / 1000
    if f.get("waist"):      # the arm's plan narrows towards the foot: its area at each height, by sampling
        zs = [f["top"] + (i + 0.5) * 0.5 for i in range(int((f["h"] - f["top"]) / 0.5))]
        lower = sum(sum(o[1] - o[0] for o in (outline6(f, x, 0.0, z) for x in xs) if o) * 0.1 for z in zs) * 0.5
        vol += (lower - area * (f["h"] - f["top"])) / 1000
    if f.get("rb"):         # an estimate: the sole's rounded edge off the arc the arm does not cover, the two fillets of the flanks on
        free = 1 - math.asin(f["half"] / f["sole"]) / math.pi
        vol += (-(1 - math.pi / 4) * f["sr"] ** 2 * 2 * math.pi * (f["sole"] - 0.223 * f["sr"]) * free + 2 * (1 - math.pi / 4) * f["fil"] ** 2 * (math.sqrt(f["sole"] ** 2 - f["half"] ** 2) - f["xi"])) / 1000
    f["box"], f["vol"], f["depth"] = (2 * max(f["sole"], f["half"]), f["sole"] + max(f["sole"], max(outline6(f, x)[1] for x in xs)), f["h"] + f["half"] - SOLE_UNDER), vol, need + LID_T
    return out


assert all(abs(d - (m - FORM_XI)) < 0.01 for (_, _, d), m in zip(chain6(MOTOR_LEN, MOTOR_BACK, 0.5), (79.46 - 2.66, 78.74 - 2.99, 68.70 - 1.50))), "chain6 with the fifth pass's motor gives --form5's margins"

# --- the head breakout board (specs/modules/headboard.md: HB-02, HB-05, HB-07, HB-08): its outline and where it sits in the arm. Every number is a knob ---
HDRS = {"XH": dict(w=12.4, d=5.75, hdr=7.0, mated=9.8, plug=7.5),    # B4B-XH-A: JST eXH.pdf p.5 (A, B, 7 high), p.2 (mated 9.8), XHP-4 p.4 (7.5 long)
        "PH": dict(w=9.9, d=4.5, hdr=6.0, mated=8.0, plug=6.85)}    # B4B-PH-K-S: JST ePH.pdf p.3 (B 9.9, 4.5 deep, 6 high), p.1 (mated 8), PHR-4 p.3 (6.85)
SIDE = {"XH": dict(w=12.4, h=6.1, len=9.2, mated=14.3),             # S4B-XH-A: eXH.pdf p.5 (B 12.4, C 9.2 long), p.2 (6.1 high, mated 14.3); the plug is XHP-4 as above
        "PH": dict(w=9.9, h=4.8, len=7.6, mated=9.6)}               # S4B-PH-K-S: ePH.pdf p.3 (B 9.9, 7.6 long), p.1 (4.8 high, mated 9.6). ASSUMED: which of the drawn figures is length and which height
HB_EDGE, HB_GAP, HB_HALVES, HB_KEEP, HB_TAIL = 1.5, 1.0, 3.0, 6.0, 3.4   # header to edge, header to header, motor half to sensor half (HB-05), an M3's keep-out circle, pin tails under the housing's base (PCB 1.6 inside it)
WIRE_OD = 1.3                                     # ASSUMED: insulation of AWG 24 .. 22 (PH takes 0.5 .. 1.5, XH 0.9 .. 1.9); a wire bends at 4 x this
DRIVER, R4_SPARE = 6.0, 3.0                       # a driver's shaft, and R4's spare round it
GROOVE = (1.6 + 0.3, 1.5)                         # ASSUMED: a printed groove for the board's edge: its width (board and clearance), its depth
ROW = ["XH"] * 3 + ["PH"] * 3                     # one edge's headers: three motor ports, three sensor ports


def run6(row):
    """The length of a row of headers, side by side: 1.0 between bodies, 3.0 between the motor half and the sensor half (HB-05)."""
    return sum(HDRS[t]["w"] for t in row) + sum(HB_HALVES if a != b else HB_GAP for a, b in zip(row, row[1:]))


def board6(row, mode):
    """A top-entry board with `row` (header types, in order) along each of two opposite edges. mode "between": the M3 holes lie in a band between the rows; "ends": at the board's two ends."""
    run, deep = run6(row), max(HDRS[t]["d"] for t in row)
    long, wide = (run + 2 * HB_EDGE, 2 * (HB_EDGE + deep) + HB_KEEP) if mode == "between" else (run + 2 * (HB_GAP + HB_KEEP), 2 * (HB_EDGE + deep) + HB_GAP)
    tall = R2_ROUND + HB_TAIL + max(HDRS[t]["mated"] for t in row) + 4 * WIRE_OD + R2_ROUND   # R2 under the tails, the mated plug, its wires' bend, R2 over it
    return dict(row=row, L=long, W=wide, env=(long + 2 * R2_ROUND, wide + 2 * R2_ROUND, tall), types=sorted(set(row)), side=False)


def board_s(row):
    """A side-entry board: the plugs enter along its plane from two opposite edges, the holes between the rows. env: (along the plug axis, along the row, thickness) with the wires' bend, envs: with
    the wires running straight on. ASSUMED: the headers' mouths flush with the board's edge."""
    mated, ax = max(SIDE[t]["mated"] for t in row), 0.0
    ax = 2 * mated + HB_KEEP
    wide, tall = run6(row) + 2 * HB_EDGE, 2 * R2_ROUND + HB_TAIL + max(SIDE[t]["h"] for t in row)
    return dict(row=row, L=2 * max(SIDE[t]["len"] for t in row) + HB_KEEP, W=wide, ax=ax, side=True, types=sorted(set(row)),
                env=(ax + 2 * (4 * WIRE_OD + R2_ROUND), wide + 2 * R2_ROUND, tall), envs=(ax + 2 * R2_ROUND, wide + 2 * R2_ROUND, tall))


ARRANGE6 = {"ONE": [board6(ROW, "between")], "TWO": [board6(ROW[:3], "between"), board6(ROW[3:], "between")], "STACK": [board6(ROW, "ends")],
            "ONE-S": [board_s(ROW)], "TWO-S": [board_s(ROW[:3]), board_s(ROW[3:])]}


def seat6(envs, t, room, pa=None):
    """Margins (x, y, z) of envelopes (L, W, T) packed side by side in a box, thickness along axis t, in the orientation whose tightest margin is the largest; with pa the L runs along that axis."""
    o, best = [i for i in range(3) if i != t], None
    for flip in (0, 1):
        if pa is not None and o[flip] != pa:
            continue
        for p in (0, 1):                          # the axis they are lined up along
            need = [0.0] * 3
            for e in envs:
                a, b = (e[1], e[0]) if flip else (e[0], e[1])
                need[o[0]], need[o[1]], need[t] = (need[o[0]] + a if p == 0 else max(need[o[0]], a)), (need[o[1]] + b if p == 1 else max(need[o[1]], b)), max(need[t], e[2])
            ms = [room[i] - need[i] for i in range(3)]
            best = ms if best is None or min(ms) > min(best) else best
    return best


def hull6(f, z):
    """Half width at height z of the belt with the 120T and 16T it runs over, R3 round them (the 16T at either end of its slot)."""
    c1, r1, r2, w = f["h"], PULLEY5_R + R3_PASS, T16[3] + 1.13 + R3_PASS, 0.0
    circle = lambda c, r: math.sqrt(max(r * r - (z - c) ** 2, 0.0))
    for s in belts6(f)[1]:
        c2 = f["h"] - s
        phi = math.asin((r1 - r2) / (c1 - c2))
        z1, z2 = c1 - r1 * math.sin(phi), c2 - r2 * math.sin(phi)
        w = max(w, circle(c2, r2) if z < z2 else circle(c1, r1) if z > z1 else (r2 + (z - z2) / (z1 - z2) * (r1 - r2)) * math.cos(phi))
    return w


def places6(f):
    """Where a board can sit in form f: (name, the axis its thickness runs along, one box (x, y, z) per board; None: the side wall, worked out in sit6)."""
    bay = bay6(f)[0]
    under = (2 * (MOTOR_SQ / 2 + MOTOR_LANE), bay[1], f["h"] - belts6(f)[1][1] - MOTOR_SQ / 2 - (SOLE_UNDER + SOLE_BOX_MIN))   # the sole pocketed to its least size, the motor at its lowest
    return [("1 lying in a bay beside the motor", 2, [bay, bay]),
            ("2 on edge in a bay, against the side wall", 0, [bay, bay]),
            ("2b on edge across a bay, facing the open back", 1, [bay, bay]),
            ("3 lying on the sole under the motor", 2, [under]),
            ("4 on edge on the side wall, behind the plate", 0, [None, None])]


def sit6(f, t, slots, boards, pa=None, groove=False):
    """(fit margins x y z, pull margin, screw margin or None) of `boards` in one place of form f. pa: the axis side-entry plugs run along (None: top entry, they run along t). Pull: free travel
    along the plugs' axis, mated depth + 2 (side entry: the spare length shared between the two ends). Screws: R4's channel along the board's thickness axis. groove: the board slides into two
    grooves from the open back and the back lid keeps it: the room gains the grooves' depth either side and there is no screw."""
    inner, envs = f["half"] - FORM_T, [b["envs"] if pa == 2 else b["env"] for b in boards]   # the wires run straight on where the plugs' axis is up
    if slots[0] is None:                          # the wall behind the plate: how far in the belt's hull lets a board reach depends on how high it stands
        ymax, fits, tbox = outline6(f, inner, LID_T)[1] - PLATE5[1], [], []
        for e in envs:
            ms = [([inner - hull6(f, f["top"] + e[up]) - e[2], ymax - e[1 - up], f["h"] - f["top"] - e[up]], inner - hull6(f, f["top"] + e[up])) for up in ((0, 1) if pa is None else (0,) if pa == 2 else (1,))]
            fits.append(max(ms, key=lambda m: min(m[0]))[0])
            tbox.append(max(ms, key=lambda m: min(m[0]))[1])
        tbox, along = min(tbox), (None, ymax, f["h"] - f["top"])
    else:
        if groove:
            slots = [(s[0], s[1], s[2] + 2 * GROOVE[1]) for s in slots]
        fits = [seat6(envs, t, slots[0], pa)] if len(slots) < len(envs) else [seat6([e], t, s, pa) for e, s in zip(envs, slots)]
        tbox, along = min(s[t] for s in slots), [min(s[i] for s in slots) for i in range(3)]
    depth = lambda h: h["plug"] - (h["mated"] - h["hdr"])         # the plug's mated depth: its length less what stands proud of the header
    if pa is None:
        pull = min(tbox - (R2_ROUND + HB_TAIL + h["mated"]) - (depth(h) + 2.0) for h in (HDRS[ty] for b in boards for ty in b["types"]))
    else:
        pull = min((along[pa] - b["ax"]) / 2 - (depth(HDRS[ty]) + 2.0) for b in boards for ty in b["types"])
    need = DRIVER + 2 * R4_SPARE
    screws = None if groove else (inner - (PLATE5_HALF + R3_PASS + FIN5[1]) - need) if t == 1 else -need
    return [min(m[i] for m in fits) for i in range(3)], pull, screws


def board(forms=("E", "F")):
    """Print the board's outlines and its places in forms E and F; the exit code is 0 when one variant fits form F with every line ok."""
    print("HEAD BREAKOUT BOARD (HB-08): top entry XH %s, PH %s (mm: width of 4 circuits, depth, header height, mated height, plug length); side entry XH %s, PH %s (width, height, length, mated length);"
          " tails %.1f under the housing, wire OD %.1f ASSUMED, bend 4 x = %.1f, R2 %.0f round, grooves %.1f wide %.1f deep ASSUMED"
          % (*(tuple(HDRS[t].values()) for t in HDRS), *(tuple(SIDE[t].values()) for t in SIDE), HB_TAIL, WIRE_OD, 4 * WIRE_OD, R2_ROUND, *GROOVE))
    for a, boards in ARRANGE6.items():
        for b in boards:
            print("  %-5s %s per edge: %.1f x %.1f mm, envelope with plugs on and wires bent %.1f x %.1f x %.1f%s" % (a, " + ".join("%d %s" % (b["row"].count(t), t) for t in b["types"]), b["L"], b["W"], *b["env"],
                  ", wires straight on %.1f x %.1f x %.1f (plug axis along the first)" % b["envs"] if b["side"] else ""))
    ok, rows, name = False, [], ("width (bay / arm)", "depth (arm)", "height")
    for k in forms:
        f = FORMS6[k]
        print("form %s, %s" % (k, f["name"]))
        for a, boards in ARRANGE6.items():
            for where, t, slots in places6(f):
                for pa in ((2, 1) if boards[0]["side"] else (None,)):
                    if pa == t:
                        continue
                    for groove in (False, True) if t == 0 else (False,):
                        label = "%s%s, %s%s" % (a, "" if pa is None else " plug axis %s" % ("vertical" if pa == 2 else "along y"), where, ", in grooves, the lid keeps it" if groove else "")
                        if groove and pa == 2:
                            print("  ---- %s: not possible, the grooves lie where the plugs enter" % label)
                            continue
                        fit, pull, screws = sit6(f, t, slots, boards, pa, groove)
                        least = min(*fit, pull, *([] if screws is None else [screws]))
                        grow = "; growth " + ", ".join(["%s +%.1f" % (n, -m) for n, m in zip(name, fit) if m < 0] + (["%s +%.1f for the plugs' pull" % (name[t if pa is None else pa], -pull)] if pull < 0 else [])
                                                      + (["the entry beside the plate +%.1f" % -screws] if screws is not None and screws < 0 and t == 1 else ["no opening on the screw's axis (%s)" % "xyz"[t]] if screws is not None and screws < 0 else [])) if k == "F" and least < 0 else ""
                        print("  %s %s: least %+.2f mm; fit x y z %s, pull %+.2f, R4 %s%s" % ("ok  " if least >= 0 else "FAIL", label, least, " ".join("%+.1f" % m for m in fit), pull, "not needed" if screws is None else "%+.2f" % screws, grow))
                        if k == "F":
                            rows.append((least, label))
                            ok = ok or least >= 0
    least, label = max(rows)
    print("form F, the largest least margin: %+.2f mm, %s%s" % (least, label, "" if ok else " (nothing fits with every line ok)"))
    return 0 if ok else 1


# --- least sizes (TLT-40): this file does not load when a carrying part falls under its own ---
assert DISC_T >= 16.0 and DISC_T - CLAMP_SUNK >= 5.7 + 1.5, "the disc's floor under the clamp holds an M3 insert over a printed floor"
assert abs(STACK - 31.0) < 1e-9 and abs(Y4_T0 - 42.0) < 1e-9 and abs(BELT_Y - 23.45) < 1e-9 and abs(PARTITION[1] - 36.45) < 1e-9, "the fourth pass's layout as form_e.py calculates it"
assert FOOT_TOP - SOLE_UNDER >= FOOT_PLATE_MIN, "the sole above the boss is under its least size"
assert FOOT_TOP - CHANNEL[1] >= CHANNEL_ROOF_MIN, "the roof over the cable channel is under its least size"
assert SOLE_BOX_TOP - SOLE_UNDER >= SOLE_BOX_MIN, "the sole under the motor is under its least size"
assert PLATE_FLANGE >= FLANGE_MIN, "the clamp plate's flange is under its least size"
assert SOLE_CLOSED and BOX_Z[0] == FOOT_TOP, "the box must stand on the sole: no open zone under it"
assert figures()["motor_bottom"] - SOLE_BOX_TOP >= 0.5, "the motor comes down into the sole"
assert H <= 125.0

# ---- TLT-44 / TLT-04: the harness through the pan bore (--harness) ----
# Inputs, one place. Change them here.
HARNESS_PLUG = {"motor": (12.3, 5.95), "sensor": (9.8, 4.5)}   # plug cross-sections, mm: JST XHP-4 (eXH.pdf p.4: 5.7 + 0.25 rib), JST PHR-4 (ePH.pdf p.3)
HARNESS_WIRES = 4                                              # wires per cable, both kinds
HARNESS_WIRE_D = {"assumed": {"motor": 1.6, "sensor": 1.3},    # over the insulation: ASSUMED, AWG 22 UL1007 and AWG 26
                  "datasheet max": {"motor": 1.9, "sensor": 1.5}}   # the datasheets' maxima (reported, does not set the exit code)
HARNESS_ORDERS = {"a, port order": ["motor", "sensor"] * 3, "b, motors first": ["motor"] * 3 + ["sensor"] * 3}   # the driver board's ports: tilt, zoom, focus
# the plug's rectangle grows by R3_PASS in total on width and on height (0.5 per side)


def _rect_dist(p, r):
    """Distance from point p to the rectangle r = (cx, cy, w, h); 0 inside."""
    return math.hypot(max(abs(p[0] - r[0]) - r[2] / 2, 0.0), max(abs(p[1] - r[1]) - r[3] / 2, 0.0))


def harness_rects(plug):
    """The grown plug against the wall, as (cx, cy, w, h): one side's two corners on the circle, the long or the short side outward; those that fit the bore."""
    R, out = BORE_D / 2, []
    for a, b in (plug, plug[::-1]):
        a, b = a + R3_PASS, b + R3_PASS
        if a / 2 > R:
            continue
        yc = b / 2 - math.sqrt(R * R - (a / 2) ** 2)
        if math.hypot(a / 2, yc + b / 2) <= R + 1e-9:
            out.append((0.0, yc, a, b))
    return out


def _grids(d, rect):
    """Candidate centres of Ø d circles, fully inside the bore and outside rect, per hex grid (3 turns x 4 x 4 offsets)."""
    R, res = BORE_D / 2, []
    for k in range(3):
        ang = k * math.pi / 9
        e1, e2 = (math.cos(ang), math.sin(ang)), (math.cos(ang + math.pi / 3), math.sin(ang + math.pi / 3))
        for i in range(4):
            for j in range(4):
                o = (i / 4 * d * e1[0] + j / 4 * d * e2[0], i / 4 * d * e1[1] + j / 4 * d * e2[1])
                pts = []
                for m in range(-12, 13):
                    for n in range(-12, 13):
                        p = (o[0] + d * (m * e1[0] + n * e2[0]), o[1] + d * (m * e1[1] + n * e2[1]))
                        if math.hypot(*p) + d / 2 <= R + 1e-9 and (rect is None or _rect_dist(p, rect) >= d / 2 - 1e-9):
                            pts.append(p)
                res.append(pts)
    return res


def harness_place(need, rect):
    """need = [(diameter, count)], thickest first. Returns the spare: placed minus needed, smallest over the diameters (negative = does not fit).
    The thicker are put first on their grid (as many as needed), the thinner (or, alone, the thicker) into what is left, as many as fit.
    ponytail: greedy, so a lower bound; a real packer could find more places. Add one if a pass fails by a hair."""
    need = [(d, n) for d, n in need if n > 0]
    if not need:
        return 10 ** 6
    best = -10 ** 6

    def go(k, placed, spare):
        nonlocal best
        if k == len(need):
            best = max(best, spare)
            return
        d, n = need[k]
        for pts in _grids(d, rect):
            free = [p for p in pts if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= (d + dq) / 2 - 1e-9 for q, dq in placed)]
            take = free if k == len(need) - 1 else free[:n]
            go(k + 1, placed + [(p, d) for p in take], min(spare, len(take) - n if k == len(need) - 1 or len(take) < n else 10 ** 6))
    go(0, [], 10 ** 6)
    return best


def harness():
    """TLT-44: each plug through the bore with the wires of the cables before it lying in it. Returns the exit code."""
    assert harness_place([(BORE_D, 1)], None) == 0, "self-check: a single wire of the bore's diameter, no plug, gives exactly one place"
    assert harness_place([(1.6, 0)], None) > 0, "self-check: zero wires always fit"
    assert harness_place([(BORE_D + 0.1, 1)], None) < 0, "self-check: a wire wider than the bore does not fit"
    assert harness_rects((BORE_D + 0.1, 3.0)) == [] and harness_rects((3.0, BORE_D + 0.1)) == [], "self-check: a plug wider than the bore fails the precondition"
    print("HARNESS (TLT-44): six cables of %d wires up the Ø%.0f bore, one after another; the plug grown by R3's %.1f mm sits on the wall (two corners of its outer side on the circle, long or short side out, the better)" % (HARNESS_WIRES, BORE_D, R3_PASS))
    print("the wires of the cables before it lie loose as circles, placed on a hex grid (an explicit, greedy placement: a lower bound). Only the ASSUMED diameters set the exit code")
    ok_assumed = False
    for case, wd in HARNESS_WIRE_D.items():
        print("wire case %s: motor %.1f, sensor %.1f mm" % (case, wd["motor"], wd["sensor"]))
        res = {}
        for oname, order in HARNESS_ORDERS.items():
            worst, lines = 10 ** 6, []
            for i, kind in enumerate(order):
                rects = harness_rects(HARNESS_PLUG[kind])
                nm = HARNESS_WIRES * order[:i].count("motor")
                ns = HARNESS_WIRES * order[:i].count("sensor")
                need = sorted([(wd["motor"], nm), (wd["sensor"], ns)], reverse=True)
                spare = max((harness_place(need, r) for r in rects), default=-10 ** 6)   # no rectangle that fits the empty bore: the precondition fails
                worst = min(worst, spare)
                lines.append("    %s %d %s plug (%.2f x %.2f + R3): %d wires already in, %s" % ("ok  " if spare >= 0 else "FAIL", i + 1, kind, *HARNESS_PLUG[kind], nm + ns,
                             "the plug alone does not pass the empty bore" if not rects else "none to place" if spare >= 10 ** 5 else "places found %d, spare %d" % (nm + ns + spare, spare)))
            res[oname] = worst
            print("  order %s: smallest spare %s" % (oname, "-" if worst >= 10 ** 5 else worst))
            print("\n".join(lines))
        best = max(res, key=res.get)
        print("  best order, %s: smallest spare %d%s" % (best, res[best], "" if res[best] >= 0 else " (FAIL)"))
        if case == "assumed":
            ok_assumed = res[best] >= 0
    print("RESULT at the ASSUMED diameters: %s" % ("a threading order passes" if ok_assumed else "no order passes"))
    return 0 if ok_assumed else 1


# ---- TLT-44: the harness in the arm of form F174S (--cables). Every number here is a knob of the cable group, not a requirement ----
CAB_FORM = "F174S"
CAB_ORDER = ["tilt motor", "zoom motor", "focus motor", "tilt sensor", "zoom sensor", "focus sensor"]   # the threading order: the three XHP-4 first (--harness, order b)
CAB_PLUG_LEN = {"motor": 7.5, "sensor": 6.85}      # along the wires: XHP-4 (eXH.pdf p.4), PHR-4 (ePH.pdf p.3)
# S1-32, the tilt motor as chosen (sixth review K1; the owner, 2026-12-09: "ik denk gewoon 1,5A"): StepperOnline 17HS15-1504S1, its product page and dimension drawing read 2026-12-09 (no revision on the drawing). Flying leads, no header on the body.
MOTOR6 = dict(part="17HS15-1504S1", body=(39.0, 1.0), shaft=(24.0, 1.0), hold=0.45, amp=1.5, ohm=2.3, mh=4.4, kg=0.28, tap=4.5, leads="4 x UL1007 AWG26, 1000 +-30, a Harwin M20-1060400 housing on the far end")   # body "39 +-1", shaft "24 +-1", "4-M3 DEPTH 4.5 MIN": dimensioned
LEADS6 = (6.5, 6.5, 1.5)                           # ASSUMED, scaled from the drawing's two views (not dimensioned: about 5.6 across, 1 proud, the leads from 4.0 to 8.8 off the tail's end) and rounded up: the lead bushing in the middle of one side face,
#                                                    its centre from the tail's end, its size along the body and across it, and how far it stands out of the 42.3 square. The four leads leave through it, sideways. Turned to the east. The owner measures it on the motor (fit test)
HOLD6 = {"7.5:1": 0.50, "6.5:1": 0.57}             # TLT-14: the default hold current per set-up, a share of the rated current; a firmware knob. 57 % at 6.5:1: the owner, 2026-12-09
LEAD_SLOT6 = 8.5                                   # the lead slot's height: a slot through the east rail and its thick end from the window back to the plate, about the middle of the motor's travel: the bushing and R3's 1.0 either side. 0: none
R2_PLUG = 1.0                                      # R2 as rewritten: round a plug in every opening
BEND_X = 4.0                                       # ASSUMED rule: no wire bent tighter than this many diameters (inside radius)
CH6_ANGLE, CH6_W, CH6_TOP = 30.0, 16.0, 12.5       # one channel in the sole's underside, to the east bay: degrees from east (midway between the foot screws at 0 and 60), width, top above the flange
CH6_W_SKIN = 24.0                                  # outside the boss, past the foot screws, the channel is this wide
JOINT_CB6 = 6.0                                    # the joint screws' counterbore in the sole's underside (build_tilt.py:350: Ø6.0, 3.4 deep): the rise ends WALL_MIN6 before it (review B16)
RISE6 = (1.0, 24.0)                                # the rise through the sole in the east bay, from the rail to the joint's flange: behind the front wall's inside by, and its length along y
WINDOW6 = (15.0, (38.5, 57.5))                     # a window in the east rail at the motor's tail, from the front wall back, and its z: the motor's lead bushing stands in it, at any place of the slot, with R2 round it (S1-32; it was 12.0 long and 34.5 .. 63.5 for a PHR-6 sideways; 15.0 takes the bushing of a body from 38 to 40 long: the rail under it is the lower rail's root now)
PORT6 = ((22.5, 37.0), (34.5, 64.5))               # the port in the arm's face before that window (x, z), a slot under the disc: the four camera cables leave by it, and pliers reach the motor's plug through it
STRAIN6 = (40.0, 41.5, (4.0, 5.5))                 # the strain relief: a boss on the east side wall, its rear face at this y, the screw at this z; a printed saddle with two notches (wide, deep), one M3 from the back
WALL_MIN6 = 1.6                                    # least printed wall beside the channel (TLT-42's thinnest wall)
SPIGOT6 = (19.8, 1.0)                              # the sole's spigot in the flange's recess (TLT-01): diameter, height; height 0 is no spigot
SOLE_BORE6 = SPIGOT6[0] - 2 * WALL_MIN6            # 16.6: the bore through the sole and its spigot (S1-29; it was the pan shaft's 18, a ring of 0.9 that the mouth's break and the channel cut to a film)
SOLE_MOUTH6 = 0.3                                  # the break on the spigot's lower inner edge (TLT-04: the bore's mouth)
SPIGOT_GAP6 = 75.0                                 # degrees to each side of the channel's centre line where the spigot is left out (S1-30, the owner's choice: its 1.0 x 1.6 arc over the channel printed over air); the ends are radial, so 1.6 thick
CH6_FLOOR = 1.6                               # S1-33 (sixth review B1): a floor under the channel, the sole's own, from the mouth's edge to the boss's edge (where the skin takes over): the cables lie on it and never on the pan flange's top, whichever hand the yoke stands in. 0: none, the channel is open onto the flange
MOUTH6 = (8.0, 2.2, 5.8)                           # the mouth, along the channel from the pan axis: the floor's edge, straight and square to the channel (so the floor prints as a plain bridge from wall to wall; an edge round the bore would hang over air as S1-30's arc did);
#                                                    a gusset in each lower corner of the channel before that edge, on 45 degrees from the wall (a corbel, no support), its leg; and where the gussets start. They keep the wires off the recess's rim where the floor cannot be
MOUTH_R6, MOUTH_R_MIN6 = 1.2, 0.8                  # the round on the floor's upper edge, where the cables turn into the channel (TLT-04's rounded mouth), and its least: ASSUMED rule, half the thickest wire (1.6). The edge's lower corner is broken SOLE_MOUTH6. All knobs
SPIGOT_WRAP_MIN6 = 200.0                           # degrees of spigot left at least (a knob): over half a turn, so it centres the sole in every direction
KEY_HEX = 2.5 / math.cos(math.radians(30))         # a 2.5 mm key across its corners
PLIERS = (6.0, 3.0, 40.0)                          # ASSUMED, the owner's to confirm on a fit print: long-nose pliers, jaw width, jaw thickness, reach. The motor's plug is mated and pulled with them
GRIP = (14.0, 14.0)                                # ASSUMED, the owner's to confirm on a fit print: a finger's zone, wide and deep, on two opposite sides of a plug. The sensor's plug is mated and pulled by hand

# ---- TLT-45: the sensor group (--sensor). Every number here is a knob of the sensor group, not a requirement. y is given as in the fifth pass (MAGNET5, BOARD5, ...); --sensor and --cables shift it to the form's frame ----
SPIGOT_D, HUB_HOLE_D = 10.0, 11.0                  # the spigot on the shaft's rear end (one piece with it, B1), and the hole in the pulley's hub it passes through: the pulley touches it nowhere
MAGNET_D, MAGNET_H, POCKET_D = 6.0, 2.5, 6.1       # the magnet, and its pocket in the spigot's end (flush with it)
PULLEY_PLAY5 = 0.3                                 # the pulley's radial play on the shaft, per side (review B1: tabs 4.6 in grooves of 5.2)
TIE_SEAT5, TIE_SCREW5 = 6.0, (5.5, 3.0, 3.0)       # the tie heads' seat in the hub (build_tilt.py: holes of 6.0); an M3 DIN 912: head Ø, head height, shank Ø (head top level with the magnet's face)
TIE_HOLE5 = 3.4                                    # ASSUMED, as build_tilt.py's m3_clear_d: the ties' holes through the shaft's wall (only to say what they take off the section)
SHAFT_END5 = MAGNET5 - 6.0 - 0.5 - 0.5             # 59.7: where the shaft ends in the pulley, as build_tilt.py (the web's start, the keyed bore 0.5 short of it, the shaft 0.5 short of that)
TAB_START5 = BEARING5_R[1]                         # 55.4: where the pulley's three tabs start in the shaft's grooves; they run on to the shaft's end
BEARING_BORE5 = 30.0                               # the rear 6806's bore: its inner ring is steel from r 15 out, over BEARING5_R
BRIDGE_SCREW5 = (6.3, 1.7, 3.0, 8.0)               # the bridge's two M3 x 8 DIN 7991: head Ø (build_tilt.py's countersink), head height, shank Ø, length; head flush with the bridge's rear face
BRIDGE_PLATE5 = (13.7, 13.7)                       # the bridge as build_tilt.py:384 draws it: half width and top above the axis of the plate that carries the board (not a V). Not read by anything but --sensor
SHAFT_BORE6 = 8.0                                  # the tilt shaft's bore: no cable goes through it any more; a hole for the draw bar and the punch only (a knob)
SHAFT_G, TWIST_MAX6 = 700.0, 0.10                  # ASSUMED printed PETG: G = E / 2 (1 + nu) = 2000 / 2.8 = about 700 N/mm2 along the layers, less across them; and the twist a knob (degrees) between the camera mount and the magnet
SENSOR_BOARD = (23.0, 23.0, 1.6)                   # the white AS5600 module (TinyTronics 004634, the owner's choice, 2026-12-09): 23 x 23 on the shop's page; thickness ASSUMED; the chip in its centre (the shop's photograph)
SENSOR_HOLE6 = (3.7, 3.0)                          # its four corner holes: Ø3.7 on the shop's page; their centres this far in from the edges, ASSUMED from the photograph
SENSOR_PADS6 = dict(row=("DIR", "SCL", "SDA", "GPO"), far=("VCC", "OUT", "GND"), wires=("GND", "SCL", "SDA", "VCC"))   # S1-35 (sixth review B3), from the shop's photographs: one row of four on one edge, the chip's side up and that edge away from you: DIR on the left;
SENSOR_PADS6["in"] = 2.5                           # a row of three on the opposite edge. The row of four lies east, DIR at the top. ASSUMED until measured: the rows' centre lines this far in from their edges, 2.54 pitch, centred on the edge
LINK_D6, TAIL_MAX6 = 0.5, 0.5                      # ASSUMED: a link of 30 AWG wire over its insulation; and how far the header's tails may stand out of the chip's side once cut
HDR_PITCH_ERR =3 * (2.54 - 2.5)                   # a 2.5 mm header on 2.54 pads over four pins: 0.12 mm across, taken up by the holes
HDR_PIN6 = 1.8                                     # ASSUMED, to be read on the part: the S4B-XH-A's pins from its back end; the body runs on from them to the mouth
HDR5_Z, HDR5_OVER = 0.0, SIDE["XH"]["len"] - HDR_PIN6 - SENSOR_PADS6["in"]   # the S4B-XH-A's centre above the axis (the row is centred on the edge); its mouth this far past the board's east edge: the pins stand in the row
SENSOR_PLUG = HARNESS_PLUG["motor"]                # the cable's unit end: XHP-4, 12.3 x 5.95, 7.5 along the wires (eXH.pdf p.4); the driver end stays PHR-4
HDR_MX = SENSOR_BOARD[0] / 2 + HDR5_OVER           # the header's mouth: x
BRIDGE_NOTCH6 = (HDR_MX - SIDE["XH"]["len"] - R3_PASS, HDR5_Z - SIDE["XH"]["w"] / 2 - R3_PASS)   # the bridge plate is cut away for x >= this and z >= this (x, z from the axis), open to the east and to the top
TIE6 = 65.0                                        # M3 x 65 for the sixth pass's chain, 3.2 longer than the fifth pass's (a knob for the drive group)
TIE_R6 = 11.85                                     # the ties' radius in the sixth pass (TIE_R 12.0 before): the nut pocket as build_tilt.py cuts it then keeps WALL_MIN6 to the shaft's Ø33 shoulder (--drive, B)
SENS_PLUG_END_X = HDR_MX + SIDE["XH"]["mated"] - SIDE["XH"]["len"]   # the mated plug's outer end: eXH.pdf p.2 mated 14.3 less the header's 9.2
SENS_BOARD_OFF = BOARD5 + SENSOR_BOARD[2] - PULLEY5[1]   # the board's rear face behind the 120T's rear face
HDR_TOP5 = SENS_BOARD_OFF + SIDE["XH"]["h"]        # the header's top behind the 120T's rear face
HDR_YMID5 = SENS_BOARD_OFF + SIDE["XH"]["h"] / 2


def rear6(f):
    """The 120T's rear face in form f's frame, as --cables has it (R1's motor and tail, the plate)."""
    return f["xi"] + FORM_T + R1_TAIL + R1_MOTOR + (PLATE5[1] - PLATE5[0]) + PULLEY5[1] - PLATE5[1]


def cyl_gap(d, r1, r2, y1, y2):
    """Least distance between two cylinders along y, axes d apart, radii r1 and r2, over y ranges y1 and y2: a lower bound (exact when one range is outside the other)."""
    return math.hypot(max(d - r1 - r2, 0.0), max(y2[0] - y1[1], y1[0] - y2[1], 0.0))


def _rows(regions, need):
    """Wire places on square grids in rectangles (a, b): need = [(thick d, n), (thin d, n)]. Returns the spare places for the thin wires, or minus the thick ones left over.
    ponytail: rows on a square grid, thick first, so a lower bound; a real packer finds more."""
    (d1, rem), (d2, n2) = need
    thin = 0
    for a, b in regions:
        y = 0.0
        while rem > 0 and y + d1 <= b + 1e-9 and a >= d1:
            k = min(rem, int(a / d1 + 1e-9))
            rem, thin, y = rem - k, thin + int((a - k * d1) / d2 + 1e-9) * int(d1 / d2 + 1e-9), y + d1
        thin += int((b - y) / d2 + 1e-9) * int(a / d2 + 1e-9) if b > y and a > 0 else 0
    return -rem if rem else thin - n2


def rect_fit(plug, W, H, laid, wd):
    """A plug's cross-section with R2 round it in a corner of a W x H opening, the laid cables' wires (kinds) in what is left. Returns (mm to spare on the tighter side, spare wire places)."""
    need = sorted([(wd[k], HARNESS_WIRES * laid.count(k)) for k in ("motor", "sensor")], reverse=True)
    best = None
    for bw, bh in ((plug[0] + 2 * R2_PLUG, plug[1] + 2 * R2_PLUG), (plug[1] + 2 * R2_PLUG, plug[0] + 2 * R2_PLUG)):
        mm = min(W - bw, H - bh)
        spare = max(_rows(r, need) for r in ([(W - bw, H), (bw, H - bh)], [(W - bw, bh), (W, H - bh)])) if mm >= -1e-9 else 0
        best = max(best, (mm, spare)) if best else (mm, spare)
    return best


def _seg_d(p, a, b):
    """Distance in plan from point p to the segment a b."""
    t = max(0.0, min(1.0, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)))
    return math.hypot(p[0] - a[0] - t * (b[0] - a[0]), p[1] - a[1] - t * (b[1] - a[1]))


def _prism_d(p, poly, z0, z1):
    """Distance from point p to a convex prism: a polygon in plan (x, y), from z0 to z1. 0 inside."""
    edges = list(zip(poly, poly[1:] + poly[:1]))
    cr = [(b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) for a, b in edges]
    dxy = 0.0 if all(v >= 0 for v in cr) or all(v <= 0 for v in cr) else min(_seg_d(p, a, b) for a, b in edges)
    return math.hypot(dxy, max(z0 - p[2], p[2] - z1, 0.0))


def boss6(inner):
    """The strain relief's boss (SADDLE6) as three convex prisms round its slot: (name, polygon in plan, z0, z1)."""
    (s0, sw, sd, _), bw, ry, z = SADDLE6["slot"], SADDLE6["west"], STRAIN6[0], SADDLE6["boss_z"]
    face = lambda x: SADDLE6["face"] + inner - x
    return [("the boss's wall west of the slot", [(bw, face(bw)), (s0, face(s0)), (s0, ry), (bw, ry)], *z),
            ("the boss before the slot's floor", [(s0, face(s0)), (s0 + sw, face(s0 + sw)), (s0 + sw, ry - sd), (s0, ry - sd)], *z),
            ("the boss east of the slot", [(s0 + sw, face(s0 + sw)), (inner, SADDLE6["face"]), (inner, ry), (s0 + sw, ry)], *z)]


ROUTE6_OVER = R3_PASS                               # S1-25, a knob: a cable's centre leaves the slot this far above the boss's top before it turns


def wires6(f, zm):
    """The wires that lie still in the arm of form f, from the top of the rise, with the motor's axis at z zm: {run: (bundle's diameter, [(name, (x, y, z)), ...])}.
    build_tilt.py draws these points as they stand (rods and a sphere at each corner, one body); the sensor's run goes on from its last point through the clips of --details, as S1-24 drew it."""
    wd = HARNESS_WIRE_D["assumed"]
    inner = f["half"] - wall6(f)
    rail, top, xi = bay6(f)[2], f["top"], f["xi"]
    wall_in = xi + FORM_T
    lane_x = (PLATE5_HALF + R3_PASS + FIN5[1] + inner) / 2
    plate1 = wall_in + R1_TAIL + R1_MOTOR + PLATE5[1] - PLATE5[0]
    (s0, sw, sd, nd), (z0, z1), ry = SADDLE6["slot"], SADDLE6["boss_z"], STRAIN6[0]
    bm, bs = CABLE_X6 * wd["motor"], CABLE_X6 * wd["sensor"]
    sx = s0 + sw / 2
    # S1-25: every cable stands straight up through the slot and turns over the boss's top; nothing leaves the slot sideways (S1-24 drew the motor's and the camera's cables out of it at z 49.5, through the boss).
    # The slot's depth (boss and saddle) is shared: the camera's cables on its floor, the sensor's in the middle, the tilt motor's last, against the saddle, so its turn forward and down has the room of a full U.
    over = z1 + ROUTE6_OVER                                          # a cable's centre where it leaves the slot
    rm, rs = BEND_X * wd["motor"] + bm / 2, BEND_X * wd["sensor"] + bs / 2   # a bundle's centre line in a bend: BEND_X wires inside it
    ym, yc, ys = ry + nd - bm / 2, ry - sd + bm / 2, ry - sd + (sd + nd) / 2
    sock_y = wall_in + R1_TAIL + LEADS6[0]
    xr = JOINT5[0][0] - JOINT_CB6 / 2 - WALL_MIN6 - R3_PASS - bm / 2   # up the rise's east side, R3 inside its edge: the slot stands partly over the joint's flange, so the trunk goes up beside that flange first
    foot = [("top of the rise, in the east bay", (xr, wall_in + RISE6[0] + 8.0, top)), ("up beside the joint's flange", (xr, ys, top + FLANGE5[1] - FOOT_TOP)), ("under the strain relief's slot", (sx, ys, z0 - 3.0))]
    slot = lambda y: [("into the slot from below", (sx, y, z0)), ("out of the slot's top", (sx, y, over))]
    return {"tilt motor": (bm, foot + slot(ym) + [("turned forward over the boss", (sx, ym - rm, over + rm)), ("over the boss's front", (sx, sock_y + rm, over + rm)), ("turned down before the boss", (sx, sock_y, max(over, zm))),
                                                   ("window in the east rail, to the motor's lead bushing", (rail + 1.5, sock_y, zm))]),
            "camera": (bm, foot + slot(yc) + [("turned forward over the boss", (sx, yc - rm, over + rm)), ("port in the arm's face, at its top", (sum(PORT6[0]) / 2 + 1.0, xi, min(over + rm, PORT6[1][1] - R3_PASS - bm)))]),
            "tilt sensor": (bs, foot + slot(ys) + [("turned back over the saddle", (sx, ys + rs, 55.0)), ("lane beside the plate, outside the fin", (lane_x, plate1 + 3.5, 55.0))])}


def cables():
    """TLT-44: the harness in the arm of form F174S, line by line. Returns the exit code."""
    assert _rows([(3.2, 3.2)], [(1.6, 4), (1.6, 0)]) == 0 and _rows([(3.2, 3.2)], [(1.6, 5), (1.6, 0)]) == -1 and _rows([(3.2, 2.9)], [(1.6, 2), (1.3, 0)]) == 2, "self-check: rows on a square grid"
    assert abs(rect_fit((2.0, 1.0), 4.0, 3.0, [], {"motor": 1.6, "sensor": 1.3})[0]) < 1e-9 and rect_fit((2.1, 1.0), 4.0, 3.0, [], {"motor": 1.6, "sensor": 1.3})[0] < 0, "self-check: a plug with R2 round it"
    assert _prism_d((0.5, 0.5, 0.5), _rect((0, 1), (0, 1)), 0, 1) == 0 and abs(_prism_d((4.0, 5.0, 0.5), _rect((0, 1), (0, 1)), 0, 1) - 5.0) < 1e-9 and abs(_prism_d((0.5, 0.5, 3.0), _rect((0, 1), (0, 1)), 0, 1) - 2.0) < 1e-9, "self-check: a point to a prism"
    f, wd = FORMS6[CAB_FORM], HARNESS_WIRE_D["assumed"]
    kind = lambda c: c.split()[1]
    inner, (room, eaves, rail), (_, slot) = f["half"] - wall6(f), bay6(f), belts6(f)
    wall_in, tail = f["xi"] + FORM_T, f["xi"] + FORM_T + R1_TAIL
    plate = (tail + R1_MOTOR, tail + R1_MOTOR + PLATE5[1] - PLATE5[0])
    rear = plate[1] + PULLEY5[1] - PLATE5[1]                         # the 120T's rear face
    axis = (f["h"] - slot[1], f["h"] - slot[0])                      # the motor's axis, lowest and highest
    boss, skin = PAN_FLANGE_D / 2, SOLE_UNDER + SKIN5
    c, s = math.cos(math.radians(CH6_ANGLE)), math.sin(math.radians(CH6_ANGLE))
    flange_x = JOINT5[0][0] - JOINT_CB6 / 2 - WALL_MIN6              # the rise's east edge: WALL_MIN6 before the joint's front counterbore (review B16; it was the joint's flange, x %.2f)
    rise = ((rail, flange_x), (wall_in + RISE6[0], wall_in + RISE6[0] + RISE6[1]))
    fin = PLATE5_HALF + R3_PASS + FIN5[1]
    lane_x = (fin + inner) / 2
    lid = lambda x: outline6(f, x, LID_T)[1]
    win_y = (wall_in, wall_in + WINDOW6[0])
    sock_y = tail + LEADS6[0]
    bundle = lambda k: (1 + math.sqrt(2)) * wd[k]                    # four wires in a square
    behind = lambda x: (rear + CLR4 + lid(x)) / 2
    head_y = STRAIN6[0] + STRAIN6[2][1] + 3.0                        # the saddle's screw head: the notch's depth and 3 of saddle behind the boss
    places = [(n, f["h"] - centres(t, b)) for n, (t, b) in SETUPS.items()] + [("the slot's top", axis[1]), ("the slot's lowest end", axis[0])]   # the motor's axis, z: running at each ratio, and the slot's ends
    runs = wires6(f, places[0][1])
    common = [("the bore's mouth", (0.0, 0.0, 0.0)), ("channel under the arm's front wall", (22.0 * c, 22.0 * s, CH6_TOP / 2)), ("the boss's edge, foot of the rise", (boss * c, boss * s, skin + 3.0))]
    routes = {"tilt motor": common + runs["tilt motor"][1],
              "tilt sensor": common + runs["tilt sensor"][1] + [("behind the 120T, over the fin", (36.0, behind(36.0), eaves + 5.0)),
                                       ("behind the 120T, up the head", (20.0, behind(20.0), f["h"] - 15.0)), ("the sensor board's header", (SENS_PLUG_END_X, rear + HDR_YMID5, f["h"] + HDR5_Z))]}
    routes.update({cab: common + runs["camera"][1] for cab in CAB_ORDER if cab not in routes})
    parts = [("motor over its slot", (-MOTOR_SQ / 2, MOTOR_SQ / 2), (tail, plate[0]), (axis[0] - MOTOR_SQ / 2, axis[1] + MOTOR_SQ / 2)),
             ("plate over its slot", (-PLATE5_HALF, PLATE5_HALF), plate, (axis[0] + PLATE5_Z[0], axis[1] + PLATE5_Z[2])),
             ("belt, 16T and 120T", None, (plate[1], rear), (axis[0] - T16[3], f["h"] + PULLEY5_R)),
             ("16T's hub and the shaft", (-T16[3], T16[3]), (plate[1], tail + R1_MOTOR + MOTOR_SHAFT), (axis[0] - T16[3], axis[1] + T16[3])),
             ("bearings' block", (-inner, inner), (f["xi"], rear - (PULLEY5[1] - PULLEY5[0]) - CLR4), (eaves, f["h"] + f["half"]))]

    def clear(p):
        """The nearest part to point p: (gap, its name). Per axis, so a lower bound on the distance."""
        out = []
        for name, bx, by, bz in parts:
            bx = bx or (-(hull6(f, p[2]) - R3_PASS), hull6(f, p[2]) - R3_PASS)
            out.append((max(max(lo - v, v - hi) for v, (lo, hi) in zip(p, (bx, by, bz))), name))
        return min(out)

    fails, zeros = [], []

    def line(name, m, text, unit="mm"):
        tag = "    " if m is None else "ok  " if m >= -1e-9 else "FAIL"
        print("  %s %s: %s%s" % (tag, name, "" if m is None else ("%+.2f mm; " % m if unit == "mm" else "%+d %s; " % (m, unit)), text))
        if m is not None and m < -1e-9:
            fails.append(name)
        elif m is not None and abs(m) < 1e-9:
            zeros.append(name)
        return m

    def opening(name, W, H, who, plug=None, laid_all=False):
        """R2 for each cable of `who`, in threading order, through a W x H opening. Returns (worst mm, worst spare places)."""
        worst = (99.0, 10 ** 6)
        for cab in who:
            laid = [kind(q) for q in (CAB_ORDER if laid_all else CAB_ORDER[:CAB_ORDER.index(cab)]) if (laid_all or q in who) and q != cab]
            p = plug or HARNESS_PLUG[kind(cab)]
            mm, spare = rect_fit(p, W, H, laid, wd)
            if mm >= -1e-9 and spare < 0:
                line("R2 %s, %s plug" % (name, cab), spare, "%.2f x %.2f, the plug %.2f x %.2f with %.1f round it passes, but the %d wires laid do not fit beside it" % (W, H, *p[:2], R2_PLUG, HARNESS_WIRES * len(laid)), "wire places")
            else:
                line("R2 %s, %s plug" % (name, cab), mm, "%.2f x %.2f, the plug %.2f x %.2f with %.1f round it; %d wires laid, %s" % (W, H, *p[:2], R2_PLUG, HARNESS_WIRES * len(laid), "spare places %d" % spare if mm >= -1e-9 else "the plug does not pass"))
            worst = (min(worst[0], mm), min(worst[1], spare if mm >= -1e-9 else -1))
        return worst

    print("CABLES (TLT-44, TLT-04) in form %s: sole Ø%.0f, face %+.1f, back r %.1f, half width %.1f, axis %.1f, the sole's top %.1f; R1 motor %.0f, slot %.2f .. %.2f below the axis" % (CAB_FORM, 2 * f["sole"], f["xi"], f["back"], f["half"], f["h"], f["top"], R1_MOTOR, *slot))
    print("inputs: XHP-4 %.2f x %.2f x %.1f, PHR-4 %.1f x %.1f x %.2f (datasheets); the tilt motor %s with flying leads (%s; drawing); ASSUMED from that drawing's scale: its lead bushing %.2f from the tail's end in the east face, %.1f x %.1f, %.1f proud; the sensor cable's unit end an XHP-4 on a side-entry S4B-XH-A on the AS5600 board's rear (--sensor), mouth east at x %.1f, the plug to x %.1f, z %.1f;"
          % (*HARNESS_PLUG["motor"], CAB_PLUG_LEN["motor"], *HARNESS_PLUG["sensor"], CAB_PLUG_LEN["sensor"], MOTOR6["part"], MOTOR6["leads"], LEADS6[0], LEADS6[1], LEADS6[1], LEADS6[2], HDR_MX, SENS_PLUG_END_X, HDR5_Z))
    print("        ASSUMED: wire %.1f (motor) and %.1f (sensor) over the insulation, bend at least %.0f x that; pliers %.0f x %.0f jaws, reach %.0f; a finger's zone %.0f x %.0f; the camera units' plugs no larger than their cable's driver-end plug; key %.0f long"
          % (wd["motor"], wd["sensor"], BEND_X, *PLIERS, *GRIP, KEY_LONG))
    print("        R2 %.1f round a plug, R4 %.0f round a key, roof %.0f, moving to fixed %.1f; boss r %.1f, skin to %.1f above the flange outside it" % (R2_PLUG, R4_SPARE, CHANNEL_ROOF_MIN, CLR4, boss, skin))
    print("layout: one channel %.0f wide (%.0f outside the boss), top %.1f, on a floor of %.1f inside the boss, at %.0f degrees from east; rise x %.2f .. %.2f, y %.1f .. %.1f; window in the east rail y %.1f .. %.1f, z %.1f .. %.1f; port x %.1f .. %.1f, z %.1f .. %.1f; strain relief at x %.1f, y %.1f, z %.1f"
          % (CH6_W, CH6_W_SKIN, CH6_TOP, CH6_FLOOR, CH6_ANGLE, *rise[0], *rise[1], *win_y, *WINDOW6[1], *PORT6[0], *PORT6[1], lane_x, STRAIN6[0], STRAIN6[1]))
    for cab in CAB_ORDER:
        r = bundle(kind(cab)) / 2
        print("%s cable (%s, bundle Ø%.1f): " % (cab, {"motor": "XHP-4 leads", "sensor": "PHR-4 leads"}[kind(cab)], 2 * r) + " -> ".join("%s (%.1f, %.1f, %.1f)" % (n, *p) for n, p in routes[cab]))
        pts = [p for _, p in routes[cab]]
        gap, what = min(clear(tuple(a + (b - a) * i / 40 for a, b in zip(p, q))) for p, q in zip(pts[3:], pts[4:]) for i in range(41))
        line("%s cable clear of motor, plate, belt, pulleys and the bearings' block" % cab, gap - r - CLR4, "nearest: %s at %.2f from its centre line, the bundle's radius %.2f, %.1f asked (from the top of the rise on; under the sole the roof line holds)" % (what, gap, r, CLR4))
    print("past the strain relief's boss (S1-25): x %.1f .. %.1f, z %.1f .. %.1f, front on 45 degrees from y %.1f at the side wall, rear face y %.1f; slot x %.1f .. %.1f. A wire that lies still may touch the arm, not cross it:" % (SADDLE6["west"], inner, *SADDLE6["boss_z"], SADDLE6["face"], STRAIN6[0], SADDLE6["slot"][0], SADDLE6["slot"][0] + SADDLE6["slot"][1]))
    (s0, sw, sd, nd), sdz, ry, hr, te = SADDLE6["slot"], SADDLE6["z"], STRAIN6[0], TIE_SCREW5[0] / 2, RAIL_END6
    for pname, zm in places:
        gaps = [(_prism_d(pt, poly, pz0, pz1) - dia / 2, cab, bname, s0 <= pt[0] <= s0 + sw and ry - sd <= pt[1] <= ry + nd) for cab, (dia, named) in wires6(f, zm).items()
                for (_, p), (_, q) in zip(named, named[1:]) for i in range(41) for pt in [tuple(a + (b - a) * i / 40 for a, b in zip(p, q))] for bname, poly, pz0, pz1 in boss6(inner)]
        worst, clear_ = min(gaps), min(g for g in gaps if not g[3])
        line("TLT-33 no wire's path crosses the boss, motor at %s (axis z %.2f)" % (pname, zm), worst[0], "nearest: the %s cable to %s, where it stands in the slot's line (zero: it lies against the slot's wall, the slot's fit is --details'); outside the slot's line the nearest is the %s cable, %.2f from %s. Every run from the top of the rise, sampled 40 times a leg, less the bundle's radius"
             % (*worst[1:3], clear_[1], clear_[0], clear_[2]))
    front, zr = (f["xi"], wall_in), (f["top"], eaves)
    arm = [("the saddle west of its notch", _rect((SADDLE6["x"], s0), (ry, head_y)), *sdz), ("the saddle behind its notch", _rect((s0, s0 + sw), (ry + nd, head_y)), *sdz), ("the saddle east of its notch", _rect((s0 + sw, SADDLE6["east"]), (ry, head_y)), *sdz),
           ("the saddle's screw head", _rect((lane_x - hr, lane_x + hr), (head_y, head_y + TIE_SCREW5[1])), STRAIN6[1] - hr, STRAIN6[1] + hr),
           ("the east rail under its window", _rect((rail - RAIL_MIN, rail), win_y), f["top"], WINDOW6[1][0]), ("the east rail over its window", _rect((rail - RAIL_MIN, rail), win_y), WINDOW6[1][1], eaves),
           ("the east rail behind its window", _rect((rail - RAIL_MIN, rail), (win_y[1], plate[0])), *zr), ("the rail's thick end", [(rail, te[0]), (te[1], te[0] + te[1] - rail), (te[1], plate[0]), (rail, plate[0])], *zr),
           ("the thick end's flare to the fin", [(te[1], plate[0] - (fin - te[1])), (fin, plate[0]), (te[1], plate[0])], *zr), ("the east fin", _rect((fin - FIN5[1], fin), (plate[0], f["back"])), f["top"], 88.0 - H + f["h"]),
           ("the joint's flange", _rect((FLANGE5[0], inner), (wall_in, f["back"])), f["top"], f["top"] + FLANGE5[1] - FOOT_TOP), ("the lid's boss", _rect((fin - FIN5[1], inner), (LID6["block"][1] + rear - PULLEY5[1], f["back"])), f["top"], LID6["block"][0]),
           ("the east side wall", _rect((inner, f["half"]), (f["xi"], f["back"])), *zr), ("the front wall under the port", _rect((0.0, inner), front), f["top"], PORT6[1][0]), ("the front wall over the port", _rect((0.0, inner), front), PORT6[1][1], eaves),
           ("the front wall west of the port", _rect((0.0, PORT6[0][0]), front), *zr), ("the front wall east of the port", _rect((PORT6[0][1], inner), front), *zr)]
    worst = min((_prism_d(tuple(a + (b - a) * i / 40 for a, b in zip(p, q)), poly, pz0, pz1) - dia / 2, cab, bname, pname) for pname, zm in places for cab, (dia, named) in wires6(f, zm).items()
                for (_, p), (_, q) in zip(named, named[1:]) for i in range(41) for bname, poly, pz0, pz1 in arm)
    line("TLT-33 no wire's path crosses the rest of the arm or the saddle", worst[0], "nearest: the %s cable to %s, motor at %s. Counted: the saddle round its notch and its screw's head, the east rail round its window, its thick end, the fin, the joint's flange, the lid's boss, the side wall and the front wall round the port (a cable lies in the slot and in the notch by construction: zero there is the fit)" % worst[1:])
    line("over the tilt range", None, "these wires lie still in the arm: nothing that tilts stands in the east bay; the belt and the 120T are the lines above, at %.1f. The camera cables' loop outside the port is TLT-25 and TLT-36" % CLR4)
    over, rm = SADDLE6["boss_z"][1] + ROUTE6_OVER, BEND_X * wd["motor"] + bundle("motor") / 2
    line("five cables over the boss, two abreast, under the bearings' block", eaves - (over + rm - bundle("motor") / 2 + 3 * bundle("motor")), "they turn at z %.2f (centre) and lie against one another, three rows of %.2f at most: to z %.2f under the block at %.1f; two abreast are %.2f of the bay's %.2f"
         % (over + rm, bundle("motor"), over + rm - bundle("motor") / 2 + 3 * bundle("motor"), eaves, 2 * bundle("motor"), inner - rail))
    print("shared openings, each plug in the threading order beside the wires laid before it:")
    bore = []
    for i, cab in enumerate(CAB_ORDER):
        laid = [kind(q) for q in CAB_ORDER[:i]]
        need = sorted([(wd[k], HARNESS_WIRES * laid.count(k)) for k in ("motor", "sensor")], reverse=True)
        bore.append(min(max((harness_place(need, r) for r in harness_rects(HARNESS_PLUG[kind(cab)])), default=-1), 99))
        line("R2 bore Ø%.0f, %s plug" % (BORE_D, cab), bore[-1], "as --harness (the plug grown by R3's %.1f): %d wires laid" % (R3_PASS, HARNESS_WIRES * i), "wire places")
    diag = max(math.hypot(CAB_PLUG_LEN[k], HARNESS_PLUG[k][1]) for k in HARNESS_PLUG)
    line("plug turns from the channel into the bore", BORE_D - diag - 2 * R2_PLUG, "seen from the side the longest diagonal is %.2f; it turns over the bore's mouth, %.0f wide, with %.1f round it; the roof is %.1f over the flange" % (diag, BORE_D, R2_PLUG, CH6_TOP))
    shared = [opening("channel over its floor, inside the boss", CH6_W, CH6_TOP - CH6_FLOOR, CAB_ORDER), opening("channel over the skin, outside the boss", CH6_W_SKIN, CH6_TOP - skin, CAB_ORDER), opening("rise through the sole", rise[0][1] - rise[0][0], RISE6[1], CAB_ORDER)]
    short = HARNESS_PLUG["motor"][1] + 2 * R2_PLUG - (CH6_TOP - skin)
    if short > 0:
        print("       growth: the boss (r %.1f) ends before the east bay starts (x %.2f, y %.1f), so a plug lying flat crosses the skin's edge under the roof. The smallest change: the sole's top and the tilt axis %.2f higher (%.2f and %.2f; R6 allows 140),"
              " or no skin under the channel (%.1f) and %.2f higher, or a pan flange of about r %.1f, which reaches under the bay" % (boss, rail, wall_in, short, f["top"] + short, f["h"] + short, SKIN5, short - SKIN5, math.hypot(rail + HARNESS_PLUG["motor"][0] + 2 * R2_PLUG, wall_in + RISE6[0])))
    line("rise meets the channel", min(boss * c - rise[0][0], rise[0][1] - boss * c, boss * s - rise[1][0], rise[1][1] - boss * s), "the channel's centre line leaves the boss at (%.2f, %.2f), inside the rise" % (boss * c, boss * s))
    print("the other openings:")
    # S1-32 (sixth review K1): what stands out of the motor's square is its lead bushing with the four leads. On the way in (tail first, from the back) it runs along the east rail; in place it stands in the window over the slot's travel
    mid, (b_at, b_sq, b_out) = (axis[0] + axis[1]) / 2, LEADS6
    lane_in = R3_PASS - b_out - R3_PASS if not LEAD_SLOT6 else (LEAD_SLOT6 - b_sq) / 2 - R3_PASS
    line("R3 the motor's lead bushing past the east rail on its way in (R1, TLT-10)", lane_in, "the bushing stands %.1f out of the square and the leads leave it sideways; %s"
         % (b_out, "the rail's inner face is %.1f from the motor and solid from y %.1f to the plate at %.1f: no way in" % (R3_PASS, win_y[1], plate[0]) if not LEAD_SLOT6 else
            "a slot through the east rail and its thick end, y %.1f .. %.1f, z %.2f .. %.2f (%.1f high about the middle of the travel, open to the back and into the window): the motor goes in with its axis at z %.2f, the bushing %.1f across with %.1f either side, the leads hanging out into the bay"
            % (win_y[1], plate[0], mid - LEAD_SLOT6 / 2, mid + LEAD_SLOT6 / 2, LEAD_SLOT6, mid, b_sq, (LEAD_SLOT6 - b_sq) / 2)))
    tails = (plate[0] - sum(MOTOR6["body"]), plate[0] - MOTOR6["body"][0] + MOTOR6["body"][1])     # the tail's end for the longest and the shortest body: the face is on the plate
    win = min(win_y[1] - (tails[1] + b_at + b_sq / 2) - R2_PLUG, tails[0] + b_at - b_sq / 2 - win_y[0] - R2_PLUG, axis[0] - b_sq / 2 - R2_PLUG - WINDOW6[1][0], WINDOW6[1][1] - (axis[1] + b_sq / 2 + R2_PLUG))
    line("R2 window in the east rail round the motor's lead bushing, over the slot's travel", win, "the window y %.1f .. %.1f, z %.1f .. %.1f; the bushing y %.2f .. %.2f (a body of %.0f +-%.0f), z %.2f .. %.2f over the travel of %.2f, %.1f round it"
         % (*win_y, *WINDOW6[1], tails[0] + b_at - b_sq / 2, tails[1] + b_at + b_sq / 2, *MOTOR6["body"], axis[0] - b_sq / 2, axis[1] + b_sq / 2, axis[1] - axis[0], R2_PLUG))
    if LEAD_SLOT6:
        ins = [mid + sgn * PLATE5_SCREW[1] for sgn in (-1, 1)]
        line("lead slot: wall to the plate's inserts in the thick end", min(mid - LEAD_SLOT6 / 2 - (ins[0] + INSERT_STD6[1] / 2), ins[1] - INSERT_STD6[1] / 2 - (mid + LEAD_SLOT6 / 2)) - WALL_MIN6, "insert holes Ø%.1f at z %.2f and %.2f; the slot z %.2f .. %.2f; a wall of %.1f asked"
             % (INSERT_STD6[1], *ins, mid - LEAD_SLOT6 / 2, mid + LEAD_SLOT6 / 2, WALL_MIN6))
        # the rail below the slot hangs on the front wall under the window only (its foot stands loose on the sole, the joint's flange starts at |x| 33.5); the rail above it hangs from the roof over its whole length
        pull, root, arm_ = MOTOR_STALL / (16 * 2 / (2 * math.pi) / 1000), WINDOW6[1][0] - f["top"], plate[0] - INSERT_STD6[2] / 2 - wall_in
        sig = pull / 4 * arm_ / (RAIL_MIN * root ** 2 / 6)
        line("lead slot: the rail under it as a beam from the front wall", 10.0 - sig, "ASSUMED the worst: a quarter of the belt's pull at stall (%.1f of %.1f N) lifts its insert, %.1f from the front wall, and nothing else holds it (in fact the jack carries the pull, and the plate ties this insert to the three in full webs): "
             "a root %.1f thick x %.1f high under the window: %.1f N/mm2 across layers (limit 10)" % (pull / 4, pull, arm_, RAIL_MIN, root, sig))
    cams = [q for q in CAB_ORDER if q.split()[0] != "tilt"]
    pw, ph = PORT6[0][1] - PORT6[0][0], PORT6[1][1] - PORT6[1][0]
    prt = opening("port in the arm's face", pw, ph, cams)
    line("port under the disc and over the sole", min(f["h"] - f["half"] - PORT6[1][1], PORT6[1][0] - f["top"]), "the disc's rim comes down to z %.1f; TLT-40's floor of %.0f is the disc's, under the clamp: no cable part touches the disc" % (f["h"] - f["half"], FLANGE_MIN))
    line("sensor cable behind the 120T, under the lid", lid(lane_x) - rear - CLR4 - bundle("sensor"), "at |x| %.1f the lid's inside is at y %.2f, the 120T's rear face at %.1f with %.1f clear: %.2f for a bundle of %.2f; the lid is off while it is laid"
         % (lane_x, lid(lane_x), rear, CLR4, lid(lane_x) - rear - CLR4, bundle("sensor")))
    send = SENS_PLUG_END_X + (BEND_X + 1) * wd["sensor"]
    wire_y = rear + HDR_YMID5 + bundle("sensor") / 2                 # S1-35: past the plug's end only its four wires are left, about the plug's middle; the plug itself is counted to its end, the header's top over its whole length
    line("sensor's plug and its wires' bend under the lid", min(lid(SENS_PLUG_END_X) - (rear + HDR_TOP5), lid(send) - wire_y), "the XHP-4 lies along x under the header's top (y %.2f) to x %.1f, where the lid's inside is at %.2f; its wires (to y %.2f) turn down by x %.1f, where the lid's inside is at %.2f"
         % (rear + HDR_TOP5, SENS_PLUG_END_X, lid(SENS_PLUG_END_X), wire_y, send, lid(send)))
    print("bends (inside radius %.0f x the wire, so %.1f outside for a motor wire):" % (BEND_X, (BEND_X + 1) * wd["motor"]))
    for name, roomy in (("up the bore into the channel", BORE_D), ("from the channel up the rise", f["top"] - skin), ("out of the motor's lead bushing, up the bay before the boss", SADDLE6["face"] + inner - sock_y - (MOTOR_SQ / 2 + LEADS6[2])), ("from the rise back into the strain relief", runs["camera"][1][2][1][1] - rise[1][0])):
        line("bend %s" % name, roomy - (BEND_X + 1) * wd["motor"], "%.2f of room for the turn" % roomy)
    ym = runs["tilt motor"][1][3][1][1]
    line("bend the tilt motor's cable over the boss, forward and down to the window", ym - sock_y - 2 * rm, "a full U on the bundle's centre line (r %.2f: %.0f wire diameters inside it): from y %.2f in the slot, where it lies last against the saddle, to the lead bushing's y %.2f; %.2f needed. The U takes up the motor's %.2f of travel"
         % (rm, BEND_X, ym, sock_y, 2 * rm, axis[1] - axis[0]))
    line("bend out of the slot's top, under the bearings' block", eaves - over - rm - bundle("motor") / 2, "a quarter turn from z %.1f, %.1f over the boss's top (a knob, ROUTE6_OVER); the block at z %.1f" % (over, ROUTE6_OVER, eaves))
    print("structure and reach:")
    line("R5 roof over the channel (TLT-40)", f["top"] - CH6_TOP - CHANNEL_ROOF_MIN, "the sole's top %.1f, the channel's top %.1f: %.1f (at least %.0f); the sole is cut through only in the rise, under the bay; nothing is cut under the motor's room"
         % (f["top"], CH6_TOP, f["top"] - CH6_TOP, CHANNEL_ROOF_MIN))
    line("wall between the channel and the foot screws", YOKE_R * s - CH6_W / 2 - 2.75 - WALL_MIN6, "the screws at 0 and 60 degrees on r %.0f are %.2f from the centre line; half the channel %.1f, a head's radius 2.75, a wall of %.1f" % (YOKE_R, YOKE_R * s, CH6_W / 2, WALL_MIN6))
    sp_d, sp_h = SPIGOT6
    line("sole's spigot: a wall of 0 or at least %.1f round the bore (TLT-01, TLT-28)" % WALL_MIN6, None if sp_h == 0 else min((sp_d - SOLE_BORE6) / 2 - WALL_MIN6, SOLE_BORE6 - BORE_D, (CENTRE_D - sp_d) / 2, CENTRE_H - sp_h, 1.0 - sp_h),
         "Ø%.1f x %.1f in the flange's recess of Ø%.0f x %.1f, the bore through it Ø%.1f: a ring %.2f wide; the bore at least %.0f (TLT-01: R2's lines above are calculated on %.0f), the spigot at most 1.0 high"
         % (sp_d, sp_h, CENTRE_D, CENTRE_H, SOLE_BORE6, (sp_d - SOLE_BORE6) / 2, BORE_D, BORE_D))
    over_ch = math.degrees(math.asin(CH6_W / SOLE_BORE6))
    line("sole's spigot: none over the channel, and over half a turn left (TLT-01, TLT-42)", None if sp_h == 0 else min(SPIGOT_GAP6 - over_ch, 360.0 - 2 * SPIGOT_GAP6 - SPIGOT_WRAP_MIN6),
         "left out %.0f degrees to each side of the channel's centre line, radial ends; the channel (%.0f wide) meets the bore (Ø%.1f) at %.1f degrees; %.0f degrees of ring left, at least %.0f. The cables turn over the mouth's edge there (the lines below)"
         % (SPIGOT_GAP6, CH6_W, SOLE_BORE6, over_ch, 360.0 - 2 * SPIGOT_GAP6, SPIGOT_WRAP_MIN6), "deg")
    # S1-33 (sixth review B1): what of the pan flange's top lies open under the channel, read from pan_layout, with the yoke in either hand (TLT-05)
    hands, hr_, rim, (ms, mg, m0) = (CH6_ANGLE, CH6_ANGLE + 180.0), PAN.TIE_HEAD_D / 2, PAN.CENTRE_D / 2, MOUTH6
    pit, pa, pb = min((abs(PAN.TIE_R * math.sin(math.radians(b_ - a_))) - CH6_W / 2 - hr_, a_, b_) for a_ in hands for b_ in PAN.TIES if PAN.TIE_R * math.cos(math.radians(b_ - a_)) + hr_ > 0)
    toe = CH6_W / 2 - mg
    hid = min(rim - math.hypot(m0, CH6_W / 2), rim - math.hypot(ms, toe))       # the opening at the flange's level is the channel's width before the gussets and their toes' width from there to the floor's edge: its farthest corners from the pan axis
    line("TLT-04 no cable meets the pan flange's top, the yoke in either hand (TLT-05)", min(hid, boss - (PAN.TIE_R + hr_), CH6_FLOOR - WALL_MIN6) if CH6_FLOOR else min(pit, -PAN.CENTRE_H),
         "pan_layout: the recess Ø%.0f x %.1f has a square rim at r %.1f (the bore's chamfer is at the recess's floor, build_pan.py:313), and the ties' head bores Ø%.1f on r %.1f at %s degrees are pits in the flange's top, r %.1f .. %.1f; the channel, %.0f wide, leaves at %.0f or %.0f degrees: "
         "the nearest pit is the tie at %.0f with the channel at %.0f, its rim %+.2f from the channel's side (negative: under it). %s"
         % (PAN.CENTRE_D, PAN.CENTRE_H, rim, PAN.TIE_HEAD_D, PAN.TIE_R, ", ".join("%d" % t_ for t_ in PAN.TIES), PAN.TIE_R - hr_, PAN.TIE_R + hr_, CH6_W, hands[0], hands[1], pb, pa, pit,
            "A floor of %.1f under the channel, the sole's own and so the same in both hands, from a straight edge %.1f from the pan axis to the boss's edge (r %.1f, where the skin goes on), and a 45 degree gusset of %.1f in each lower corner from %.1f to that edge: "
            "what is open at the flange's level reaches r %.2f at most, %.2f inside the rim; the pits end at r %.1f, under the floor; the floor's least is %.1f (WALL_MIN6)" % (CH6_FLOOR, ms, boss, mg, m0, rim - hid, hid, PAN.TIE_R + hr_, WALL_MIN6) if CH6_FLOOR else
            "No floor: the channel is open onto the flange, the cables turn over the square rim (%.1f high) and lie across what is under the channel" % PAN.CENTRE_H))
    line("TLT-04 the mouth's edge is rounded, and straight so it prints", min(MOUTH_R6 - MOUTH_R_MIN6, CH6_FLOOR - MOUTH_R6),
         "a round of r %.1f on the floor's upper edge, %.1f from the pan axis and %.0f long from wall to wall; least %.1f (MOUTH_R_MIN6: half a wire of %.1f, ASSUMED); the floor is %.1f, its lower corner broken %.1f. The sole prints top down: the floor is a bridge of %.0f between the channel's walls and the gussets grow from the walls on 45 degrees"
         % (MOUTH_R6, ms, CH6_W, MOUTH_R_MIN6, wd["motor"], CH6_FLOOR, SOLE_MOUTH6, CH6_W))
    line("mouth: the bore's 16 stays clear, and a plug with R2 round it lies over the gussets", min(ms - BORE_D / 2, math.hypot(m0, toe) - BORE_D / 2, CH6_FLOOR - (mg - (CH6_W / 2 - HARNESS_PLUG["motor"][0] / 2 - R2_PLUG))) if CH6_FLOOR else None,
         "the floor's edge is %.2f and the gussets' nearest corner %.2f outside the Ø%.0f that TLT-01 asks and R2's lines are calculated on (the sole's bore is Ø%.1f elsewhere); at the side of an XHP-4 with R2's %.1f (%.2f from the centre line) a gusset is %.2f high, the floor %.1f"
         % (ms - BORE_D / 2, math.hypot(m0, toe) - BORE_D / 2, BORE_D, SOLE_BORE6, R2_PLUG, HARNESS_PLUG["motor"][0] / 2 + R2_PLUG, mg - (CH6_W / 2 - HARNESS_PLUG["motor"][0] / 2 - R2_PLUG), CH6_FLOOR))
    entry, out = inner - fin, KEY_LONG - (outline6(f, lane_x)[1] - head_y)
    line("R4 strain relief's screw, a 2.5 key from the back", min((entry - KEY_HEX) / 2 - R4_SPARE, out - R4_SPARE, plate[0] - head_y),
         "one M3 along y at x %.1f, z %.1f, its head at y %.1f, %.1f before the plate; the key passes beside the plate, %.1f wide between fin and side wall: %.2f round it; long arm %.0f, %.2f stands out of the arm's back"
         % (lane_x, STRAIN6[1], head_y, plate[0] - head_y, entry, (entry - KEY_HEX) / 2, KEY_LONG, out))
    line("strain relief's two notches", None, "each %.1f x %.1f = %.1f mm2 for twelve wires that lie loose in %.1f mm2: the saddle squeezes them (how hard is the print's to show)"
         % (*STRAIN6[2], STRAIN6[2][0] * STRAIN6[2][1], sum(HARNESS_WIRES * 3 * wd[k] ** 2 for k in wd) / 2))
    gx = HDR_MX + GRIP[0]
    line("fingers at the sensor's plug, the lid off", math.sqrt(inner ** 2 - gx ** 2) - (HDR5_Z + SENSOR_PLUG[0] / 2) - GRIP[1], "fingers (ASSUMED, a fit print): above and below the plug a zone %.0f wide and %.0f deep, open to the back; the head's inside is %.1f from the axis at x %.1f. The sensor group is --sensor (TLT-45)"
         % (*GRIP, math.sqrt(inner ** 2 - gx ** 2), gx))
    print("the fifth review's findings:")
    line("K1 the route is swept for the housings on the parts list", min([m for m, _ in shared] + [prt[0], win]), "XHP-4 and PHR-4 from JST's datasheets; the tilt motor has no plug of its own (flying leads, S1-32) and no in-line pair is left. This is the tightest opening of all above")
    line("B6 the motor's leads are laid with their plug on", min(lane_in, win), "the leads are the motor's own: they hang out through the lead slot as the motor goes in and stand in the window when it is home; their XHP-4 leads the way down rise, channel and bore (the lines above). No lane beside the motor is used (it is %.1f)" % R3_PASS)
    line("B7 all sixteen camera wires reach a port", prt[1] if prt[0] >= 0 and HARNESS_WIRES * len(cams) == 16 else -1, "%d wires in four cables through the one port, in the east bay where they rise; the spare places beside the twelve laid when the fourth plug passes" % (HARNESS_WIRES * len(cams)), "wire places")
    line("B8 the last plug beside the five cables laid", min(bore + [sp for _, sp in shared]), "the fewest spare places in bore, channel and rise, over all six plugs in order (-1: a plug that does not pass)", "wire places")
    print("threading order (lid off; each cable from its unit towards the base, the driver-end plug leading):")
    how = {"tilt motor": "the motor on its plate hangs out of the open back; its leads (the housing they come with cut off, an XHP-4 crimped on) from the east bay down the rise, along the channel, down the bore; then the motor in, tail first, its bushing in the lead slot (--drive, step 3)", "tilt sensor": "from the head down behind the 120T, outside the fin, into the east bay, down the rise, channel and bore"}
    for i, cab in enumerate(CAB_ORDER, 1):
        print("  %d. %s: %s" % (i, cab, how.get(cab, "in through the port from the camera's side, down the rise, channel and bore")))
    print("  7. lay all six in the boss's slot from the open back: the four camera cables first, on the slot's floor, then the sensor's, the tilt motor's last; screw the saddle on from the back. Each cable stands up out of the slot's top and turns over the boss: the camera's forward to the port's top, the motor's forward and down before the boss to the window, the sensor's back over the saddle into the lane; mate the sensor's plug by hand; clip the sensor's cable behind the 120T; lid on")
    print("removal order (the harness stays in the base, but for the tilt motor's leads, which stay on the motor):")
    for i, step in enumerate(["camera off, lid off (its screws)", "unplug the four camera cables at their units and draw them back in through the port", "pull the sensor's plug by hand and unclip its cable; unplug the tilt motor's XHP-4 at the driver board",
                              "undo the strain relief's screw from the back and take the saddle out", "undo the six foot screws (the two under the motor are the drive group's, R4)",
                              "lift the yoke about 30 mm and feed each unit end down the rise and out under the sole, and draw the tilt motor's XHP-4 up through bore, channel and rise beside the 20 wires that stay (checked below); lift the yoke off"], 1):
        print("  %d. %s" % (i, step))
    for n, W, Ht in (("rise", rise[0][1] - rise[0][0], RISE6[1]), ("channel over the skin", CH6_W_SKIN, CH6_TOP - skin), ("channel over its floor, inside the boss", CH6_W, CH6_TOP - CH6_FLOOR)):
        opening("on the way back, %s" % n, W, Ht, ["tilt motor"], None, True)
    need = sorted([(wd[k], HARNESS_WIRES * [kind(q) for q in CAB_ORDER[1:]].count(k)) for k in ("motor", "sensor")], reverse=True)
    line("R2 on the way back, bore Ø%.0f, tilt motor plug" % BORE_D, min(max((harness_place(need, r) for r in harness_rects(HARNESS_PLUG["motor"])), default=-1), 99), "as --harness: the XHP-4 comes up beside the %d wires that stay" % (HARNESS_WIRES * (len(CAB_ORDER) - 1)), "wire places")
    print("RESULT: %d FAIL%s; zero margin: %s" % (len(fails), ": " + "; ".join(fails) if fails else "", "; ".join(zeros) or "none"))
    return 1 if fails else 0


def sensor():
    """TLT-45, TLT-18, TLT-19: the sensor group in the arm of form F174S, line by line. Returns the exit code."""
    assert abs(cyl_gap(10.0, 1.0, 2.0, (0.0, 1.0), (3.0, 4.0)) - math.hypot(7.0, 2.0)) < 1e-9 and cyl_gap(1.0, 1.0, 2.0, (0.0, 5.0), (1.0, 2.0)) == 0.0, "self-check: the gap between two cylinders"
    assert abs(rear6(FORMS6[CAB_FORM]) - FORMS6[CAB_FORM]["xi"] - (chain6(lift=0.0)[1][2] - (BRIDGE5[1] - PULLEY5[1]))) < 1e-9, "self-check: rear6 against chain6"
    f, wd = FORMS6[CAB_FORM], HARNESS_WIRE_D["assumed"]
    fails, zeros = [], []

    def line(name, m, text, unit="mm"):
        tag = "    " if m is None else "ok  " if m >= -1e-9 else "FAIL"
        print("  %s %s: %s%s" % (tag, name, "" if m is None else "%+.2f mm; " % m if unit == "mm" else "%+.4f %s; " % (m, unit), text))
        if m is not None and m < -1e-9:
            fails.append(name)
        elif m is not None and abs(m) < 1e-9:
            zeros.append(name)

    inner, dy = f["half"] - wall6(f), rear6(f) - PULLEY5[1]            # dy: the fifth pass's y to this form's
    lid = lambda x: outline6(f, x, LID_T)[1]
    wall_x = lambda z: math.sqrt(inner ** 2 - z ** 2)                    # the head's inside at height z above the axis
    hw, hl, hh, hm = (SIDE["XH"][k] for k in ("w", "len", "h", "mated"))
    hx, hz, hy = (HDR_MX - hl, HDR_MX), (HDR5_Z - hw / 2, HDR5_Z + hw / 2), (BOARD5 + SENSOR_BOARD[2], BOARD5 + SENSOR_BOARD[2] + hh)
    mag = (MAGNET5 - MAGNET_H, MAGNET5)
    print("SENSOR (TLT-45, TLT-18, TLT-19) in form %s: magnet face y %.2f, board's front %.2f (chip %.2f), rear %.2f, header to %.2f; the fifth pass's y moved by %+.2f (the 120T's rear face at %.2f)" % (CAB_FORM, MAGNET5 + dy, BOARD5 + dy, BOARD5 - CHIP_H + dy, hy[0] + dy, hy[1] + dy, dy, rear6(f)))
    print("inputs: spigot Ø%.1f through a hub hole of Ø%.1f, magnet Ø%.1f x %.1f in a pocket of Ø%.1f; pulley's play %.1f a side (review B1); M3 head Ø%.1f x %.1f, seat Ø%.1f at r %.2f; JST S4B-XH-A %.1f wide, %.1f long, %.1f high, mated %.1f (eXH.pdf p.2, p.5); XHP-4 %.2f x %.2f x %.1f (p.4)"
          % (SPIGOT_D, HUB_HOLE_D, MAGNET_D, MAGNET_H, POCKET_D, PULLEY_PLAY5, TIE_SCREW5[0], TIE_SCREW5[1], TIE_SEAT5, TIE_R6, hw, hl, hh, hm, *SENSOR_PLUG, CAB_PLUG_LEN["motor"]))
    print("        the AS5600 board %.0f x %.0f x %.1f with the chip in its centre (the shop's page and photographs; its pads' places ASSUMED, see B3); the header's centre %.1f above the axis, its mouth %.1f past the board's edge (its pins %.1f from its back end, ASSUMED); "
          "G = %.0f N/mm2 of printed PETG (a print across its layers is weaker); ties' holes Ø%.1f; wire Ø%.1f, bend %.0f x that" % (*SENSOR_BOARD, HDR5_Z, HDR5_OVER, HDR_PIN6, SHAFT_G, TIE_HOLE5, wd["sensor"], BEND_X))
    print("the magnet in the shaft's own end (B1):")
    line("spigot's wall round the magnet's pocket", (SPIGOT_D - POCKET_D) / 2 - WALL_MIN6, "Ø%.1f round a pocket of Ø%.1f: %.2f; least %.1f (WALL_MIN6)" % (SPIGOT_D, POCKET_D, (SPIGOT_D - POCKET_D) / 2, WALL_MIN6))
    line("spigot in the pulley's hub hole", (HUB_HOLE_D - SPIGOT_D) / 2 - PULLEY_PLAY5, "%.2f a side against the pulley's play of %.1f: the pulley's hub meets the spigot nowhere" % ((HUB_HOLE_D - SPIGOT_D) / 2, PULLEY_PLAY5))
    line("hub hole to the tie heads' seats", TIE_R6 - TIE_SEAT5 / 2 - HUB_HOLE_D / 2 - WALL_MIN6, "%.2f of hub between the hole (Ø%.0f) and the three seats (Ø%.1f at r %.2f); least %.1f" % (TIE_R6 - TIE_SEAT5 / 2 - HUB_HOLE_D / 2, HUB_HOLE_D, TIE_SEAT5, TIE_R6, WALL_MIN6))
    free = MAGNET5 - SHAFT_END5
    line("spigot's free length (information)", None, "from the shaft's end in the pulley (y %.1f, as build_tilt.py) to the magnet's face (y %.1f): %.1f mm, %.2f of its diameter" % (SHAFT_END5 + dy, MAGNET5 + dy, free, free / SPIGOT_D))
    line("B1 the magnet turns with the shaft", (HUB_HOLE_D - SPIGOT_D) / 2 - PULLEY_PLAY5, "the play between magnet and shaft is zero by construction (spigot and shaft are one piece); the pulley's play of %.1f a side does not reach it: the spigot's clearance in the hub hole is %.2f" % (PULLEY_PLAY5, (HUB_HOLE_D - SPIGOT_D) / 2))
    line("magnet within 0.3 mm of the centre line (information)", None, "cannot be calculated for a print: it is the spigot's printed runout and the pocket's position, for the fit print (TLT-19)")
    print("no steel within 5 mm of the magnet (TLT-19), the magnet's surface to the nearest surface of:")
    foot = math.hypot(BRIDGE5_FEET[0][0], H - BRIDGE5_FEET[0][1])
    for name, d, r, ys in (("a tie screw's head", TIE_R6, TIE_SCREW5[0] / 2, (MAGNET5 - TIE_SCREW5[1], MAGNET5)), ("a tie screw's shank", TIE_R6, TIE_SCREW5[2] / 2, (MAGNET5 - TIE_SCREW5[1] - TIE6, MAGNET5 - TIE_SCREW5[1])),
                           ("a bridge screw's head", foot, BRIDGE_SCREW5[0] / 2, (BRIDGE5[1] - BRIDGE_SCREW5[1], BRIDGE5[1])), ("a bridge screw's shank", foot, BRIDGE_SCREW5[2] / 2, (BRIDGE5[1] - BRIDGE_SCREW5[3], BRIDGE5[1]))):
        g = cyl_gap(d, MAGNET_D / 2, r, mag, ys)
        line("TLT-19 %s" % name, g - 5.0, "%.2f away: its axis %.2f from the centre line, radius %.2f, y %.1f .. %.1f; the magnet y %.1f .. %.1f" % (g, d, r, ys[0] + dy, ys[1] + dy, mag[0] + dy, mag[1] + dy))
    g = math.hypot(max(BEARING_BORE5 / 2 - MAGNET_D / 2, 0.0), max(mag[0] - BEARING5_R[1], 0.0))
    line("TLT-19 the rear bearing's inner ring (6806)", g - 5.0, "%.2f away: bore Ø%.0f, ring y %.1f .. %.1f, %.1f behind it" % (g, BEARING_BORE5, BEARING5_R[0] + dy, BEARING5_R[1] + dy, mag[0] - BEARING5_R[1]))
    print("the shaft's twist between the camera mount and the magnet (TLT-45):")
    J = math.pi / 32 * (SHAFT_D ** 4 - SHAFT_BORE6 ** 4)
    Jn = J - 3 * (math.pi / 32 * TIE_HOLE5 ** 4 + math.pi / 4 * TIE_HOLE5 ** 2 * TIE_R6 ** 2)
    flange = FORM_XI - DISC_GAP                                          # the flange's rear face: in front of the motor, so it does not move with dy
    L, L_end = TAB_START5 + dy - flange, SHAFT_END5 + dy - flange        # the shaft is dy longer in this form than in the fifth pass's
    twist = lambda j, l: math.degrees(UNBALANCE * 1000 * l / (SHAFT_G * j))
    line("twist from the flange to the pulley's tabs", TWIST_MAX6 - twist(J, L), "%.4f degrees of %.2f allowed: T %.1f N·m (UNBALANCE) over L %.1f (the flange's rear face at y %.1f to the tabs' start at y %.1f; the shaft is %.1f longer than the fifth pass's), Ø%.1f with a bore of Ø%.0f, J %.0f mm4, G %.0f N/mm2 (ASSUMED); "
         "with the ties' three holes taken off J (%.0f): %.4f; to the shaft's end (L %.1f, the tabs' whole length, a bound as the torque is gone by there): %.4f. The spigot carries none"
         % (twist(J, L), TWIST_MAX6, UNBALANCE, L, flange, TAB_START5 + dy, dy, SHAFT_D, SHAFT_BORE6, J, SHAFT_G, Jn, twist(Jn, L), L_end, twist(J, L_end)), "degrees")
    print("the module and its connector (the board's rear face y %.2f, the header %.2f .. %.2f, the plug to x %.1f):" % (hy[0] + dy, hy[0] + dy, hy[1] + dy, SENS_PLUG_END_X))
    line("header and mated plug under the lid (R3)", min(lid(x) for x in (hx[0], SENS_PLUG_END_X)) - (hy[1] + dy) - R3_PASS, "the header's top at y %.2f, the lid's inside at x %.1f (the plug's end) is %.2f; R3 %.1f" % (hy[1] + dy, SENS_PLUG_END_X, lid(SENS_PLUG_END_X), R3_PASS))
    rect = (hx[0], hx[1], hz[0], hz[1])
    feet = [(sx * BRIDGE5_FEET[0][0], BRIDGE5_FEET[0][1] - H) for sx in (1, -1)]
    post = min(math.hypot(max(rect[0] - x, x - rect[1], 0.0), max(rect[2] - z, z - rect[3], 0.0)) for x, z in feet) - POST5_D / 2
    line("header clear of the bridge's posts", post, "posts of Ø%.0f at x +-%.0f, z %.1f below the axis" % (POST5_D, BRIDGE5_FEET[0][0], feet[0][1]))
    pw, pz = BRIDGE_PLATE5
    nx, nz = BRIDGE_NOTCH6
    line("header in the bridge plate's notch", min(hx[0] - nx, hz[0] - nz) - R3_PASS, "the plate (|x| <= %.1f, up to z %.1f, build_tilt.py:384) is cut away for x >= %.1f and z >= %.1f, open east and up; the header's west side is %.2f and its lower end %.2f from the notch's edges: R3 by construction, so +0.00 over the minimum"
         % (pw, pz, nx, nz, hx[0] - nx, hz[0] - nz))
    cover = SENSOR_BOARD[0] * SENSOR_BOARD[1] - max(SENSOR_BOARD[0] / 2 - nx, 0.0) * max(SENSOR_BOARD[1] / 2 - nz, 0.0)
    line("what is left of the plate behind the board (information)", None, "%.0f of the board's %.0f x %.0f = %.0f mm2 (%.0f %%) is still backed by the plate; the notch takes %.1f x %.1f of it" % (cover, *SENSOR_BOARD[:2], SENSOR_BOARD[0] * SENSOR_BOARD[1], 100 * cover / (SENSOR_BOARD[0] * SENSOR_BOARD[1]), SENSOR_BOARD[0] / 2 - nx, SENSOR_BOARD[1] / 2 - nz))
    strip = (nx + pw, nz + pz)
    line("plate's narrowest strip beside the notch", min(strip) - WALL_MIN6, "%.1f between the notch and the plate's west edge (x %.1f), %.1f between it and the plate's lower edge (ASSUMED at z %.1f, the plate's own half width: build_tilt.py's plate runs on down to the V, so this is the least); least %.1f" % (strip[0], -pw, strip[1], -pz, WALL_MIN6))
    plug_out, bend = hm - hl, (BEND_X + 1) * wd["sensor"]
    way = wall_x(hz[1]) - HDR_MX
    line("plug's way in from the east", way - plug_out - bend, "from the mouth (x %.1f) to the head's inside at z %.1f (x %.1f): %.1f; the plug stands %.1f out of the header and its wires' bend (%.0f + 1 x %.1f) %.1f" % (HDR_MX, hz[1], wall_x(hz[1]), way, plug_out, BEND_X, wd["sensor"], bend))
    gx = HDR_MX + GRIP[0]
    line("fingers at the plug, the lid off", math.sqrt(inner ** 2 - gx ** 2) - hz[1] - GRIP[1], "as --cables: a zone %.0f wide and %.0f deep above the plug's upper end (z %.1f), open to the back; the head's inside is %.1f from the axis at x %.1f" % (*GRIP, hz[1], math.sqrt(inner ** 2 - gx ** 2), gx))
    print("header on the board: its pins span z %.2f .. %.2f of the board's +-%.1f (%.2f to the edge); the 2.5 mm pitch on 2.54 pads is %.2f mm off over four pins, taken up by the holes" % (HDR5_Z - 3.75, HDR5_Z + 3.75, SENSOR_BOARD[1] / 2, SENSOR_BOARD[1] / 2 - HDR5_Z - 3.75, HDR_PITCH_ERR))
    pads, tails = SENSOR_PADS6, BOARD5 - MAGNET5 - CLR4
    line("B3 the header sits on pads the chosen board has (S1-35)", (SENSOR_BOARD[1] - 2 * SENSOR_HOLE6[1] - SENSOR_HOLE6[0]) / 2 - (len(pads["row"]) - 1) * 1.27 - 1.0 if pads and len(pads["row"]) == 4 else -4.0,
         "the white module, read from the shop's two photographs (the owner's choice, 2026-12-09): %s in one row of four on one edge, %s on the opposite edge, the chip in the centre, a hole of Ø%.1f in each corner. That row lies east, %s at the top; the header's four pins stand in it, on the rear. "
         "ASSUMED until measured on the board: the row %.1f in from the edge and centred on it, the holes %.1f in from the edges: the row then ends %.2f short of each hole's rim"
         % (", ".join(pads["row"]), ", ".join(pads["far"]), SENSOR_HOLE6[0], pads["row"][0], pads["in"], SENSOR_HOLE6[1], (SENSOR_BOARD[1] - 2 * SENSOR_HOLE6[1] - SENSOR_HOLE6[0]) / 2 - 3 * 1.27))
    line("wiring on that row (information)", None, "the plug's four wires land on %s as %s: the first ties DIR low and the last feeds the board, each over a link of thin wire (Ø%.1f over its insulation, ASSUMED) on the chip's side, along the board's upper and lower edge, to %s and %s, glued down. "
         "The owner checks with a meter first that the GPO pad is not joined to GND (fit test)" % (", ".join(pads["row"]), ", ".join(pads["wires"]), LINK_D6, pads["far"][2], pads["far"][0]))
    line("header's tails and the two links clear of the turning tie heads", tails - max(TAIL_MAX6, LINK_D6), "the tie heads turn at r %.2f .. %.2f, their tops level with the magnet's face; the board's front is %.2f behind it at the smallest gap, %.1f asked between moving and fixed (CLR4): %.2f is left on the chip's side. "
         "The header's four tails come through at r %.1f .. %.1f and are cut to %.1f at most; a link is %.1f thick"
         % (TIE_R6 - TIE_SCREW5[0] / 2, TIE_R6 + TIE_SCREW5[0] / 2, BOARD5 - MAGNET5, CLR4, tails, SENSOR_BOARD[0] / 2 - pads["in"], math.hypot(SENSOR_BOARD[0] / 2 - pads["in"], 3 * 1.27), TAIL_MAX6, LINK_D6))
    tip = MAGNET5 + dy - TIE_SCREW5[1] - TIE6
    line("ties reach their nuts (TLT-47: see --drive)", None, "M3 x %.0f: head seat y %.1f (behind the web), tip at y %.1f; the nuts' place, the thread past them and the disc's floor are the drive group's: --drive has the one line" % (TIE6, MAGNET5 + dy - TIE_SCREW5[1], tip))
    line("shaft's bore (information)", None, "the Ø%.0f bore (SHAFT_BORE6: a hole for the draw bar and the punch only) must end before the spigot, the shaft's rear end closed: open from the camera's side from the flange's front (y %.1f) to the spigot's root (y %.1f), at most %.1f mm; with a closing wall of %.1f (WALL_MIN6) %.1f" % (SHAFT_BORE6, FORM_XI - DISC_GAP - SHAFT_FLANGE[1], SHAFT_END5 + dy, SHAFT_END5 + dy - (FORM_XI - DISC_GAP - SHAFT_FLANGE[1]), WALL_MIN6, SHAFT_END5 + dy - (FORM_XI - DISC_GAP - SHAFT_FLANGE[1]) - WALL_MIN6))
    print("the fifth pass's lines on the sensor, for form %s:" % CAB_FORM)
    rows5 = {n: (m, t) for n, m, t in form5()}
    rows6 = {n: (m, t) for n, m, t in form6(CAB_FORM)}
    m5, t5 = rows5["tie heads to the board"]
    line("tie heads to the board", m5, "from --form5's line, which takes no form: a difference of y, the same in every form (its y and its M3 x %.0f are the fifth pass's: see the line on the ties for this form); %s" % (TIE5, t5))
    m5, t5 = rows5["bridge posts clear of the 120T's flange"]
    line("bridge posts clear of the 120T's flange", m5, "from --form5's line, which takes no form: it uses the posts' offsets from the axis (%.1f below it), so the form changes nothing; %s" % (H - BRIDGE5_FEET[0][1], t5.split(";")[0]))
    line("sensor bridge to the lid", lid(11.0) - (BRIDGE5[1] + dy) - 0.5, "recomputed as --form5's, for this form (that one takes form E's lid): the bridge's rear face at y %.2f, the lid's inside at x 11 is %.2f" % (BRIDGE5[1] + dy, lid(11.0)))
    m6, t6 = rows6["R1 depth, sensor bridge"]
    line("R1 depth, sensor bridge", m6, "from --form6 for form %s: %s" % (CAB_FORM, t6))
    print("RESULT: %d FAIL%s; zero margin: %s" % (len(fails), ": " + "; ".join(fails) if fails else "", "; ".join(zeros) or "none"))
    return 1 if fails else 0


# ---- TLT-46, TLT-47: the drive group (--drive). Every number here is a knob of the drive group, not a requirement. y is given in the form's frame (--cables, --sensor): the fifth pass's y plus dy = rear6(f) - PULLEY5[1] ----
# A. the belt's tension (TLT-46): a jack on the axis. An M3 hex bolt hangs from a nyloc nut held in the bearings' block, its head down on a lug of the motor's plate; turned out of the nut it pushes the plate
#    down its slots. Nothing reaches below the lug (the bolt draws up into the block), no printed thread or pin carries the belt, nothing swings past the sensor's posts. Each number is Claude's choice.
M3N = (5.5, 4.0, (7.0, 0.5), 2.5, 0.5)             # M3 nyloc: across flats, high; its washer (diameter, thickness); the screw's core diameter (for Euler), its pitch
THREADS_UNDER6 = 2                                 # threads of the bolt that stand past its nut at the slot's lowest end
JACK6 = (5.5, 2.0, 25.0)                           # ASSUMED from the standard, by memory: M3 x 25 hex head ISO 4017 (DIN 933): across flats, head height, length
JACK_IN6, JACK_FIT6 = 0.3, 0.2                     # the nut's rear corner sits this far inside the block's rear face (its slot is open to the back); the slot is this much higher than the nut
LUG6 = (6.0, 6.0)                                  # the plate's lug (build_tilt.py:374): half width (the second figure, how far the cam's lug stood behind the plate, went with the cam)
BOSS_HOLE6 = 11.2                                  # the motor's boss hole in the plate (build_tilt.py:377: Ø22.4)
STEEL_E6 = 200000.0                                # N/mm2
BUCKLE6 = 3.0                                      # factor against buckling
ACROSS6 = 10.0                                     # N/mm2 allowed in printed PETG across its layers (tilt_calc.py:23 ACROSS; TLT-27)
SPAN55 = (13.0, 3.0, 80.0, 6.0)                    # ASSUMED 5.5 mm open spanner: head wide, head thick, handle long, handle wide; jaws at 15 degrees, so a swing of 30 degrees works
SPAN_SWING6 = 30.0                                 # the handle's swing: +-15 degrees about the direction out of the open back (the jaws' 15 degrees centre the window by turning the spanner over)
BELT_T6 = 4.0                                      # ASSUMED: the band a belt strand fills across its run: the belt's thickness and a tooth, inwards from hull6's outer edge
GT2_IN6 = 1.0                                      # ASSUMED GT2: the teeth's tips stand this far inside the pitch line (0.25 + 0.75)
BRIDGE_STEM5 = (15.5, 78.0 - H)                    # the bridge's stem under its plate: half width, its lower edge from the axis. build_tilt.py:384 has 76.0: raised 2.0 to the posts' underside, so the spanner's handle passes
#                                                    under it (its collars round the posts still reach 2.0 lower). Its narrow lower end (x +-5, down to 64.0) kept the cam's pin: it went with the cam
POST_COLLAR6 = (5.5, 2.5)                          # build_tilt.py:386: the bridge's collar round each post: radius, and how far it stands before the bridge
MU6 = 0.3                                          # ASSUMED: friction of the plate and its screws on printed PETG, only for the layouts not chosen
# B. the ties and the hard stop (TLT-47)
NUT3 = (5.5, 6.4, 4.0)                             # M3 nyloc: across flats, across corners, high
TIE_NUT6 = (4.5, 8.5)                              # the nut's place in the shaft flange's pocket, y in the fifth pass's frame: the pocket runs from the flange's front (3.5) to 8.5, 0.5 behind the flange's back, 1.0 free before the nut
TIE_TOL6, TIE_OUT6 = 0.6, 2.0                      # an M3 x 65's length tolerance; the thread that stands past a nyloc nut's far face
FLOOR_HOLE6 = 3.6                                  # the disc's floor: three through holes in line with the ties
SPACER6 = (30.4, 34.5)                             # the printed spacer ring on the shaft between the inner rings: bore, outer diameter. Printed in five lengths in steps of 0.1 (-0.2 .. +0.2), picked on the fit test
SPACER_STEP6, SPACER_N6 = 0.1, 5
SPACER_RADIAL6 = 0.5                               # least radial clearance in the rib's bore
CLAMP6 = 300.0                                     # ASSUMED: the clamp force of one tie
PETG_A6, STEEL_A6, DT6 = 53e-6, 12e-6, 20.0        # expansion per K of PETG and of steel; the warming or cooling asked for
TIE_CORE6 = 2.5                                    # M3's core, for the ties' stiffness
PETG_E6 = 2000.0                                   # ASSUMED, N/mm2: PETG's modulus, only for the second figure of the thermal line
# C. the two foot screws under the arm (R4)
FOOT_THREAD6 = 5.5                                 # the foot screw's travel: M3 x 12, 5.5 mm in the pan flange's insert (SCREWS5, FOOT_HEAD)
KEY_E6 = 1.5                                       # ASSUMED: the 2.5 mm key's engagement in the M3 socket (the standard asks 1.3 at least)
SWING_HEX6 = 60.0                                  # degrees: what a hex needs (review B2)


def _sat(P, Q):
    """Signed separation of two convex polygons by the separating axis theorem: positive is a gap along some axis (a lower bound on the distance), negative the least overlap along the axes."""
    best = -1e9
    for A in (P, Q):
        for (x0, y0), (x1, y1) in zip(A, A[1:] + A[:1]):
            n = math.hypot(x1 - x0, y1 - y0)
            ax_, ay_ = (y1 - y0) / n, -(x1 - x0) / n
            p, q = [ax_ * x + ay_ * y for x, y in P], [ax_ * x + ay_ * y for x, y in Q]
            best = max(best, min(q) - max(p), min(p) - max(q))
    return best


def _rect(xr, yr):
    return [(xr[0], yr[0]), (xr[1], yr[0]), (xr[1], yr[1]), (xr[0], yr[1])]


def _handle(cx, cy, phi, long, wide):
    """A rectangle from (cx, cy), `long` out along a direction phi degrees from +y towards +x."""
    s, c = math.sin(math.radians(phi)), math.cos(math.radians(phi))
    return [(cx + sx * wide / 2 * c + e * long * s, cy - sx * wide / 2 * s + e * long * c) for e, sx in ((0, -1), (0, 1), (1, 1), (1, -1))]


def _ngon(cx, cy, r, n=32):
    return [(cx + r / math.cos(math.pi / n) * math.cos(2 * math.pi * (k + 0.5) / n), cy + r / math.cos(math.pi / n) * math.sin(2 * math.pi * (k + 0.5) / n)) for k in range(n)]


def _band(P, ya, yb):
    """The polygon P (convex) clipped to ya <= y <= yb: its x extent, or None."""
    for lim, keep in ((ya, lambda y: y >= ya), (yb, lambda y: y <= yb)):
        out = []
        for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
            if keep(y0):
                out.append((x0, y0))
            if keep(y0) != keep(y1):
                out.append((x0 + (x1 - x0) * (lim - y0) / (y1 - y0), lim))
        P = out
        if not P:
            return None
    return min(x for x, _ in P), max(x for x, _ in P)


def _sep_obstacle(P, z0, z1, ob):
    """Separation (mm, negative: overlap) of a flat part (polygon P in x, y; z0 .. z1) from an obstacle: ("box", name, xr, yr, zr) or ("cyl", name, px, pz, r, yr), a cylinder along y."""
    if ob[0] == "box":
        return max(_sat(P, _rect(ob[2], ob[3])), z0 - ob[4][1], ob[4][0] - z1)
    _, _, px, pz, r, yr = ob
    xr, xs, ys = _band(P, *yr), [x for x, _ in P], [y for _, y in P]
    xa = xr or (min(xs), max(xs))                                    # beside the cylinder's length the part still clears it by the larger of the gap along y and the gap across
    dx, dz = max(xa[0] - px, px - xa[1], 0.0), max(z0 - pz, pz - z1, 0.0)
    across = math.hypot(dx, dz) - r if dx or dz else -(r + min(px - xa[0], xa[1] - px, pz - z0, z1 - pz))
    return across if xr else max(across, yr[0] - max(ys), min(ys) - yr[1])


def _sweep(cx, cy, z0, z1, obstacles, head, long, wide, swing, step=1):
    """The spanner's head (a disc) and handle (a rectangle out of the open back), turned through +-swing/2 degrees about the nut at (cx, cy): the least separation from the obstacles, and which."""
    best = (1e9, "")
    for k in range(-int(swing / 2), int(swing / 2) + 1, step):
        for P in (_handle(cx, cy, k, long, wide), _ngon(cx, cy, head / 2)):
            for ob in obstacles:
                best = min(best, (_sep_obstacle(P, z0, z1, ob), "%s (%s)" % (ob[1], "handle at %+d degrees" % k if len(P) == 4 else "head")))
    return best


def _box_sep(a, b):
    """Separation of two boxes ((x0, x1), (y0, y1), (z0, z1)): the largest gap along an axis (negative: they overlap, by the least)."""
    return max(max(p[0] - q[1], q[0] - p[1]) for p, q in zip(a, b))


def drive():
    """TLT-46, TLT-47, R1, R3, R4: the drive group in the arm of form F174S, line by line. Returns the exit code."""
    P0, P1 = [(0, 0), (1, 0), (1, 1), (0, 1)], [(3, 0), (4, 0), (4, 1), (3, 1)]
    assert abs(_sat(P0, P1) - 2) < 1e-9 and abs(_sat(P0, [(0.5 + x, y) for x, y in P0]) + 0.5) < 1e-9, "self-check: the separating axis"
    assert _band([(0, 0), (4, 0), (4, 4), (0, 4)], 1, 3) == (0, 4) and _band([(0, 0), (4, 0), (0, 4)], 1, 2) == (0, 3) and _band(P0, 2, 3) is None, "self-check: a polygon clipped to a band"
    assert abs(_sep_obstacle(_rect((-1, 1), (0, 10)), 0, 1, ("cyl", "c", 5, 0.5, 1, (2, 8))) - 3) < 1e-9 and _sep_obstacle(_rect((-1, 1), (0, 10)), 0, 1, ("box", "b", (4, 5), (0, 1), (0, 1))) == 3, "self-check: a part against a cylinder and a box"
    assert abs(_sep_obstacle(_rect((-1, 1), (0, 10)), 0, 1, ("cyl", "c", 5, 0.5, 1, (10.5, 12))) - 3) < 1e-9 and abs(_sep_obstacle(_rect((-1, 1), (0, 10)), 0, 1, ("cyl", "c", 0, 0.5, 1, (14, 15))) - 4) < 1e-9, "self-check: a part beside a cylinder's length"
    h = _handle(0, 0, 90, 10, 2)
    assert all(abs(a - b) < 1e-9 for p, q in zip(h, [(0, 1), (0, -1), (10, -1), (10, 1)]) for a, b in zip(p, q)), "self-check: the handle's rectangle"
    assert _box_sep(((0, 1), (0, 1), (0, 1)), ((3, 4), (0, 1), (0, 1))) == 2, "self-check: two boxes"
    f = FORMS6[CAB_FORM]
    fails, zeros = [], []

    def line(name, m, text, unit="mm"):
        m = None if m is None else round(m, 9) + 0.0
        tag = "    " if m is None else "ok  " if m >= -1e-9 else "FAIL"
        print("  %s %s: %s%s" % (tag, name, "" if m is None else "%+.2f %s; " % (m, unit), text))
        if m is not None and m < -1e-9:
            fails.append(name)
        elif m is not None and abs(m) < 1e-9:
            zeros.append(name)

    inner, dy, (_, slot), eaves = f["half"] - wall6(f), rear6(f) - PULLEY5[1], belts6(f), bay6(f)[1]
    wall_in, tail = f["xi"] + FORM_T, f["xi"] + FORM_T + R1_TAIL
    face = tail + R1_MOTOR                                           # the motor's face, where the plate starts
    plate = (face, face + PLATE5[1] - PLATE5[0])
    rear = plate[1] + PULLEY5[1] - PLATE5[1]
    r1b = BEARING5_R[1] + dy                                          # the bearings' block's rear face
    belt = (face + FACE_BELT5 - 3.0, face + FACE_BELT5 + 3.0)
    t16 = (plate[1] + CLR4, plate[1] + CLR4 + 2 * T16[0] + T16[1])   # the 16T's flanges, y
    r16 = T16[3] + 1.13
    zm_hi, zm_lo = f["h"] - slot[0], f["h"] - slot[1]                 # the motor's axis, highest and lowest
    hull_c = {}
    hull = lambda z: (hull_c[round(z, 6)] if round(z, 6) in hull_c else hull_c.setdefault(round(z, 6), hull6(f, z))) - R3_PASS                           # the belt's half width at z (hull6 has R3 round it)
    posts = [(sx * BRIDGE5_FEET[0][0], f["h"] - (H - BRIDGE5_FEET[0][1])) for sx in (1, -1)]
    py = (r1b, BRIDGE5[0] + dy)
    pull = MOTOR_STALL / (16 * 2 / (2 * math.pi) / 1000)             # N: the stall torque over the 16T's pitch radius (review B11: 82)
    travel = slot[1] - slot[0]
    wall_h = 88.0 - H + f["h"]                                       # the fins' top (build_tilt.py: z 88 at H 125)
    sample = [zm_hi + (zm_lo - zm_hi) * i / 20 for i in range(21)]
    mbox = lambda zm: ((-MOTOR_SQ / 2, MOTOR_SQ / 2), (tail, face), (zm - MOTOR_SQ / 2, zm + MOTOR_SQ / 2))
    b16 = lambda zm: ((-r16, r16), t16, (zm - r16, zm + r16))
    print("DRIVE (TLT-46, TLT-47, R1, R3, R4, review B2 B5 B9 B10 B11 B12 B16) in form %s: sole Ø%.0f, face %+.1f, half width %.1f, axis %.1f, the sole's top %.1f; R1 motor %.0f + %.0f behind; slot %.2f .. %.2f below the axis (motor's axis z %.2f .. %.2f)" % (CAB_FORM, 2 * f["sole"], f["xi"], f["half"], f["h"], f["top"], R1_MOTOR, R1_TAIL, *belts6(f)[1], zm_lo, zm_hi))
    print("frame: the fifth pass's y moved by %+.2f (--sensor); motor y %.1f .. %.1f, plate %.1f .. %.1f, 16T's flanges %.1f .. %.1f, belt %.1f .. %.1f, the 120T's rear face %.1f, the bearings' block's rear face %.1f; the belt's pull on the plate %.1f N (stall %.2f N·m over the 16T's pitch radius; review B11 says 82)" % (dy, tail, face, *plate, *t16, *belt, rear, r1b, pull, MOTOR_STALL))
    seat = MOTOR_SQ / 2 + R3_PASS                                    # the lug's top over the motor's axis: the bolt's head overhangs the motor's top with R3
    kh, jl = JACK6[1], JACK6[2]
    hr = JACK6[0] / 2 / math.cos(math.radians(30))                   # the head's corner radius
    yj = r1b - JACK_IN6 - NUT3[1] / 2                                # the bolt's axis: its nut's rear corner just inside the block's rear face
    pk = SPAN55[0] / 2 + R3_PASS                                     # the pocket's half width and its reach before the bolt: the spanner's head with R3 round it
    roof_p = zm_hi + seat + SPAN55[1] + R4_SPARE                     # the pocket's roof: R4's spare over the spanner at the slot's top
    nut = (roof_p + WALL_MIN6 + JACK_FIT6, roof_p + WALL_MIN6 + JACK_FIT6 + NUT3[2])   # the nut, pushed up against its slot's upper face
    bore_end = f["h"] - 21.0 - WALL_MIN6                             # the bolt's bore ends a wall under the rear bearing's seat (Ø42)
    under = lambda zm: zm + seat + kh                                # the head's underside, where the thread starts
    pick = belts6(f)[0]
    mesh = {n: belts.teeth_in_mesh(centres(t, pick[n]), 16, t) for n, (t, _) in SETUPS.items()}
    print("A. belt tension (TLT-46; review B11, B12): a jack on the axis. An M3 x %.0f hex bolt (head %.1f across flats x %.1f, ASSUMED) at x 0, y %.2f hangs from an M3 nyloc nut (%.1f x %.1f) in a slot in the bearings' block, z %.2f .. %.2f, open to the back; "
          "its head stands on the plate's lug (|x| <= %.1f, the plate's own y %.1f .. %.1f, top %.2f over the motor's axis: z %.2f .. %.2f over the travel). Turned out of the nut it pushes the plate down. The block is pocketed over the lug for the head and the spanner: "
          "|x| <= %.1f, y %.2f .. %.1f, z %.2f (the motor room's roof) .. %.2f; the bolt's bore Ø3.4 runs on up to z %.2f. ASSUMED 5.5 spanner: head %.0f wide x %.0f thick, handle %.0f x %.0f, from the open back, +-%.0f degrees; it lies on the lug"
          % (jl, JACK6[0], kh, yj, NUT3[0], NUT3[2], *nut, LUG6[0], *plate, seat, zm_lo + seat, zm_hi + seat, pk, yj - pk, r1b, eaves, roof_p, bore_end, *SPAN55, SPAN_SWING6 / 2))
    print("  range: one slot for both ratios, %.2f of travel (--form6): " % travel + "; ".join("%s (%dT, belt %d) goes on at centres %.2f with R3's %.0f mm over the 16T's flange, runs at %.2f, tight to %.2f" % (n, t, pick[n], fit_centre(t, pick[n] - R3_BELT), R3_BELT, centres(t, pick[n]), centres(t, pick[n]) + TRAVEL) for n, (t, _) in SETUPS.items())
          + "; the %.1f past each nominal centre (TRAVEL) is for the tension and, ASSUMED, 0.5 of tolerance (the belt's length +-0.4 is 0.2 of centre distance, the printed slot and pulley 0.3). M3's pitch %.1f: %.1f turns for the whole slot, 2 for a millimetre" % (TRAVEL, M3N[4], travel / M3N[4]))
    line("TLT-11 both belts are lengths in stock", 0.0 - max(min(abs(pick[n] - b) for b in STOCK) for n in SETUPS), "; ".join("%s belt %d" % (n, pick[n]) for n in SETUPS) + "; in stock: %s (STOCK)" % ", ".join(map(str, STOCK)))
    line("TLT-11 teeth in mesh on the 16T, both ratios, without idlers", min(mesh.values()) - MESH_MIN, "; ".join("%s %.2f at the running centres %.2f (belt %d)" % (n, mesh[n], centres(t, pick[n]), pick[n]) for n, (t, _) in SETUPS.items()) + "; at least %.0f" % MESH_MIN, "teeth")

    def obs(zm):
        """What the spanner can meet with the motor's axis at zm: what stands still, and the plate, motor and 16T where they are then. The lug is not in it: the spanner lies on it."""
        h_, by = hull(zm + seat), (BRIDGE5[0] + dy, BRIDGE5[1] + dy)
        return [("box", "a belt strand", (h_ - BELT_T6, h_), belt, (0, 300)), ("box", "the other belt strand", (-h_, -h_ + BELT_T6), belt, (0, 300)),
                ("box", "the east side wall", (inner, 99.0), (-99.0, 99.0), (0, 300)), ("box", "the west side wall", (-99.0, -inner), (-99.0, 99.0), (0, 300)),
                ("box", "the sensor bridge's stem", (-BRIDGE_STEM5[0], BRIDGE_STEM5[0]), by, (f["h"] + BRIDGE_STEM5[1], 300)),
                ("box", "the east fin", (PLATE5_HALF + 0.5, PLATE5_HALF + 0.5 + FIN5[1]), (face, 99.0), (0, wall_h)), ("box", "the west fin", (-PLATE5_HALF - 0.5 - FIN5[1], -PLATE5_HALF - 0.5), (face, 99.0), (0, wall_h)),
                ("box", "the block beside the pocket", (pk, 99.0), (-99.0, r1b), (eaves, 300.0)), ("box", "the block beside the pocket", (-99.0, -pk), (-99.0, r1b), (eaves, 300.0)),
                ("box", "the pocket's front wall", (-99.0, 99.0), (-99.0, yj - pk), (eaves, 300.0)), ("box", "the pocket's roof", (-99.0, 99.0), (-99.0, r1b), (roof_p, 300.0)),
                ("box", "the plate", (-PLATE5_HALF, PLATE5_HALF), plate, (0, zm + PLATE5_Z[1])), ("box", "the motor", *mbox(zm)[:2], (0, zm + MOTOR_SQ / 2)),
                ("cyl", "the 16T", 0.0, zm, r16, t16), ("cyl", "the 120T", 0.0, f["h"], PULLEY5_R, (rear - (PULLEY5[1] - PULLEY5[0]), rear))] \
            + [("cyl", "a bridge post", px, pz, POST5_D / 2, py) for px, pz in posts] + [("cyl", "a post's collar", px, pz, POST_COLLAR6[0], (by[0] - POST_COLLAR6[1], by[0])) for px, pz in posts]

    def strand(t, c, z):
        """The belt's pitch line at height z, |x|, between the 16T and a tilt pulley of t teeth at centre distance c (an open belt's tangent)."""
        ra, rb = t / math.pi, 16 / math.pi
        phi = math.asin((ra - rb) / c)
        za, zb = f["h"] - ra * math.sin(phi), f["h"] - c - rb * math.sin(phi)
        return (rb + (z - zb) / (za - zb) * (ra - rb)) * math.cos(phi)
    assert abs(strand(16, 80.0, 60.0) - 16 / math.pi) < 1e-9, "self-check: two equal pulleys, a straight strand"

    need = nut[1] + THREADS_UNDER6 * M3N[4] - under(zm_lo)
    line("thread through the nut at the slot's lowest end (the jack's range)", jl - need, "the head's underside z %.2f, the nut's top z %.2f, %d threads (%.1f) past it: %.2f of bolt needed, M3 x %.0f; the jack reaches %.2f past the slot's lowest end" % (under(zm_lo), nut[1], THREADS_UNDER6, THREADS_UNDER6 * M3N[4], need, jl, jl - need))
    line("bolt drawn up clear of the lug at the slot's top (R3)", bore_end - jl - kh - (zm_hi + seat) - R3_PASS, "its tip meets the bore's end at z %.2f (the rear bearing's seat from %.1f, a wall of %.1f): the head's face then at z %.2f, the lug's top %.2f: the plate goes in under it, and the belt goes on with the plate at the slot's top"
         % (bore_end, f["h"] - 21.0, WALL_MIN6, bore_end - jl - kh, zm_hi + seat))
    line("bolt's head over the motor's top (R3)", seat - MOTOR_SQ / 2 - R3_PASS, "the head (corners r %.2f) at y %.2f .. %.2f stands %.2f before the motor's face (y %.1f): the lug's top is %.2f over the axis, the motor's top %.2f; R3 by construction" % (hr, yj - hr, yj + hr, face - (yj - hr), face, seat, MOTOR_SQ / 2))
    line("nut inside the block's rear face", r1b - (yj + NUT3[1] / 2), "its rear corner at y %.2f, the face at y %.1f (flush is the least); its slot is %.1f wide between the posts' roots (|x| from %.1f)" % (yj + NUT3[1] / 2, r1b, NUT3[0] + 0.6, BRIDGE5_FEET[0][0] - POST5_D / 2))
    a_nut = math.sqrt(3) / 2 * NUT3[0] ** 2 - math.pi / 4 * 3.4 ** 2
    line("nut on its slot's upper face (printed, in compression)", ACROSS6 - pull / a_nut, "%.1f N on %.1f mm2 (the hexagon less the bore of Ø3.4): %.2f N/mm2 against %.0f, the figure across layers (this face is loaded along them); %.1f of solid block over it to the bearing's seat" % (pull, a_nut, pull / a_nut, ACROSS6, f["h"] - 21.0 - nut[1]), "N/mm2")
    a_head = 0.01 * sum(1 for i in range(-int(JACK6[0] * 5), int(JACK6[0] * 5) + 1) for j in range(-int(JACK6[0] * 5), int(JACK6[0] * 5) + 1) if math.hypot(i, j) <= JACK6[0] * 5 and plate[0] <= yj + j / 10 <= plate[1])
    line("bolt's head on the plate's lug (printed, in compression)", ACROSS6 - pull / a_head, "%.1f N on %.1f mm2 (the head's inscribed circle Ø%.1f on the lug's y %.1f .. %.1f): %.2f N/mm2 against %.0f" % (pull, a_head, JACK6[0], *plate, pull / a_head, ACROSS6), "N/mm2")
    line("plate under the lug, over the motor's boss hole", seat - BOSS_HOLE6 - WALL_MIN6, "%.2f of plate between the lug's top and the boss hole (r %.1f): nothing is slotted" % (seat - BOSS_HOLE6, BOSS_HOLE6))
    l_free = nut[0] - under(zm_lo)
    pcr = math.pi ** 2 * STEEL_E6 * (math.pi * M3N[3] ** 4 / 64) / (2 * l_free) ** 2
    line("bolt's buckling at the belt's pull", pcr / pull - BUCKLE6, "Euler, held in the nut, free at the head: core Ø%.1f, %.1f free at the slot's lowest end: %.0f N against %.1f N, a factor %.1f of %.0f" % (M3N[3], l_free, pcr, pull, pcr / pull, BUCKLE6), "factor")
    corner = math.hypot(max(posts[0][0] - pk, 0.0), max(posts[0][1] - roof_p, 0.0)) - POST5_D / 2
    line("pocket's mouth to a post's root (wall)", corner - WALL_MIN6, "the pocket's upper corner (|x| %.1f, z %.2f) to a post (Ø%.0f at |x| %.0f, z %.1f): %.2f of block, least %.1f" % (pk, roof_p, POST5_D, posts[0][0], posts[0][1], corner, WALL_MIN6))
    jack = lambda zm: ((-hr, hr), (yj - hr, yj + hr), (zm + seat, roof_p))   # what of the bolt stands free under the block
    mv = min(min(_box_sep(jack(zm), b16(zm)), _box_sep(jack(zm), ((-PULLEY5_R, PULLEY5_R), (rear - (PULLEY5[1] - PULLEY5[0]), rear), (f["h"] - PULLEY5_R, 300.0)))) for zm in sample)
    line("jack clear of what turns (16T with its belt, 120T): moving to fixed", mv - CLR4, "the bolt and its head stand before the block's rear face (y to %.2f; the 16T from y %.1f, the 120T from %.1f) and over the 16T; nearest %.2f, %.1f asked" % (yj + hr, t16[0], rear - (PULLEY5[1] - PULLEY5[0]), mv, CLR4))
    mp = min(_box_sep(b, ((px - POST5_D / 2, px + POST5_D / 2), py, (pz - POST5_D / 2, pz + POST5_D / 2))) for zm in sample for b in [jack(zm), ((-PLATE5_HALF, PLATE5_HALF), plate, (zm - 18.5, zm + seat)), b16(zm)] for px, pz in posts)
    line("nothing of the drive swings past the sensor's posts (B12)", mp - R3_PASS, "bolt, plate with its lug and 16T over the travel come no nearer than %.2f to the posts' boxes; nothing turns but the bolt about its own axis" % mp)
    over = ("a bridge post", "a post's collar", "the sensor bridge's stem")
    for end, zm in (("slot's top", zm_hi), ("slot's lowest end", zm_lo)):
        z0, ob = zm + seat, obs(zm)
        sw = lambda o_: _sweep(0.0, yj, z0, z0 + SPAN55[1], o_, SPAN55[0], SPAN55[2], SPAN55[3], SPAN_SWING6)
        sp, up = sw(ob), sw([o for o in ob if o[1] in over])
        way = min((_sep_obstacle(_ngon(0.0, p, SPAN55[0] / 2), z0, z0 + SPAN55[1], o), o[1]) for p in [yj + 4 * k for k in range(14)] for o in ob)
        line("5.5 spanner on the bolt's head at the %s: its way in from the back, then head and a swing of %.0f degrees (R3)" % (end, SPAN_SWING6), min(sp[0], way[0]) - R3_PASS, "nearest %s, %.2f away (sweep: %s %.2f; way in: %s %.2f); spanner z %.2f .. %.2f on the lug, the head z %.2f .. %.2f"
             % (sp[1] if sp[0] <= way[0] else way[1], min(sp[0], way[0]), sp[1], sp[0], way[1], way[0], z0, z0 + SPAN55[1], z0, z0 + kh))
        line("spanner under the posts, their collars and the bridge's stem at the %s (R3)" % end, up[0] - R3_PASS, "nearest %s, %.2f away; the stem's lower edge at z %.1f, the posts' at %.1f, the collars' at %.1f" % (up[1], up[0], f["h"] + BRIDGE_STEM5[1], posts[0][1] - POST5_D / 2, posts[0][1] - POST_COLLAR6[0]))
    for end, zm in [("slot's top", zm_hi)] + [("%s belt's running centre" % n, f["h"] - centres(t, pick[n])) for n, (t, _) in SETUPS.items()] + [("slot's lowest end", zm_lo)]:
        fs = [next((k for k in range(1, 91) if min(_sep_obstacle(_handle(0.0, yj, s * k, SPAN55[2], SPAN55[3]), zm + seat, zm + seat + SPAN55[1], o) for o in obs(zm)) < R3_PASS - 1e-9), 91) - 1 for s in (1, -1)]
        line("handle's free swing at the %s (information)" % end, None, "with R3 the handle swings at least %d degrees to the east and %d to the west (the side walls taken as endless): the spanner goes on the hex at most %.0f times for a turn" % (fs[0], fs[1], math.ceil(360 / (30 * max(sum(fs) // 30, 1)))))
    reach = (belt[1] - yj) * math.tan(math.radians(SPAN_SWING6 / 2)) + SPAN55[3] / 2 / math.cos(math.radians(SPAN_SWING6 / 2))
    loop = min((strand(t, c, f["h"] - c + seat) - GT2_IN6 - reach, n, c) for n, (t, _) in SETUPS.items() for c in (fit_centre(t, pick[n] - R3_BELT), centres(t, pick[n]) + TRAVEL))
    line("handle inside the belt's loop, both ratios (R3)", loop[0] - R3_PASS, "the handle reaches |x| %.2f in the belt's plane (y to %.1f); the belt's teeth of %s at centres %.2f are at |x| %.2f at the spanner's z (pitch line less %.1f, ASSUMED): %.2f; the strands above are hull6's, the 120T's only" % (reach, belt[1], loop[1], loop[2], loop[0] + reach, GT2_IN6, loop[0]))
    line("R4 free height across the spanner where it is tightest, over the hex", roof_p - (zm_hi + seat + SPAN55[1]) - R4_SPARE, "under it the lug it lies on, over it the pocket's roof at z %.2f: %.1f at the slot's top, %.2f at the lowest end; behind the plate the room under the handle is open down to the 16T; R4 by construction" % (roof_p, R4_SPARE, roof_p - (zm_lo + seat + SPAN55[1])))
    back = outline6(f, 0.0)[1]
    line("R4 spanner's handle out of the open back", yj + SPAN55[2] - back - R4_SPARE, "the hex is %.1f inside the arm's back edge (y %.1f at x 0): %.1f of the %.0f handle stands out for the hand" % (back - yj, back, yj + SPAN55[2] - back, SPAN55[2]))
    mid, sx = f["h"] - (slot[0] + slot[1]) / 2, PLATE5_SCREW[0]
    gaps = [(PLATE5_HALF + 0.5 - sx, "the fin"), (sx - BRIDGE_STEM5[0], "the bridge's stem")] + [(sx - hull(mid + sz), "a belt strand at z %.1f" % (mid + sz)) for sz in (PLATE5_SCREW[1], -PLATE5_SCREW[1])]
    line("R4 a straight 2.5 key from the back in the plate's four screws", min(gaps)[0] - KEY_HEX / 2 - R4_SPARE, "the screws at |x| %.0f, z %.2f and %.2f, do not move (the plate's slots do); round the key's shaft (%.2f across corners) nearest %s: %.2f, %.0f asked" % (sx, mid + PLATE5_SCREW[1], mid - PLATE5_SCREW[1], KEY_HEX, min(gaps)[1], min(gaps)[0] - KEY_HEX / 2, R4_SPARE))
    print("  order (TLT-46), the arm on the bench with its back up, before the sole is on or after:")
    for i, step in enumerate(("the nyloc nut into its slot in the block's rear face, from the back (tweezers), until it is under the bore",
                              "the bolt up through the pocket into the nut, with the 5.5 spanner from the back, until its tip stops in the bore: under the pocket the plate's way in is free (z %.1f .. %.1f)" % (f["top"], eaves),
                              "the motor on its plate with the 16T, its leads threaded down the rise first (--cables), in from the back with its axis at the middle of the slot (z %.2f) and its lead bushing in the east rail's slot; home, the bushing stands in the window: lift the plate to the slot's top; the plate's four M3 in the rails' inserts, loose" % (f["h"] - (slot[0] + slot[1]) / 2),
                              "the 120T with the belt on it over the shaft, the belt over the 16T's flange; the sensor's bridge on its posts",
                              "the spanner from the back, through the belt's loop under the bridge: the bolt down until the belt is tight, then the plate's four screws (2.5 key from the back)",
                              "re-tension with the head built: lid off, slacken the four screws, turn the bolt, tighten them. Nothing else comes off"), 1):
        print("    %d. %s" % (i, step))
    print("  compared and not chosen (TLT-46), each with its miss:")
    e_w, guide = 34.5, 2 * PLATE5_SCREW[1]
    line("a stud and nut on a tab in the west bay, the fin notched", None, "the push is %.1f off the belt's line and the plate is guided over %.0f (its screws): the nut pushes 1 / (1 - 2 mu e / L) = %.1f times the belt's pull at mu %.1f (ASSUMED) and the plate jams from mu %.2f; for twice the pull at most the tab may be %.1f off: misses by %.1f mm"
         % (e_w, guide, 1 / (1 - 2 * MU6 * e_w / guide), MU6, guide / (2 * e_w), guide / (4 * MU6), e_w - guide / (4 * MU6)))
    th = math.asin(travel / 2 / sx)
    drop = (sx + MOTOR_SQ / 2) * math.sin(th) + MOTOR_SQ / 2 * math.cos(th) - MOTOR_SQ / 2 - travel / 2
    line("the plate pivoting on one of its screws, a screw on its far side", None, "+-%.1f degrees about (%.0f, the slot's middle) for the same travel: the motor's far corners go %.2f further down and up than a sliding motor's and %.2f further out; its underside over the sole's top (R3) %+.2f mm, and as much into the block; the plug's window moves with it"
         % (math.degrees(th), sx, drop, (sx + MOTOR_SQ / 2) * (math.cos(th) - 1) + MOTOR_SQ / 2 * math.sin(th), zm_lo - MOTOR_SQ / 2 - f["top"] - R3_PASS - drop))
    bay_w = inner - (PLATE5_HALF + 0.5 + FIN5[1])
    line("an idler on a strand, set by a screw across the arm", None, "its screw lies along x, its head to the west bay: %.1f wide between fin and wall, a 2.5 key's short arm needs %.2f: %+.2f mm; and two bearings, a carrier and a bolt more" % (bay_w, KEY_ARM + KEY_HEX / 2, bay_w - KEY_ARM - KEY_HEX / 2))
    line("the four before this layout (commit 89532cf, recorded, not recalculated)", None, "an M4 stud over the lug: met motor, block and bridge stem; T1 an M3 stud on the axis, fixed in the block: -1.83 mm (it reaches below the lug, so it needs a boss against belt and 120T, and a slot in the plate); "
         "T2 an M3 screw from below through the sole: -1.85 mm, and the yoke comes off to re-tension; T3 a stud in the west bay before the plate: -7.51 mm for the spanner. The jack is T1 turned over: the bolt draws up into the block instead of a stud reaching down")
    print("  ASSUMED in A: the hex bolt's and the nyloc nut's sizes (standards, by memory), the spanner, GT2's tooth, the tolerance share of TRAVEL, mu. Not covered: the torque to turn the bolt in its nyloc nut with a thin open spanner on a head of %.1f (a fit test); "
          "the block's stiffness with the pocket (form_e.py knows nothing of it); the bridge with its stem raised, as a part; build_tilt.py still draws the fifth pass's cam and lug" % kh)
    print("B. the ties, the disc's floor and the hard stop (TLT-47; review B9, B10):")
    ti = MAGNET5 + dy - TIE_SCREW5[1] - TIE6
    nut_y = TIE_NUT6
    line("ties past their nuts' far face", nut_y[0] - ti - (TIE_OUT6 + TIE_TOL6), "M3 x %.0f: head seat y %.1f, tip at y %.2f; the nuts (%.1f high) at y %.1f .. %.1f in a pocket from the flange's front at y %.1f to %.1f; %.2f of thread stands past the far face (y %.1f): %.2f at -%.1f, %.2f at +%.1f; asked %.1f + %.1f" % (TIE6, MAGNET5 + dy - TIE_SCREW5[1], ti, NUT3[2], *nut_y, FORM_XI - DISC_GAP - SHAFT_FLANGE[1], nut_y[1], nut_y[0] - ti, nut_y[0], nut_y[0] - ti - TIE_TOL6, TIE_TOL6, nut_y[0] - ti + TIE_TOL6, TIE_TOL6, TIE_OUT6, TIE_TOL6))
    floor = (FORM_XI - DISC_GAP - DISC_T5, FORM_XI - DISC_GAP - SHAFT_FLANGE[1])
    line("ties' tips to the disc's front face, through holes of Ø%.1f in the floor" % FLOOR_HOLE6, ti - floor[0] - (TIE_OUT6 + TIE_TOL6), "the floor is y %.1f .. %.1f (%.1f thick); the clamp sits on its front face at y %.1f; the tip at y %.2f is %.2f behind it; the holes leave %.2f radially round a thread of Ø3: no floor for the tip to meet" % (*floor, floor[1] - floor[0], floor[0], ti, ti - floor[0], (FLOOR_HOLE6 - 3.0) / 2))
    bore_r, shoulder_r = SHAFT_BORE6 / 2, RING_D / 2
    for tag, af in (("a pocket of %.1f across flats (the spec's)" % NUT3[0], NUT3[0]), ("the pocket build_tilt.py cuts (%.1f: 5.5 and fit_clr 0.3 a side)" % (NUT3[0] + 0.6), NUT3[0] + 0.6)):
        line("nut pocket's wall to the shaft's bore, %s" % tag, TIE_R6 - af / 2 - bore_r - WALL_MIN6, "centre at r %.2f, a flat towards the bore: %.2f of wall to the Ø%.0f bore (SHAFT_BORE6, asked %.1f); it passes with the ties at r %.2f or more" % (TIE_R6, TIE_R6 - af / 2 - bore_r, SHAFT_BORE6, WALL_MIN6, bore_r + af / 2 + WALL_MIN6))
        line("nut pocket's wall to the outside, %s" % tag, shoulder_r - (TIE_R6 + af / 2) - WALL_MIN6, "the pocket runs %.1f behind the flange's back (y %.1f), into the shoulder of Ø%.0f (y %.1f .. %.1f): %.2f of wall (the flange itself, Ø72, leaves plenty); with a flat towards the bore the walls need %.1f of ring, the ring between bore and shoulder is (Ø%.0f - Ø%.0f)/2 = %.1f"
             % (nut_y[1] - (FORM_XI - DISC_GAP), FORM_XI - DISC_GAP, RING_D, FORM_XI - DISC_GAP, BEARING5_F[0], shoulder_r - TIE_R6 - af / 2, af + 2 * WALL_MIN6, RING_D, SHAFT_BORE6, (RING_D - SHAFT_BORE6) / 2))
    cl = [("the other nut pockets", 2 * TIE_R6 * math.sin(math.radians(60)), NUT3[1] / 2), ("a head room of the clamp's screws (Ø11.8, build_tilt.py:132)", math.dist((TIE_R6 * math.cos(math.radians(180)), 0.0), (-CLAMP_SIDE[1], CLAMP_SIDE[0])), 11.8 / 2),
          ("an insert for the disc's four screws (--mount)", min(math.dist((TIE_R6 * math.cos(math.radians(a)), TIE_R6 * math.sin(math.radians(a))), (DISC_R6 * math.cos(math.radians(b)), DISC_R6 * math.sin(math.radians(b)))) for a in TIES4 for b in DISC_AT6), INSERT6[2] / 2)]
    line("nut pockets clear of everything else in the flange", min(d - NUT3[1] / 2 - r for _, d, r in cl) - WALL_MIN6, "; ".join("%s: %.2f between centres, %.2f of wall" % (n, d, d - NUT3[1] / 2 - r) for n, d, r in cl) + "; the pockets' corners taken at the across-corners figure of %.1f" % NUT3[1])
    rib = (BEARING5_F[1], BEARING5_R[0] + dy)
    n_ = [round(-0.2 + SPACER_STEP6 * k, 1) for k in range(SPACER_N6)]
    line("spacer ring in the rib's bore (radial)", (RIB5_BORE - SPACER6[1]) / 2 - SPACER_RADIAL6, "Ø%.1f in Ø%.1f: %.2f a side, asked %.1f; bore Ø%.1f on the shaft's Ø%.1f: %.2f; the ring is %.1f long between the outer rings' seats (y %.1f .. %.1f), printed %s" % (SPACER6[1], RIB5_BORE, (RIB5_BORE - SPACER6[1]) / 2, SPACER_RADIAL6, SPACER6[0], SHAFT_D, (SPACER6[0] - SHAFT_D) / 2, rib[1] - rib[0], *rib, " ".join("%.1f" % (rib[1] - rib[0] + d) for d in n_)))
    a_sp = math.pi / 4 * (SPACER6[1] ** 2 - SPACER6[0] ** 2)
    line("spacer ring's compression at the clamp force (across layers, ASSUMED)", ACROSS6 - 3 * CLAMP6 / a_sp, "three ties of %.0f N (ASSUMED) on %.0f mm2 (Ø%.1f over Ø%.1f): %.2f N/mm2 against %.0f; the ring's wall is %.2f" % (CLAMP6, a_sp, SPACER6[1], SPACER6[0], 3 * CLAMP6 / a_sp, ACROSS6, (SPACER6[1] - SPACER6[0]) / 2), "N/mm2")
    grip = (MAGNET5 + dy - TIE_SCREW5[1]) - nut_y[1]
    printed = grip - 2 * 7.0
    dl = printed * (PETG_A6 - STEEL_A6) * DT6
    k_tie = 3 * STEEL_E6 * math.pi / 4 * TIE_CORE6 ** 2 / grip
    k_st = PETG_E6 * a_sp / printed                                  # the clamped printed stack: the spacer's section, the smallest ring in the path, over the clamped printed length
    k_ser = k_tie * k_st / (k_tie + k_st)
    line("thermal change of the stack against the ties, remaining clamp force (margin against 0)", 3 * CLAMP6 - k_ser * dl, "the ties clamp %.1f (head seat y %.1f to the nut's rear face y %.1f), of which the two steel rings %.0f and %.1f of PETG; %.0f K make %.3f mm; the three steel ties (EA/L: E %.0f, core Ø%.1f, %.0f N/mm) in series with the printed stack (E %.0f ASSUMED for PETG, the spacer's %.0f mm2 over %.1f, %.0f N/mm; creep is not in it) give %.0f N/mm and %.0f N lost cold (%.0f N more warm) of the %.0f N clamped; the ties alone, an upper bound, would lose %.0f N" % (grip, MAGNET5 + dy - TIE_SCREW5[1], nut_y[1], 14.0, printed, DT6, dl, STEEL_E6, TIE_CORE6, k_tie, PETG_E6, a_sp, printed, k_st, k_ser, k_ser * dl, k_ser * dl, 3 * CLAMP6, k_tie * dl), "N")
    print("C. the two foot screws under the arm (R4; review B2):")
    feet = [(YOKE_R * math.cos(math.radians(a)), YOKE_R * math.sin(math.radians(a))) for a in YOKE_ANGLES]
    ins = [p for p in feet if under6(f, *p, 2.75) == "inside"]
    print("  the six foot screws are on r %.0f at %s degrees; inside the arm's walls: %d, at %s (the north two: %s). Over them: the motor's room (x +-%.2f, y %.1f .. %.1f, no pocket in the sole), the motor (underside z %.2f at the slot's lowest end, %.2f at its top; %.2f over the sole's top at best), "
          "the plate (y %.1f .. %.1f) is behind them, the rails (|x| %.2f ..) beside; the roof at z %.2f (the eaves; the fifth pass's KEY_RELIEF5 lift is not needed in this form). The head goes on the pan with the motor out (the motor's underside is too near)"
          % (YOKE_R, YOKE_ANGLES, len(ins), ", ".join("(%.1f, %.2f)" % p for p in ins), "FOOT_NORTH" if all(abs(abs(p[0]) - FOOT_NORTH[0]) < 0.01 and abs(p[1] - FOOT_NORTH[1]) < 0.01 for p in ins) else "not FOOT_NORTH", MOTOR_SQ / 2 + MOTOR_LANE, wall_in, face, zm_lo - MOTOR_SQ / 2, zm_hi - MOTOR_SQ / 2, zm_lo - MOTOR_SQ / 2 - f["top"], plate[0], plate[1], MOTOR_SQ / 2 + MOTOR_LANE, eaves))
    roof = eaves
    head_top = FOOT_HEAD + 3.0
    key_top = head_top + FOOT_THREAD6 + KEY_LONG + 1.25
    line("R4 a 2.5 key in the north foot screws over the screw's whole travel", roof - R4_SPARE - key_top, "the screw rises %.1f from home, the head's top from z %.1f to %.1f; with the key %.1f in the socket the room over its short arm is %.2f + %.1f, lifting it clear needs %.1f + %.1f: the engagement cancels; long arm %.0f (ISO 2936 by memory, ASSUMED), its short arm's axis +%.2f, roof z %.2f, %.0f to spare (R4)"
         % (FOOT_THREAD6, head_top, head_top + FOOT_THREAD6, KEY_E6, roof - (head_top + KEY_LONG + 1.25), KEY_E6, FOOT_THREAD6, KEY_E6, KEY_LONG, 1.25, roof, R4_SPARE))
    ok_ = [(RAIL5[0] - abs(FOOT_NORTH[0] + KEY_ARM * math.cos(math.radians(a))) >= R3_PASS) and (FOOT_NORTH[1] + KEY_ARM * math.sin(math.radians(a)) - wall_in >= R3_PASS) for a in range(360)]
    best_run = max(next((k for k in range(360) if not ok_[(s + k) % 360]), 360) for s in range(360) if ok_[s]) if any(ok_) else 0
    line("short arm's swing round a north foot screw (the key's long arm in the screw)", best_run - SWING_HEX6, "the short arm (%.0f, ASSUMED) turns about the screw at (%.1f, %.2f) between the rail at |x| %.2f and the front wall at y %.1f with %.1f clear: %.0f degrees in one go, a hex needs %.0f (review B2)" % (KEY_ARM, FOOT_NORTH[0], FOOT_NORTH[1], RAIL5[0], wall_in, R3_PASS, best_run, SWING_HEX6), "degrees")
    print("D. the rise hole against the joint screws (review B16):")
    flange_x = JOINT5[0][0] - JOINT_CB6 / 2 - WALL_MIN6              # as --cables
    rise = ((bay6(f)[2], flange_x), (wall_in + RISE6[0], wall_in + RISE6[0] + RISE6[1]))
    cb = [("a joint screw's counterbore (Ø6.0, build_tilt.py:350)", (x, y), 3.0) for x, y in JOINT5 if x > 0] + [("a foot screw's counterbore (Ø6.5)", p, 3.25) for p in feet]
    gaps = [(max(rise[0][0] - c[0], c[0] - rise[0][1], 0.0), max(rise[1][0] - c[1], c[1] - rise[1][1], 0.0), n, c, r) for n, c, r in cb]
    wall_ = min((math.hypot(gx, gy) - r, n, c) for gx, gy, n, c, r in gaps)
    line("rise hole to the nearest counterbore", wall_[0] - WALL_MIN6, "the rise (--cables) is x %.2f .. %.2f, y %.1f .. %.1f through the whole sole; nearest is %s at (%.1f, %.1f): %.2f of wall (asked %.1f, WALL_MIN6); the joint's front pair is at x %.0f, so the rise needs x %.2f at most" % (*rise[0], *rise[1], wall_[1], *wall_[2], wall_[0], WALL_MIN6, JOINT5[0][0], JOINT5[0][0] - 3.0 - WALL_MIN6))
    print("  the sole's strength with the rise hole is still not in form_e.py (review B16: its strips know nothing of the rise holes): TLT-27's sole figure and the sole's share of roll are for a sole without that hole; a run of form_e.py with the rise is open")
    print("E. R1 for a motor of %.0f mm with %.0f behind its tail in form %s (review B5):" % (R1_MOTOR, R1_TAIL, CAB_FORM))
    rows = [(n, m, t) for n, m, t in form6(CAB_FORM) if n.startswith("R1 depth")]
    line("R1 depth, the tightest of the three", min(m for _, m, _ in rows), "; ".join("%s %+.2f" % (n.replace("R1 depth, ", ""), m) for n, m, _ in rows) + "; the chain from the arm's face is %.1f with the lid" % (max(d for _, _, d in chain6()) + LID_T))
    m = MOTOR6
    assert abs(MOTOR_STALL - m["hold"]) < 1e-9 and abs(MOTOR_HOLD - m["hold"]) < 1e-9 and HEAT == (m["amp"], m["ohm"]), "one motor: MOTOR_STALL, MOTOR_HOLD and HEAT are MOTOR6's"
    print("   the motor as chosen (S1-32, sixth review K1): StepperOnline %s, flying leads (%s); %.2f N·m at %.1f A a phase, %.1f ohm, %.1f mH, %.2f kg (page and drawing, 2026-12-09)" % (m["part"], m["leads"], m["hold"], m["amp"], m["ohm"], m["mh"], m["kg"]))
    line("R1 the motor's body in its room", R1_MOTOR - sum(m["body"]), "%.0f +-%.0f on the drawing, the room takes %.0f with %.0f behind the tail" % (*m["body"], R1_MOTOR, R1_TAIL))
    tip = next(mm for n, mm, _ in rows if "shaft tip" in n)
    line("R1 the motor's longest shaft before the lid", tip - (sum(m["shaft"]) - MOTOR_SHAFT), "%.0f +-%.0f from the face; the chain above is laid on %.0f and has %.2f at the shaft's tip, with %.1f of clearance in it (CLR4)" % (*m["shaft"], MOTOR_SHAFT, tip, CLR4))
    in_motor = DISC_SCREW6[0] - (PLATE5[1] - PLATE5[0])
    line("plate's four M3 x 8 DIN 7991 in the motor's tapped holes", min(m["tap"] - in_motor - DISC_SCREW6[3], in_motor - DISC_SCREW6[3] - ENGAGE_MIN6), "flush in a plate of %.1f they go %.1f +-%.1f into holes tapped %.1f MIN: short of the hole's end, and at least %.1f of thread"
         % (PLATE5[1] - PLATE5[0], in_motor, DISC_SCREW6[3], m["tap"], ENGAGE_MIN6))
    facs = {n: m["hold"] * t / 16 * EFFICIENCY / UNBALANCE for n, (t, _) in SETUPS.items()}
    line("TLT-14 the motor holds %.1f N·m with a factor of 1.5 at full current" % UNBALANCE, UNBALANCE * (min(facs.values()) - 1.5), "; ".join("%s: %.2f N·m x %.1f x %.1f = %.2f N·m, factor %.2f" % (n, m["hold"], SETUPS[n][0] / 16, EFFICIENCY, fc * UNBALANCE, fc) for n, fc in facs.items())
         + "; the factor of 1.5 is reached from %.0f %% of the rated current on (%.2f A)" % (100 * 1.5 / min(facs.values()), m["amp"] * 1.5 / min(facs.values())), "N·m")
    line("TLT-14 the default hold current holds %.1f N·m" % UNBALANCE, UNBALANCE * (min(facs[n] * HOLD6[n] for n in facs) - 1), "; ".join("%s at %.0f %%: %.2f N·m" % (n, 100 * HOLD6[n], facs[n] * HOLD6[n] * UNBALANCE) for n in facs)
         + "; a firmware knob per set-up (HOLD6). 57 %% at 6.5:1 is the owner's ruling of 2026-12-09: half holds %.2f there" % (facs["6.5:1"] * UNBALANCE / 2), "N·m")
    line("TLT-09 the stop's load", None, "3 x %.2f N·m x 7.5 = %.2f N·m (it was 9.45 with 0.42): the finger's lines are --form4's, on this torque; F174S's own stop calculation is S1-34" % (m["hold"], 3 * m["hold"] * 7.5))
    line("driver", None, "%.1f A a phase, of the 2.0 A rms the board gives (headboard A4, ASSUMED); whether the rated current is set as the sine's peak or its rms, and the heat either way, is S4-03 (HEAT). Stock in China only (42 on 2026-12-09). The same room takes a 17HS16-2004S1 (40 MAX, 0.45 N·m at 2.0 A, flying leads AWG24; stock in Germany): its bushing is at the tail's end, in the same window" % m["amp"])
    print("F. position L (A10): the shaft a quarter turn further at tilt 0, pulley and belt (TLT-48):")
    swing = 2 * (STOP4[3] - STOP4[2])                                 # the tilt's travel between the hard stops
    teeth = [t for t, _ in SETUPS.values()]
    assert all(t % 4 == 0 for t in teeth), "self-check: a quarter turn is a whole number of teeth"
    line("quarter turn further: the ties' heads pass nothing they do not pass in position U", swing - 360 / len(TIES4), "pulley, teeth, flanges and magnet's plug are round about the axis and the belt is a closed loop, clamped to neither pulley: its run, wrap and tension do not change (%s of belt move on, the 16T turns %s). "
         "Only the %d ties' heads (and the keyed bore, inside) are not round: over %.0f degrees of travel, %.0f apart, they already sweep the whole circle behind the pulley. The disc's stop finger is the second print's, a quarter turn back, so the travel stays %.0f"
         % (" / ".join("%d teeth" % (t // 4) for t in teeth), " / ".join("%.3g turns" % (t / 4 / 16) for t in teeth), len(TIES4), swing, 360 / len(TIES4), swing), "degrees")
    print("RESULT: %d FAIL%s; zero margin: %s" % (len(fails), ": " + "; ".join(fails) if fails else "", "; ".join(zeros) or "none"))
    return 1 if fails else 0


# ---- TLT-48: the camera mount group (--mount). Every number here is a knob of the mount group, not a requirement. Tilt frame: u along the lens towards the camera's back (+x at tilt 0), w up, both from the tilt axis; y as everywhere ----
# The clamp stands on the disc's face as in the fifth pass (CLAMP_SUNK5, DISC_T5, STACK5 do not change), on the tilt axis (the owner, 2026-12-08). Position U: jaws upright, the knob to the camera's back. The fingers' room round the knob
# is a recess in the disc's face on the knob's side. The disc is held by four screws from the camera's side into heat-set inserts in the flange (B14), two beside the clamp's far side and two in the recess: there is no loose nut.
# Position L (A10): a second print of the disc (stop finger and tie holes a quarter turn back) that stands on the flange as the first; the shaft stands a quarter turn further at tilt 0: jaws along the lens, the knob up.
HAND_BALL = 36.0                                   # the fifth review's ball round the clamp's knob (B13): information only; the owner's reach is PINCH6
CLAMP_OFF6 = 0.0                                   # the clamp's centre on the tilt axis (the owner, 2026-12-08: 32 off the axis towards the knob was rejected from the block model)
KNOB_UP6 = CLAMP[2] / 2                            # ASSUMED with CLAMP_KNOB: the knob's axis this far above the clamp's base (the middle of its 14)
PINCH6 = (20.0, 36.0)                              # TLT-23, the owner's ruling of 2026-12-06: thumb and two fingers: a slab this thick (along the tilt axis) and this far across, over the knob's length. Its size ASSUMED until he measures the knob
RECESS6 = (CLAMP[1] / 2, 38.0, 3.0)                # the fingers' recess in the disc's face (the owner, 2026-12-08): from the clamp's side face (u) out through the rim, this wide across (the slab and 1.0 a side), this deep; flat floor, square walls, inner corners r 1.0 at most
RECESS_FLOOR6, RECESS_RIM6, LAND6 = WALL_MIN6, FLANGE_MIN, 0.2   # least printed floor left over the flange in the recess; least rim left under it outside the flange (TLT-40's floor); least land under a countersunk head there (one layer, ASSUMED 0.2)
CAM_BACK6 = 45.0                                   # ASSUMED, the largest plausible: the camera's back this far behind its tripod socket; the socket on the clamp's centre line (position U)
BAL_LENS6 = 25.0                                   # TLT-48: the balance along the lens, either way
SOCKET21 = (-10.0, 70.0)                           # TLT-21 as it was: the camera's thread from 10 ahead of the tilt axis to 70 behind it (information: its middle is 30 behind)
QUARTER6 = (11.8, 6.6, 9.5, 25.4 / 20)             # the clamp's two 1/4"-20 x 3/8" button heads, from behind the floor: head room in the flange (build_tilt.py:132), hole in the floor, length, pitch
DISC_R6, DISC_AT6 = 31.6, (22, 158, 202, 338)      # the disc's four screws and the flange's four inserts: radius and degrees from +u. 158 and 202 beside the clamp's far side, 22 and 338 in the recess either side of the knob
INSERT6 = (4.0, 4.0, 5.0)                          # ASSUMED, to buy and measure: a short M3 heat-set insert: length, hole, diameter once set. The 5.7 long ones of the rest of the head do not fit the flange of 4.5
DISC_SCREW6, DISC_SINK6 = (8.0, 6.3, 1.7, 0.3), 1.0   # the far two: M3 x 8 DIN 7991: length, head Ø, head height, length tolerance; and its head this far under the disc's face, so 3.5 of thread is in the insert and the tip stays inside the flange
NEAR_SCREW6, HOLE3 = 6.0, 3.4                      # the two in the recess: M3 x 6 DIN 7991, the head's top level with the recess's floor (the same 3.5 in the insert); an M3's through hole
ENGAGE_MIN6 = 3.0                                  # least thread in the insert: one diameter
KEY2 = 2.0 / math.cos(math.radians(30))            # the 2 mm key of an M3 DIN 7991, across its corners
MOUNT_LOAD6 = (2.5, 200.0, 3.0)                    # A3's camera (kg); ASSUMED pull-out of a short insert in PETG (N; form_e.py takes 400 for the fifth pass's square nuts); the factor asked
DISC_TIE6 = (40.5, (-70.0, -88.0), 3.5)            # the camera cables' tie on the disc (TLT-25): two holes through its rim under the clamp's lower end (radius, degrees from +u, diameter). DISC_TIE5's place is under the clamp now
CABLE_X6 = 1 + math.sqrt(2)                        # four wires in a round bundle: its diameter over a wire's


def disc_screws6():
    """The disc's four screws (x, z from the tilt axis), how far each head's top lies under the disc's face, and its length: the two in the recess (x > 0), the two beside the clamp's far side."""
    at = [(DISC_R6 * math.cos(math.radians(a)), DISC_R6 * math.sin(math.radians(a))) for a in DISC_AT6]
    return [(x, z, RECESS6[2], NEAR_SCREW6) if x > 0 else (x, z, DISC_SINK6, DISC_SCREW6[0]) for x, z in at]


def _head6(f, p, th, rec=None, quarter=False):
    """Distance from a point p = (u, y, w) on what tilts, at tilt th degrees, to the head's own parts: (mm, which). Disc Ø2 half with the shaft inside it; the arm from its face back (head circle, flanks, fillet to the sole;
    the lid is behind it); the sole (its rounded edge taken square: the safe side). rec = (start, width, depth): the disc's face lies that deep lower from u = start outwards, over that width; its walls are taken to run
    to the rim at full height (the safe side). quarter: the disc is the second print for position L, its knob's side up."""
    (u, y, w), c, s = p, math.cos(math.radians(th)), math.sin(math.radians(th))
    x, z, drop, back = u * c - w * s, u * s + w * c, f["h"] - f["top"], f["xi"] - DISC_GAP
    rim, gap_y = max(math.hypot(u, w) - f["half"], 0.0), max(back - DISC_T5 - y, y - back, 0.0)
    disc = math.hypot(rim, gap_y)
    ud, wd = (w, -u) if quarter else (u, w)
    if rec and ud >= rec[0] and abs(wd) <= rec[1] / 2:
        disc = min(math.hypot(min(ud - rec[0], rec[1] / 2 - abs(wd)), gap_y), math.hypot(rim, max(back - DISC_T5 + rec[2] - y, y - back, 0.0)))
    flat = min(max(math.hypot(x, z) - f["half"], 0.0), math.hypot(max(abs(x) - f["half"], 0.0), max(z, -drop - z, 0.0)), math.hypot(max(abs(x) - f["half"] - f.get("fil", 0.0), 0.0), max(z + drop - f.get("fil", 0.0), -drop - z, 0.0)))
    return min((disc, "the disc"), (math.hypot(max(f["xi"] - y, 0.0), flat), "the arm's face"), (math.hypot(max(z + drop, 0.0), max(math.hypot(x, y) - f["sole"], 0.0)), "the sole"))


def _pt_box(p, b):
    """Distance from a point to a box ((x0, x1), (y0, y1), (z0, z1)); 0 inside it."""
    return math.sqrt(sum(max(lo - v, v - hi, 0.0) ** 2 for v, (lo, hi) in zip(p, b)))


def _steps(a, b):
    """a .. b in steps of at most 2 mm, both ends included: a box's face is sampled, not only its corners."""
    n = int(math.ceil((b - a) / 2.0))
    return [a + (b - a) * i / n for i in range(n + 1)]


def mount():
    """TLT-48 (TLT-21, TLT-23, TLT-38; review B13, B14): the camera mount group on the disc of form F174S, the clamp on the tilt axis, line by line. Returns the exit code: the lines against the head's own parts. Lines against
    what the clamp holds (bracket and camera, ASSUMED) are counted apart, for the owner."""
    f = FORMS6[CAB_FORM]
    face = f["xi"] - DISC_GAP - DISC_T5                              # the disc's face, the clamp's base
    assert abs(_head6(f, (0.0, face - 5.0, 0.0), 30)[0] - 5.0) < 1e-9 and abs(_head6(f, (f["half"] + 3.0, face + 1.0, 0.0), 0)[0] - 3.0) < 1e-9, "self-check: a point before the disc and one beside its rim"
    assert abs(_head6(f, (0.0, f["xi"] - 4.0, -80.0), 0)[0] - 4.0) < 1e-9 and _head6(f, (0.0, f["xi"] - 4.0, -80.0), 0)[1] == "the arm's face" and abs(_head6(f, (0.0, -40.0, f["top"] - f["h"] + 7.0), 0)[0] - 7.0) < 1e-9, "self-check: before the arm's face and over the sole"
    assert _pt_box((3.0, 0.0, 0.0), ((0, 1), (-1, 1), (-1, 1))) == 2.0, "self-check: a point and a box"
    assert _head6(f, (36.0, face + 1.0, 0.0), 0)[0] == 0.0 and abs(_head6(f, (36.0, face + 1.0, 0.0), 0, (25.0, 38.0, 3.0))[0] - 2.0) < 1e-9 and abs(_head6(f, (27.0, face + 1.0, 0.0), 0, (25.0, 38.0, 3.0))[0] - 2.0) < 1e-9, "self-check: a point in the recess, over its floor and beside its wall"
    assert abs(_head6(f, (0.0, face + 1.0, 36.0), 0, (25.0, 38.0, 3.0), True)[0] - 2.0) < 1e-9 and _head6(f, (0.0, face + 1.0, 36.0), 0, (25.0, 38.0, 3.0))[0] == 0.0, "self-check: the recess of the second print is on its upper side"
    fails, zeros, held = [], [], []

    def line(name, m, text, unit="mm", own=True):
        """own: against the head's own parts (the exit code). Not own: against the ASSUMED bracket and camera, counted apart."""
        m = None if m is None else round(m, 9) + 0.0
        tag = "    " if m is None else "ok  " if m >= -1e-9 else "FAIL" if own else "MISS"
        print("  %s %s: %s%s" % (tag, name, "" if m is None else "%+.2f %s; " % (m, unit), text))
        if m is not None and m < -1e-9:
            (fails if own else held).append(name)
        elif m is not None and abs(m) < 1e-9:
            zeros.append(name)

    rb, yk, out = HAND_BALL / 2, face - KNOB_UP6, CLAMP[1] / 2 + CLAMP_KNOB[1] / 2
    s, rec = CLAMP_OFF6, RECESS6
    U = (s + out, yk, 0.0)                                           # the middle of the knob, position U
    floor = DISC_T5 - SHAFT_FLANGE[1]                                # the disc's floor over the shaft's flange
    print("MOUNT (TLT-48; TLT-21, TLT-23, TLT-38; review B13, B14) in form %s: disc Ø%.0f x %.1f, its face at y %.1f, the arm's face at y %.1f, axis %.1f, the sole's top %.1f. Clamp %.0f x %.0f x %.0f on the face (CLAMP_SUNK5 %.0f, floor %.1f, stack %.1f: none changes), "
          "its knob Ø%.0f x %.0f out of the middle of a %.0f side, its axis %.1f above the clamp's base (ASSUMED)"
          % (CAB_FORM, 2 * f["half"], DISC_T5, face, f["xi"], f["h"], f["top"], *CLAMP, CLAMP_SUNK5, floor, STACK5, *CLAMP_KNOB, CLAMP[0], KNOB_UP6))
    print("A. the clamp's place, the knob and the recess (TLT-48, TLT-23: thumb and two fingers reach the knob, a slab %.0f x %.0f over it; review B13). The clamp's centre on the tilt axis (the owner, 2026-12-08). Position U: jaws upright, the knob to the camera's back, "
          "the clamp at u %.0f .. %.0f, w +-%.0f. The fingers' recess in the disc's face: from the clamp's side face at u %.1f out through the rim, %.0f across, %.1f deep, flat floor, square walls (inner corners r 1.0 at most). "
          "Position L (A10): a second print of the disc, the same but for its stop finger and the cables' tie holes a quarter turn back; it stands on the flange as the first, and the shaft stands a quarter turn further at tilt 0: jaws along the lens, the knob up, the recess up. "
          "The sensor's zero is then a quarter turn further: an offset in firmware per position"
          % (*PINCH6, s - CLAMP[1] / 2, s + CLAMP[1] / 2, CLAMP[0] / 2, *rec))
    slab = ((s + CLAMP[1] / 2, s + CLAMP[1] / 2 + CLAMP_KNOB[1]), (yk - PINCH6[0] / 2, yk + PINCH6[0] / 2), (-PINCH6[1] / 2, PINCH6[1] / 2))    # (u, y, w), position U
    into = slab[1][1] - face
    line("pinch slab in the recess: depth, width a side, start", min(rec[2] - into, (rec[1] - PINCH6[1]) / 2, slab[0][0] - rec[0]), "the slab reaches %.1f under the disc's face (its half thickness %.1f less the knob's axis %.1f above the clamp's base), the recess is %.1f deep; %.1f a side across; "
         "it starts at the clamp's side face, where the slab starts. Each mm the knob's axis is higher than ASSUMED takes one off the depth needed" % (into, PINCH6[0] / 2, KNOB_UP6, rec[2], (rec[1] - PINCH6[1]) / 2))
    for tag, box, q in (("U", slab, False), ("L", (slab[2], slab[1], slab[0]), True)):
        pts = [(u, y, w) for u in _steps(*box[0]) for y in box[1] for w in _steps(*box[2])]
        m, who, th = min((*_head6(f, c_, th, rec, q), th) for c_ in pts for th in range(-90, 91))
        line("pinch grip on the knob against the head's own parts, position %s, tilt -90 .. +90" % tag, m,
             "thumb and two fingers: a slab %.0f thick (y %.1f .. %.1f) and %.0f across, over the knob's %.0f (ASSUMED envelope); nearest %s at tilt %+d, %.2f from the slab; without the recess %+.2f"
             % (PINCH6[0], *box[1], PINCH6[1], CLAMP_KNOB[1], who, th, m, min(_head6(f, c_, 0)[0] for c_ in pts) - into if into > 0 else m))
    far = math.hypot(slab[0][1], slab[2][1])
    line("clamp, knob and pinch slab inside the swing", min(CLAMP_R_MAX - (s + CLAMP[1] / 2 + CLAMP_KNOB[1]), f["h"] - f["top"] - far - R3_PASS), "the knob's tip sweeps r %.1f (CLAMP_R_MAX %.0f), the clamp's far corners r %.1f, the slab's far corners r %.1f; the sole's top is %.1f under the axis"
         % (s + CLAMP[1] / 2 + CLAMP_KNOB[1], CLAMP_R_MAX, math.hypot(s + CLAMP[1] / 2, CLAMP[0] / 2), far, f["h"] - f["top"]))
    line("clamp's seat on the disc (information)", None, "the whole base lies on the disc: its corners at r %.1f, %.1f inside the rim; the knob's tip is level with the rim (r %.1f of %.0f), so the outer form changes by the recess only"
         % (math.hypot(s + CLAMP[1] / 2, CLAMP[0] / 2), f["half"] - math.hypot(s + CLAMP[1] / 2, CLAMP[0] / 2), s + CLAMP[1] / 2 + CLAMP_KNOB[1], f["half"]))
    line("floor under the clamp (TLT-40, R5)", floor - FLANGE_MIN, "%.1f over the shaft's flange; outside the flange (r %.0f) the disc is %.1f solid; the recess starts at the clamp's side face, not under it" % (floor, SHAFT_FLANGE[0] / 2, DISC_T5))
    line("recess's floor over the shaft's flange", floor - rec[2] - RECESS_FLOOR6, "%.1f of the floor's %.1f is left over the flange, from u %.1f to the flange's rim (r %.0f); %.1f asked (TLT-42's thinnest wall). The flange itself is not cut: the recess ends %.1f before it"
         % (floor - rec[2], floor, rec[0], SHAFT_FLANGE[0] / 2, RECESS_FLOOR6, floor - rec[2]))
    line("disc's rim under the recess, outside the flange", DISC_T5 - rec[2] - RECESS_RIM6, "%.1f of %.1f is left from r %.0f to the rim; %.1f asked (TLT-40's floor); the stop finger and its groove (r %.1f .. %.1f) are on the back of that rim"
         % (DISC_T5 - rec[2], DISC_T5, SHAFT_FLANGE[0] / 2, RECESS_RIM6, *STOP4[0]))
    r5 = [(m, t) for n, m, t in form6(CAB_FORM) if n.startswith("R5 camera")][0]
    line("R5 camera's centre off the pan axis (TLT-07), from --form6", r5[0], "the clamp stands on the face as before, the stack stays %.1f: %s" % (STACK5, r5[1].split(":")[0]))
    line("camera's thread along the lens in position U (information)", None, "on the clamp's centre line (ASSUMED: an L-bracket's upright leg in upright jaws): on the tilt axis. TLT-21 as it was asked %.0f ahead to %.0f behind, middle %.0f: a camera whose centre of mass is over its thread balances"
         % (-SOCKET21[0], SOCKET21[1], sum(SOCKET21) / 2))
    print("  compared and not chosen, each with its miss:")
    line("the clamp 32 off the axis towards its knob (no recess)", None, "rejected by the owner on 2026-12-08 from the block model: the clamp 10.0 over the disc's rim")
    com = [STACK5 + into + w / 2 - f["xi"] for w in CAMERA_W]
    line("no recess, the clamp %.1f further out along the tilt axis" % into, None, "the camera's centre %.1f / %.1f against R5's %.0f / %.0f: %+.1f mm; the owner chose the recess" % (*com, *COM_MAX4, min(c_ - k for c_, k in zip(COM_MAX4, com))))
    line("the recess over the disc's whole chord from the clamp's side (a step, not a pocket)", None, "it holds too, and takes the face either side of the fingers as well: %.0f wide at the clamp's side where %.0f is needed; the pocket leaves the rim's face whole but for %.0f"
         % (2 * math.sqrt(f["half"] ** 2 - rec[0] ** 2), rec[1], rec[1]))
    tie_s = [(TIE_R6 * math.cos(math.radians(a)), TIE_R6 * math.sin(math.radians(a))) for a in TIES4]                # the ties in the shaft's frame (--drive)
    slot_w = CLAMP_SIDE[0] - QUARTER6[1] / 2 - max(z + FLOOR_HOLE6 / 2 for x, z in tie_s if s - CLAMP_SIDE[1] - BAL_LENS6 <= x <= s - CLAMP_SIDE[1] + BAL_LENS6)
    line("the mount giving the balance: the clamp's screws in slots of +-%.0f along the lens in the floor" % BAL_LENS6, None, "a slot for a 1/4 inch screw (%.1f wide at w %.1f, u %.1f .. %.1f) leaves %+.2f to a tie's hole (Ø%.1f) where a wall of %.1f is asked: %+.2f; the clamp would stand off the axis again, and the screws' heads are behind the floor, so every change takes the disc off"
         % (QUARTER6[1], CLAMP_SIDE[0], s - CLAMP_SIDE[1] - BAL_LENS6, s - CLAMP_SIDE[1] + BAL_LENS6, slot_w, FLOOR_HOLE6, WALL_MIN6, slot_w - WALL_MIN6))
    print("B. the disc on the shaft's flange and the clamp's own screws (review B14; TLT-38): four countersunk M3 DIN 7991 from the camera's side at r %.1f, %s degrees, into short heat-set inserts (%.1f long, ASSUMED) set from the flange's back at the same places. "
          "The two beside the clamp's far side are M3 x %.0f, heads %.1f under the face; the two in the recess, either side of the knob, are M3 x %.0f, heads level with the recess's floor. The clamp is held from behind the floor by its two 1/4 inch threads, as in the fifth pass; "
          "its 3/8 inch thread in the centre is not used (TLT-38 names it: two screws already keep the clamp from turning)" % (DISC_R6, "/".join("%d" % a for a in DISC_AT6), INSERT6[0], DISC_SCREW6[0], DISC_SINK6, NEAR_SCREW6))
    pol = lambda r, a: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
    turn = lambda p: (-p[1], p[0])                                   # a place in the disc, seen in the shaft's frame with the disc a quarter turn on the flange (not chosen)
    qd = [(s - CLAMP_SIDE[1], sz * CLAMP_SIDE[0]) for sz in (1, -1)]  # the clamp's two screws in the disc and their heads' rooms in the flange: ASSUMED on the far side of the centre from the knob, as build_tilt.py's SIDE
    scr = [pol(DISC_R6, a) for a in DISC_AT6]                        # the disc's screws and the flange's inserts
    near, far_ = [p for p in scr if p[0] > s], [p for p in scr if p[0] < s]
    assert len(near) == 2 and len(far_) == 2, "self-check: two screws either side of the clamp"
    gap = lambda A, B: min((math.dist(a, b), a, b) for a in A for b in B)
    pocket = (NUT3[0] + 0.6) / math.sqrt(3)                           # the tie nuts' pockets as build_tilt.py cuts them: their corners' radius
    d, a, b = gap(qd, tie_s)
    line("clamp screws' head rooms to the ties' nut pockets", d - QUARTER6[0] / 2 - pocket - WALL_MIN6, "rooms Ø%.1f in the flange at (%.1f, +-%.1f); nearest a pocket (corners r %.2f) at (%.2f, %.2f): %.2f between centres, %.2f of wall, %.1f asked"
         % (QUARTER6[0], *qd[0], pocket, *b, d, d - QUARTER6[0] / 2 - pocket, WALL_MIN6))
    d, a, b = gap(qd, scr)
    line("head rooms to the inserts and to the flange's rim", min(d - QUARTER6[0] / 2 - INSERT6[2] / 2, SHAFT_FLANGE[0] / 2 - math.hypot(*qd[0]) - QUARTER6[0] / 2) - WALL_MIN6, "nearest insert %.2f between centres, %.2f of wall; the rooms reach r %.2f in a flange of r %.0f; "
         "%.0f %% of the flange's ring at r %.1f is left" % (d, d - QUARTER6[0] / 2 - INSERT6[2] / 2, math.hypot(*qd[0]) + QUARTER6[0] / 2, SHAFT_FLANGE[0] / 2,
                                                          100 * sum(1 for k in range(720) if all(math.dist(pol(math.hypot(*qd[0]), k / 2), r_) > QUARTER6[0] / 2 for r_ in qd)) / 720, math.hypot(*qd[0])))
    d = gap(qd, tie_s)[0]
    d2 = gap(scr, tie_s)[0]
    d3 = gap(scr, qd)[0]
    line("holes in the floor: the clamp's two, the ties' three, the disc's four", min(d - QUARTER6[1] / 2 - FLOOR_HOLE6 / 2, d2 - DISC_SCREW6[1] / 2 - FLOOR_HOLE6 / 2, d3 - DISC_SCREW6[1] / 2 - QUARTER6[1] / 2) - WALL_MIN6,
         "a 1/4 inch hole (Ø%.1f) to a tie's hole (Ø%.1f at r %.2f): %.2f of wall; a disc screw's head bore (Ø%.1f) to a tie's hole %.2f, to a 1/4 inch hole %.2f; %.1f asked. All the ties' holes are under the clamp"
         % (QUARTER6[1], FLOOR_HOLE6, TIE_R6, d - QUARTER6[1] / 2 - FLOOR_HOLE6 / 2, DISC_SCREW6[1], d2 - DISC_SCREW6[1] / 2 - FLOOR_HOLE6 / 2, d3 - DISC_SCREW6[1] / 2 - QUARTER6[1] / 2, WALL_MIN6))
    side_f = s - CLAMP[1] / 2 - max(p[0] for p in far_)              # the clamp's far side face past the far screws
    line("R4 a straight 2 mm key in the far two screws, beside the clamp", side_f - KEY2 / 2 - R4_SPARE, "the screws at u %.2f, w +-%.2f; the clamp's side face at u %.1f: %.2f round the key (%.2f across corners), %.0f asked; the head's bore ends %.2f before the clamp. The carrier is out of the clamp (a camera would stand over the screws)"
         % (far_[0][0], abs(far_[0][1]), s - CLAMP[1] / 2, side_f - KEY2 / 2, KEY2, R4_SPARE, side_f - DISC_SCREW6[1] / 2))
    side_n, knob_n = min(p[0] for p in near) - (s + CLAMP[1] / 2), min(abs(p[1]) for p in near) - CLAMP_KNOB[0] / 2
    line("R4 a straight 2 mm key in the two screws in the recess, between the clamp and the knob", min(side_n, knob_n) - KEY2 / 2 - R4_SPARE, "the screws at u %.2f, w +-%.2f: %.2f round the key to the clamp's side face (u %.1f), %.2f to the knob (Ø%.0f, ASSUMED, its underside %.1f over the face); %.0f asked. "
         "ASSUMED: nothing of the clamp but the knob stands past its %.0f side" % (near[0][0], abs(near[0][1]), side_n - KEY2 / 2, s + CLAMP[1] / 2, knob_n - KEY2 / 2, CLAMP_KNOB[0], KNOB_UP6 - CLAMP_KNOB[0] / 2, R4_SPARE, CLAMP[0]))
    line("the recess's screws' heads on its floor, inside its walls and over the flange", min(side_n - DISC_SCREW6[1] / 2, rec[1] / 2 - max(abs(p[1]) for p in near) - DISC_SCREW6[1] / 2, SHAFT_FLANGE[0] / 2 - DISC_R6),
         "a head (Ø%.1f) ends %.2f from the wall at the clamp's side and %.2f from a side wall; its top level with the floor: %+.2f to the pinch slab. A button head there would stand 1.65 into the slab" % (DISC_SCREW6[1], side_n - DISC_SCREW6[1] / 2, rec[1] / 2 - max(abs(p[1]) for p in near) - DISC_SCREW6[1] / 2, rec[2] - into))
    back = f["xi"] - DISC_GAP
    tip, tip_n = face + DISC_SINK6 + DISC_SCREW6[0], face + rec[2] + NEAR_SCREW6
    line("insert in the flange's thickness", SHAFT_FLANGE[1] - INSERT6[0], "%.1f long in %.1f, set from the back and flush with it (y %.1f .. %.1f): the screw pulls it into the flange, not out of it" % (INSERT6[0], SHAFT_FLANGE[1], back - INSERT6[0], back))
    line("insert's wall to the flange's rim", SHAFT_FLANGE[0] / 2 - DISC_R6 - INSERT6[2] / 2 - WALL_MIN6, "at r %.1f, Ø%.1f once set, in a flange of r %.0f: %.2f, %.1f asked" % (DISC_R6, INSERT6[2], SHAFT_FLANGE[0] / 2, SHAFT_FLANGE[0] / 2 - DISC_R6 - INSERT6[2] / 2, WALL_MIN6))
    line("disc screws' thread in the insert, at its shortest", min(tip, tip_n) - DISC_SCREW6[3] - (back - INSERT6[0]) - ENGAGE_MIN6, "M3 x %.0f, its head's top %.1f under the face: tip at y %.1f; M3 x %.0f in the recess, its head's top %.1f under the face: tip at y %.1f; %.1f in the insert (%.1f at -%.1f); %.1f asked"
         % (DISC_SCREW6[0], DISC_SINK6, tip, NEAR_SCREW6, rec[2], tip_n, min(tip, tip_n) - (back - INSERT6[0]), min(tip, tip_n) - DISC_SCREW6[3] - (back - INSERT6[0]), DISC_SCREW6[3], ENGAGE_MIN6))
    line("disc screws' tip inside the flange's back, at its longest", back - max(tip, tip_n) - DISC_SCREW6[3], "the flange's back at y %.1f turns %.1f before the arm's face: the tip ends %.1f inside it (%.1f at +%.1f). An M3 x %.0f put in the recess by mistake would end at y %.1f, at the arm's face: the two lengths are named in the order"
         % (back, DISC_GAP, back - max(tip, tip_n), back - max(tip, tip_n) - DISC_SCREW6[3], DISC_SCREW6[3], DISC_SCREW6[0], face + rec[2] + DISC_SCREW6[0]))
    line("floor under a far screw's head", floor - DISC_SINK6 - DISC_SCREW6[2] - WALL_MIN6, "%.1f of the floor's %.1f under the countersink, %.1f asked; beside the clamp, not under it (TLT-40's %.0f is the floor under the clamp)"
         % (floor - DISC_SINK6 - DISC_SCREW6[2], floor, WALL_MIN6, FLANGE_MIN))
    land = floor - rec[2] - DISC_SCREW6[2]
    line("land under a countersunk head in the recess's floor", land - LAND6, "the head's cone (%.1f) in a floor of %.1f leaves %.1f under it; %.1f asked (one layer, ASSUMED): the cone carries the screw, the land only keeps the hole round. The thinnest place of this layout: a fit print shows it, "
         "and each 0.1 the knob's axis is lower than ASSUMED takes 0.1 off it" % (DISC_SCREW6[2], floor - rec[2], land, LAND6))
    R_ = SHAFT_FLANGE[0] / 2
    arm = STACK5 - DISC_GAP - DISC_T5 + CAMERA_W[1] / 2              # the camera's centre before the disc's face
    M_ = MOUNT_LOAD6[0] * 9.81 * (arm + floor)

    def pull_at(P, a_):
        """Pull on the most loaded screw of P when the joint opens on the side at a_ degrees: it turns about the flange's rim on the other side."""
        lv = [R_ + p[0] * math.cos(math.radians(a_)) + p[1] * math.sin(math.radians(a_)) for p in P]
        return M_ * max(lv) / sum(l_ * l_ for l_ in lv)

    pull, pa = max((pull_at(scr, a_), a_) for a_ in range(360))
    line("disc's four screws under the camera's weight (ASSUMED pull-out)", MOUNT_LOAD6[1] / pull - MOUNT_LOAD6[2], "%.1f kg, its centre %.1f before the flange's front, the joint opening towards any side (worst at %d degrees, turning about the flange's rim opposite): %.1f N on a screw against %.0f N, a factor %.1f of %.0f; standing still, no shock"
         % (MOUNT_LOAD6[0], arm + floor, pa, pull, MOUNT_LOAD6[1], MOUNT_LOAD6[1] / pull, MOUNT_LOAD6[2]), "factor")
    seat = math.pi * (DISC_SCREW6[1] + HOLE3) / 2 * (floor - rec[2] + land) / 2   # the cut round a head in the recess: the mean of head and hole, over the mean of the floor and the land
    bear = math.pi / 4 * (DISC_SCREW6[1] ** 2 - HOLE3 ** 2)
    line("recess's floor round a screw's head, in shear under that pull", ACROSS6 / (pull / seat) - MOUNT_LOAD6[2], "%.1f N over %.1f mm2 (Ø%.2f x %.2f, the means of head and hole and of floor and land): %.2f N/mm2 against %.0f, a factor %.1f of %.0f. "
         "The cone's seat (%.1f mm2) takes %.0f N at %.0f N/mm2: these four are tightened by the key's short arm, hand-tight (no torque figure; a fit print)" % (pull, seat, (DISC_SCREW6[1] + HOLE3) / 2, (floor - rec[2] + land) / 2, pull / seat, ACROSS6, ACROSS6 / (pull / seat), MOUNT_LOAD6[2], bear, bear * ACROSS6, ACROSS6), "factor")
    line("1/4 inch screws' thread in the clamp (ASSUMED depth)", QUARTER6[2] - floor - 3 * QUARTER6[3], "%.1f long through a floor of %.1f: %.2f in the clamp, three threads (%.2f) asked; the clamp's thread must be that deep" % (QUARTER6[2], floor, QUARTER6[2] - floor, 3 * QUARTER6[3]))
    line("loose nuts with the disc off (B14)", None, "none: the inserts are melted into the flange; the ties' nyloc nuts stay tight on their ties; the clamp's two screws stay in the clamp")
    print("  compared and not chosen (B14, A10):")
    d, a, b = gap([turn(p) for p in qd], tie_s)
    line("position L by the same disc a quarter turn on the flange (the ruling of 2026-12-06 as worded)", None, "with the clamp on the axis a head room of the clamp for L, at (%.1f, %.1f), is %.2f from the centre of a tie's nut pocket at (%.2f, %.2f): %+.2f of wall, %.1f asked: %+.2f mm. No turn of the three ties clears four rooms. "
         "So L is the second print, which the stop finger asked already, standing on the flange as the first: two rooms and four inserts in the flange, not three and eight" % (*a, d, *b, d - QUARTER6[0] / 2 - pocket, WALL_MIN6, d - QUARTER6[0] / 2 - pocket - WALL_MIN6))
    under = [p for p in (pol(31.0, a_) for a_ in (90, 180, 270)) if abs(p[0] - s) < CLAMP[1] / 2 and abs(p[1]) < CLAMP[0] / 2]
    line("the three screws of the place off the axis (r 31 at 90/180/270)", None, "%d of them lie under the clamp, which goes on the disc before the disc goes on the flange: no key reaches them" % len(under))
    line("two screws only, beside the clamp's far side", None, "the joint opening on the knob's side turns about the flange's rim %.1f from them: %.0f N on a screw, a factor %.1f of %.0f" % (R_ + far_[0][0], pull_at(far_, 0), MOUNT_LOAD6[1] / pull_at(far_, 0), MOUNT_LOAD6[2]))
    nut = 2.4                                                         # ASSUMED: an M3 hex nut DIN 934
    line("hex nuts in pockets open to the flange's back, kept in by the shadow gap", None, "the gap (%.1f) is less than the nut (%.1f), so none falls; but a nut flush with the back takes %.1f of an M3 x %.0f's thread where %.1f is asked: %+.1f mm, and an M3 x %.0f ends %.1f in the shadow gap"
         % (DISC_GAP, nut, tip - (back - nut), DISC_SCREW6[0], nut, tip - (back - nut) - nut, DISC_SCREW6[0] + 2, tip + 2 - back))
    line("screws the other way round, from the flange into the disc", None, "their heads would face the arm across the shadow gap of %.1f: no key reaches them with the shaft in the arm" % DISC_GAP)
    print("C. the stop and the balance (TLT-48, TLT-23, TLT-21). The head ends at the clamp (A9): these lines are against the ASSUMED bracket and camera and are counted apart")
    yc = face - CLAMP[2]                                              # the clamp's face towards the camera
    br = ((s - BRACKET[0] / 2, s + BRACKET[0] / 2), (yc - BRACKET_PROUD, yc + BRACKET_SUNK), (-CLAMP[0] / 2 - (BRACKET[2] - CLAMP[0]), CLAMP[0] / 2 + (BRACKET[2] - CLAMP[0])))   # the upright leg, over its whole travel
    cam = ((s + CAM_BACK6 - CAMERA[1], s + CAM_BACK6), (yc - BRACKET_PROUD - CAMERA_GAP - CAMERA_W[0], yc - BRACKET_PROUD - CAMERA_GAP), (-CAMERA[2], CAMERA[3]))
    line("pinch grip against the bracket and the camera, position U", min(_box_sep(slab, br), _box_sep(slab, cam)), "the slab is %.2f from the bracket's leg and %.2f from the camera's side: the fingers come from above, from below and from the arm's side, which are open; the hand's back does not fit, a pinch does"
         % (_box_sep(slab, br), _box_sep(slab, cam)), own=False)
    line("the whole ball of %.0f round the knob (rejected by the owner, information)" % HAND_BALL, None, "%+.2f against the bracket's upright leg, %+.2f against the camera, %+.2f against the disc's face without a recess"
         % (_pt_box(U, br) - rb, _pt_box(U, cam) - rb, KNOB_UP6 - rb))
    rise = BRACKET[2] - CLAMP[0]
    line("balance in height, position U (TLT-21; information)", None, "the upright leg (%.0f, ASSUMED) slides in the jaws (%.0f): %.0f mm with the jaws full, less what its stop takes" % (BRACKET[2], CLAMP[0], rise))
    line("balance along the lens +-%.0f with the owner's L-bracket, position U" % BAL_LENS6, 0.0 - BAL_LENS6, "the head gives none: an L-bracket's upright leg slides upright only, and the clamp stands on the tilt axis. It is met only if the bracket's leg under the camera lets the camera's screw move along the lens: "
         "it waits on measurement 6 below" % (), own=False)
    line("balance along the lens +-%.0f, position L (information)" % BAL_LENS6, None, "the carrier slides along the lens in the jaws: it needs a dovetail along the lens of %.0f + 2 x %.0f = %.0f between its two stops for the jaws to stay full (a leg of %.0f gives +-%.0f). "
         "The owner's L-bracket does not lie that way with a level camera; the carrier is IDEA-06's cradle or an Arca rail, its dovetail on the tilt axis: a proposal, not designed" % (CLAMP[0], BAL_LENS6, CLAMP[0] + 2 * BAL_LENS6, BRACKET[2], rise / 2))
    tongue = math.hypot(s + BRACKET[0] / 2, CLAMP[0] / 2 + rise + BRACKET[1]) - f["half"]
    line("the stop (TLT-23): a screw in the carrier at each end of the travel, not placed until the bracket is measured", None, "a stop on the head would have to catch the L-bracket's lower leg at the foot of its travel, %.1f below the axis: a tongue %.1f past the disc's rim, sized on a leg nobody measured; and in position L one at each end of a carrier, %.0f or more either side of the clamp, %.1f past the rim. "
         "So (the owner's ruling) the stop is a screw standing out of the carrier's clamped face, meeting the clamp's end, one at each end of the travel: in position U within %.0f of the upright leg's free end (gravity pulls the bracket that way at every tilt angle) and at the L's corner, "
         "in position L %.0f apart for +-%.0f. From the bracket it needs threaded holes there; from the clamp a bed that is lower than the jaws' seat and ends square, so the screw's head meets it: it waits on measurements 4 and 5 below"
         % (CLAMP[0] / 2 + rise + BRACKET[1], tongue, CLAMP[0] / 2 + BAL_LENS6, CLAMP[0] / 2 + BAL_LENS6 - f["half"], rise, CLAMP[0] + 2 * BAL_LENS6, BAL_LENS6), own=False)
    held.append("the stop (TLT-23): not placed, waits on measurements 4 and 5 (the clamp's bed, the bracket)")
    cb = ((cam[0][1], -CAMERA[2]), (cam[0][0], -CAMERA[2]))
    line("the ASSUMED camera inside the swing (TLT-08), position U", SWING_R - max(math.hypot(*p) for p in cb), "its base %.0f under the axis, its back %.0f behind it: the far lower corner at r %.1f of %.0f" % (CAMERA[2], cam[0][1], max(math.hypot(*p) for p in cb), SWING_R), own=False)
    print("D. the four camera cables from the port to what tilts (TLT-25, TLT-36, as far as the mount touches them): out of the port in the arm's face, flat along the face between it and the plane of the disc's face, up to a tie through two holes in the disc's rim under the clamp's lower end, "
          "then along the clamp's lens side to the carrier. A loop model is not made")
    port = (PORT6[0][0], PORT6[1][1] - f["h"])                        # the port's corner nearest the tilt axis (u, w)
    line("port clear of the disc's rim (moving to fixed)", math.hypot(*port) - f["half"] - CLR4, "its nearest corner at r %.1f, the disc r %.0f: the disc cannot close on a cable in the port" % (math.hypot(*port), f["half"]))
    cable = CABLE_X6 * HARNESS_WIRE_D["assumed"]["motor"]
    line("cables on the arm's face and what sweeps past the port (information)", None, "nothing of the mount passes outside the disc's rim any more (the clamp's corners r %.1f, the knob's tip r %.1f, the disc r %.0f): a cable of four wires (Ø%.2f, ASSUMED wire Ø%.1f) on the face before the port meets no moving part; only the fingers' slab reaches r %.1f, %.1f before the face"
         % (math.hypot(s + CLAMP[1] / 2, CLAMP[0] / 2), s + CLAMP[1] / 2 + CLAMP_KNOB[1], f["half"], cable, HARNESS_WIRE_D["assumed"]["motor"], far, f["xi"] - slab[1][1]))
    tr, ta, td = DISC_TIE6
    th_ = [pol(tr, a) for a in ta] + [(p[1], -p[0]) for p in [pol(tr, a) for a in ta]]   # the pair of the first print, and the pair of the second print (position L), a quarter turn back
    clampbox = ((s - CLAMP[1] / 2, s + CLAMP[1] / 2), (-CLAMP[0] / 2, CLAMP[0] / 2))
    clamp_d = min(math.hypot(max(clampbox[0][0] - u, u - clampbox[0][1], 0.0), max(clampbox[1][0] - w, w - clampbox[1][1], 0.0)) for u, w in th_)
    rec_d = min(math.hypot(max(rec[0] - u, 0.0), max(abs(w) - rec[1] / 2, 0.0)) for u, w in th_)
    line("tie holes in the disc's rim: beside the clamp and the recess, in solid rim", min(clamp_d - td / 2 - R3_PASS, rec_d - td / 2 - WALL_MIN6, tr - td / 2 - SHAFT_FLANGE[0] / 2 - WALL_MIN6, f["half"] - tr - td / 2 - WALL_MIN6, gap(th_, scr)[0] - td / 2 - DISC_SCREW6[1] / 2 - WALL_MIN6),
         "two holes Ø%.1f at r %.1f, %.0f and %.0f degrees, and in the second print a quarter turn back: %.2f from the clamp's base (%.0f asked), %.2f of wall to the recess, %.2f to the flange's pocket, %.2f to the rim, %.2f to a disc screw's head bore (%.1f asked)"
         % (td, tr, *ta, clamp_d - td / 2, R3_PASS, rec_d - td / 2, tr - td / 2 - SHAFT_FLANGE[0] / 2, f["half"] - tr - td / 2, gap(th_, scr)[0] - td / 2 - DISC_SCREW6[1] / 2, WALL_MIN6))
    pc = (sum(PORT6[0]) / 2, sum(PORT6[1]) / 2 - f["h"])
    chord = [math.dist(pc, pol(tr, sum(ta) / 2 + th)) for th in range(-90, 91)]
    line("the loop from the port to the tie (information)", None, "from the port's middle to the tie: %.1f mm at the nearest tilt, %.1f at +-90: the loop is at least %.0f long and has %.0f to lose in between; where that slack lies is not modelled" % (min(chord), max(chord), max(chord), max(chord) - min(chord)))
    print("  order (TLT-48), the shaft in the arm, the disc on the bench:")
    for i, step in enumerate(("four short inserts into the shaft's flange from its back, before the shaft goes into the arm (soldering iron; the flange lying on its front)",
                              "the clamp on the disc's face, its knob over the recess; two 1/4 inch x 3/8 button heads from behind the floor (bench, the disc in the hand)",
                              "the disc over the flange, the recess to the camera's back (the second print: the recess up): the ties' tips enter their holes in the floor",
                              "the two M3 x %.0f beside the clamp's far side, then the two M3 x %.0f in the recess, either side of the knob: a straight 2 mm key from the camera's side, the carrier out of the clamp; hand-tight" % (DISC_SCREW6[0], NEAR_SCREW6),
                              "the camera's cables out of the port, flat up the arm's face, a tie-wrap through the two holes in the rim under the clamp",
                              "a stop screw at each end of the carrier's travel, the carrier into the jaws, the knob with thumb and two fingers in the recess",
                              "disc off again (the stop's fillers, the belt, the other position): carrier out, four screws; nothing loose stays behind in the flange"), 1):
        print("    %d. %s" % (i, step))
    print("  ASSUMED: the knob (Ø%.0f x %.0f, in the middle of a long side, its axis %.1f above the base); the two 1/4 inch threads on the far side of the centre from the knob and their depth; the bracket (%.0f x %.0f, legs %.0f and %.0f, %.0f sunk in the jaws); the camera (%.0f long, back %.0f behind its thread); "
          "the short insert (%.1f long, hole %.1f, Ø%.1f set) and its pull-out; the pinch's envelope; a cable's Ø; the printed layer of %.1f. Not covered: that nothing else on the shaft minds the quarter turn of position L (the ties repeat every 120 degrees; the magnet's zero is firmware's; pulley and belt: --drive, F); "
          "the second print's stop finger; the cables' loop and its slack; TLT-25's carrier for zoom and focus and TLT-36's clamp for the camera's own cables; the flange's stiffness with two head rooms; heat-setting an insert in a flange of %.1f without bending it and the countersink's land of %.1f (a fit print); "
          "build_tilt.py's disc has the four screws but no recess, and its tie holes are the old place"
          % (*CLAMP_KNOB, KNOB_UP6, *BRACKET[:2], *BRACKET[2:], BRACKET_SUNK, CAMERA[1], CAM_BACK6, *INSERT6, LAND6, SHAFT_FLANGE[1], land))
    alt = gap([(s + CLAMP_SIDE[1], sz * CLAMP_SIDE[0]) for sz in (1, -1)], tie_s)[0] - QUARTER6[0] / 2 - pocket
    print("  to measure, calliper on the part (each with the lines it can flip):")
    for i, step in enumerate(("clamp: the knob's axis above the clamp's base (jaws of the calliper on the base and on the knob's top, less half the knob's Ø). It sets the recess's depth: at %.1f as ASSUMED the depth is %.1f; from %.1f down the land under the recess's screws is short, from %.1f down the recess's floor; higher makes the recess shallower"
                              % (KNOB_UP6, rec[2], KNOB_UP6 - (land - LAND6), KNOB_UP6 - (floor - rec[2] - RECESS_FLOOR6)),
                              "clamp: how far the knob stands out of the clamp's side with the jaw open, and its Ø. They size the pinch's slab (%.0f x %.0f) and so the recess's width; a knob over Ø%.1f takes the key's room at the recess's screws, and a thicker slab takes from its %.1f to the camera" % (*PINCH6, CLAMP_KNOB[0] + 2 * (knob_n - KEY2 / 2 - R4_SPARE), _box_sep(slab, cam)),
                              "clamp: on which side of the 3/8 inch thread the two 1/4 inch threads lie, seen from the knob, and their depth. On the knob's side a head room leaves %+.2f of wall to a tie's nut pocket (%.1f asked) and the ties must turn; under %.1f deep the screws need another length" % (alt, WALL_MIN6, QUARTER6[2] - floor),
                              "clamp: the bed between the jaws: how far under the jaws' seat, and whether it ends square at both ends; and whether anything but the knob stands past the knob's side. They decide whether a stop screw in the carrier meets the clamp (TLT-23) and whether the key reaches the recess's screws",
                              "bracket: the upright leg's length and width, its thickness in and out of the jaws, and any threaded hole within %.0f of its free end. They set the height's range, the stops, and the pinch's %.2f to the leg" % (rise, _box_sep(slab, br)),
                              "bracket: whether the camera's screw can move along the lens in the leg under the camera, and how far. It is the only way to +-%.0f along the lens with this bracket" % BAL_LENS6,
                              "camera on the bracket: from its tripod thread to its back, and from the bracket's upright leg to its near side. They set the pinch's line against the camera"), 1):
        print("    %d. %s" % (i, step))
    print("RESULT: %d FAIL%s; zero margin: %s; against the ASSUMED bracket and camera, for the owner: %d not met: %s" % (len(fails), ": " + "; ".join(fails) if fails else "", "; ".join(zeros) or "none", len(held), "; ".join(held) or "none"))
    return 1 if fails else 0



# ---- S1-22: the four details form F174S's builder lacked (--details). Every number here is Claude's choice, a knob, inside F174S's outline; y in the form's frame (the fifth pass's y plus dy) ----
INSERT_OD6 = 4.6                                    # the standard insert's body (Ruthex RX-M3x5.7, fusion_params: hole 4.0, depth 6.7): walls beside a slot are counted from this, walls round its hole from 4.0
INSERT_STD6 = (5.7, 4.0, 6.7)                       # length, hole, hole depth
CSK6 = 6.3                                          # a countersunk M3's cut (build_tilt.py: 6.3)
LID6 = dict(open=43.0, seam=SEAM5, screw=(38.0, 10.0), length=6.0, hole=INSERT6[0] + 0.3, block=(35.0, 57.0), wedge=45.0)
#   the opening in the arm's back: a tombstone of this half width and top radius about the tilt axis; the lid stands the seam inside it all round, and above the sole's top.
#   screw: two M3 x 6 DIN 7991 at |x| (on the outer cylinder) and this far above the sole's top, radial to the pan axis, flush in the lid, in a short insert (INSERT6) in a boss whose face
#   is the lid's inside: the lid lies on its two bosses. block: the boss is a block from the fin's inner face to the side wall, from the sole's top up to this z, from the fifth pass's y (LID_BLOCK5) + dy back, its front on 45 degrees.
HOOK6 = dict(tongue=13.0, lip=15.0, lip_r=41.0, lip_y=(-2.8, -0.3), tongue_r=(37.9, 40.6), bead_r=42.5, bead_y=(-5.3, -4.6), slide=0.3, hold=0.6, fit=0.4, gap=0.2, gusset=9.0)
#   the hook at the crown. lip: a fixed ledge in the head, from lip_r out to the head's wall, over +-lip degrees, square to the axis at its rear and on 45 degrees to the wall at its front; lip_y and bead_y are
#   measured from the lid's inside at its upper edge. The lid's tongue (over +-tongue degrees, tongue_r) reaches under it and ends in a bead up to bead_r: flat between bead_y, then down on 45 degrees to the tongue's top,
#   parallel to the lip's 45 degrees and `slide` before it along y (S1-23: the square bead of S1-22 stood in that slope). The hook holds on the 45 degrees; `gap` is the least distance between hook and lip. A gusset of 45 degrees under the tongue, this wide.
SADDLE6 = dict(slot=(30.4, 4.0, 8.5, 2.5), boss_z=(36.0, 50.5), west=27.8, face=16.3, hole=8.0, thick=8.5, east=41.6, x=28.6, z=(37.0, 46.0), screw=16.0)
#   the strain relief: one slot for all six cables, its west edge x, width, depth in the boss and depth in the saddle (the cable group's two notches of 4.0 x 5.5 end to end), open to the rear until the saddle closes it.
#   The boss on the east side wall between boss_z, its rear face at STRAIN6[0], its front one face on 45 degrees from the wall: y >= face + (wall - x); the boss reaches west to `west`, so its own wall closes the slot's west side.
#   The saddle is `thick` along y, from x `x` to `east`, between z `z`: all of it behind the boss's rear face as seen through the port (S1-23, TLT-43 e: S1-22's blade stood west of the boss and showed). One M3 x `screw` DIN 912 into a standard insert in the boss's rear face.
RAIL_END6 = (40.6, 29.95)                           # the rails' thick end in F174S, both sides, full height: from the rail's outer face at this y on 45 degrees out to this |x|, then on 45 degrees to the fin's outer face at the plate
FOOT6 = dict(sock=1.6, seam=SEAM5, under=5.0, wedge=45.0, turn=81.0)   # the back corner of the foot: the concave fillet belongs to the arm and stands this deep in a recess in the sole's top; least sole left under the recess;
#   the recess's outer wall runs back at |x| toe + seam to radius `turn` (where the sole's edge rounding starts) and from there radially out through the rounding, so no horn of sole is left beside it (S1-23); least angle of a wall to the rim
CLIP6 = dict(ch=3.4, deep=3.4, nib=(0.5, 0.8), wall=WALL_MIN6, long=6.0, a_y=69.9, b_z=-21.0, span=30.0)
#   two printed C clips for the sensor's cable, mouth to the back, floor on the pulley's side: channel width and depth, a nib each side of the mouth (how far in, how long), walls, length along the cable.
#   A on the east fin's outer face at its top rear (its channel's floor at a_y); B on the east edge of the bridge's stem, its rear flush with the bridge's, its middle b_z from the axis. span: longest free cable between holds (a knob: the print shows)


def details():
    """S1-22 (TLT-31, TLT-37, TLT-43, TLT-44, TLT-45): the back lid, the strain relief, the foot's back corner and the sensor cable's clips in form F174S, with the fifth pass's details it takes over. Returns the exit code."""
    f, wd = FORMS6[CAB_FORM], HARNESS_WIRE_D["assumed"]
    fails, zeros = [], []

    def line(name, m, text, unit="mm"):
        tag = "    " if m is None else "ok  " if m >= -1e-9 else "FAIL"
        print("  %s %s: %s%s" % (tag, name, "" if m is None else "%+.2f mm; " % m if unit == "mm" else "%+.2f %s; " % (m, unit), text))
        if m is not None and m < -1e-9:
            fails.append(name)
        elif m is not None and abs(m) < 1e-9:
            zeros.append(name)

    top, half, rb, h = f["top"], f["half"], f["rb"], f["h"]
    inner, dy, rear = half - wall6(f), rear6(f) - PULLEY5[1], rear6(f)
    lid = lambda x: outline6(f, x, LID_T)[1]
    fin_in, fin_out = PLATE5_HALF + R3_PASS, PLATE5_HALF + R3_PASS + FIN5[1]
    lane_x, rail, rail_in, flange = (fin_out + inner) / 2, bay6(f)[2], bay6(f)[2] - RAIL_MIN, top + FLANGE5[1] - FOOT_TOP
    plate = (f["xi"] + wall6(f) + R1_TAIL + R1_MOTOR, f["xi"] + wall6(f) + R1_TAIL + R1_MOTOR + PLATE5[1] - PLATE5[0])
    fin_top = 88.0 - H + h
    print("the details of form %s (S1-22): every number is a knob of this task. Frame: x across, y from the pan axis to the back, z from the flange's face; dy %+.1f, dz %+.1f from the fifth pass" % (CAB_FORM, dy, h - H))

    # ---- 1. the back lid ----
    W, lw = LID6["open"], LID6["open"] - LID6["seam"]
    sx, sz = LID6["screw"][0], top + LID6["screw"][1]
    sn, cs = sx / f["back"], math.sqrt(1 - (sx / f["back"]) ** 2)       # the screw's axis, radial to the pan axis
    r_in = f["back"] - LID_T
    cyl_x = (half - rb) + rb * (half - rb) / (f["back"] - rb)          # where the rim's rounding leaves the back's cylinder
    print("1. the back lid (TLT-43 d, TLT-31, TLT-37): opening a tombstone of half width %.1f, top radius %.1f about the tilt axis (z %.1f); the lid %.1f thick, half width %.1f, from z %.1f up, seam %.1f all round, cut from the arm's outer solid so it carries the back's cylinder and the rim's rounding"
          % (W, W, h, LID_T, lw, top + LID6["seam"], LID6["seam"]))
    line("R3 the 120T out through the opening", W - PULLEY5_R - R3_PASS, "flanges r %.1f through a top radius of %.1f" % (PULLEY5_R, W))
    line("R4 the strain relief's key past the opening's edge", W - lane_x - KEY_HEX / 2 - R4_SPARE, "the key along y at x %.1f, %.2f across its corners, %.1f spare; the opening's edge at %.1f" % (lane_x, KEY_HEX, R4_SPARE, W))
    wedge = math.degrees(math.acos((W - (half - rb)) / rb))
    line("seam on the rim's rounding, no knife edge", wedge - LID6["wedge"], "the seam at |x| %.1f meets the rounding (r %.0f about |x| %.1f) at %.1f degrees to its surface (least %.0f)" % (W, rb, half - rb, wedge, LID6["wedge"]), "degrees")
    line("arm's rim beside the lid", half - W - FORM_T, "%.1f of arm between the opening and the flank (least FORM_T %.1f)" % (half - W, FORM_T))
    line("TLT-31 screws in the lid", 4 - 2, "two M3 x %.0f DIN 7991 at (+-%.1f, z %.1f), flush, radial to the pan axis; the hook holds the top" % (LID6["length"], sx, sz), "screws")
    hx = sx + CSK6 / 2 * cs
    line("countersink inside the lid's edge", lw - hx - WALL_MIN6, "the Ø%.1f cut reaches |x| %.2f; the lid's edge %.1f, a wall of %.1f" % (CSK6, hx, lw, WALL_MIN6))
    line("countersink on the cylinder, not on the rounding", cyl_x - hx, "the rounding starts at |x| %.2f" % cyl_x)
    line("countersink above the lid's lower edge", sz - CSK6 / 2 - (top + LID6["seam"]) - WALL_MIN6, "lower edge z %.1f" % (top + LID6["seam"]))
    grip = LID6["length"] - LID_T
    line("thread in the short insert", grip - ENGAGE_MIN6, "M3 x %.0f less the lid's %.1f: %.1f in an insert of %.1f (ASSUMED, INSERT6), least %.1f" % (LID6["length"], LID_T, grip, INSERT6[0], ENGAGE_MIN6))
    line("insert hole's depth beyond the screw's tip", LID6["hole"] - grip, "hole Ø%.1f, %.1f deep from the boss's face at r %.1f from the pan axis" % (INSERT6[1], LID6["hole"], r_in))
    bx = (r_in - LID6["hole"]) * sn - INSERT6[1] / 2 * cs               # the hole's innermost edge
    by = (r_in - LID6["hole"]) * cs - INSERT6[1] / 2 * sn               # and its foremost
    bz, b0 = LID6["block"][0], LID6["block"][1] + dy
    line("boss wall inside the insert hole", bx - fin_in - WALL_MIN6, "the hole's edge at |x| %.2f; the boss is one block with the fin, from |x| %.1f to the side wall" % (bx, fin_in))
    line("boss wall over the insert hole", bz - (sz + INSERT6[1] / 2) - WALL_MIN6, "the block from z %.1f to %.1f; its front on 45 degrees from y %.1f at the joint's flange (z %.1f) to y %.1f at its top, its rear the lid's inside" % (top, bz, b0, flange, b0 + bz - (flange)))
    line("boss wall before the insert hole", by - (b0 + bz - (flange)) - WALL_MIN6, "the hole's foremost edge at y %.2f" % by)
    jy = max(y for _, y in JOINT5)
    line("lid's insert clear of the rear joint insert", by - (jy + INSERT_STD6[1] / 2) - WALL_MIN6, "the joint's insert at (+-%.0f, y %.0f), Ø%.1f from below to z %.1f; the lid's hole starts at y %.2f, z %.1f" % (sx, jy, INSERT_STD6[1], top + 8.0, by, sz - INSERT6[1] / 2))
    line("R4 boss under the strain relief's key", STRAIN6[1] - KEY_HEX / 2 - R4_SPARE - bz, "the key at z %.1f" % STRAIN6[1])
    line("lid to the boss, the lid on", 0.0, "the bosses' faces are the lid's inside (r %.1f): the lid lies on them; every other addition stays 0.3 short of the lid, as build_tilt.py's inside()" % r_in)
    edge = (f["back"] - rb) + math.sqrt((rb - LID_T) ** 2 - (lw - (half - rb)) ** 2)   # the lid's inside at its upper edge, y: the rounding at the crown is r 10 about r (half - rb) from the tilt axis
    lip_y, bead_y = [edge + v for v in HOOK6["lip_y"]], [edge + v for v in HOOK6["bead_y"]]
    print("   the hook: lid's inside at its upper edge (r %.1f from the tilt axis) y %.2f. Lip in the head over +-%.0f degrees: r %.1f to the wall (r %.1f), y %.2f .. %.2f, 45 degrees to the wall before it. Tongue over +-%.0f degrees: r %.1f .. %.1f, bead to r %.1f flat at y %.2f .. %.2f, then down on 45 degrees to the tongue's top; gusset %.0f wide under it"
          % (lw, edge, HOOK6["lip"], HOOK6["lip_r"], inner, *lip_y, HOOK6["tongue"], *HOOK6["tongue_r"], HOOK6["bead_r"], *bead_y, HOOK6["gusset"]))
    line("R3 the 120T out past the lip", HOOK6["lip_r"] - PULLEY5_R - R3_PASS, "lip r %.1f, flanges r %.1f" % (HOOK6["lip_r"], PULLEY5_R))
    line("TLT-31 lip and tongue to the turning 120T", min(lip_y[0], bead_y[0]) - rear - CLR4, "the 120T's rear face at y %.1f; lip from y %.2f, bead from %.2f" % (rear, lip_y[0], bead_y[0]))
    line("lip short of the lid's inside", edge - lip_y[1] - 0.3, "0.3 as every addition")
    line("hook's hold on the 45 degrees", HOOK6["bead_r"] - HOOK6["lip_r"] - LID6["seam"] - HOOK6["hold"], "bead r %.1f behind lip r %.1f: to come out the lid must sink %.1f towards the axis; its lower edge can sink the seam's %.1f, which leaves %.1f (least %.1f); the two screws hold it up"
         % (HOOK6["bead_r"], HOOK6["lip_r"], HOOK6["bead_r"] - HOOK6["lip_r"], LID6["seam"], HOOK6["bead_r"] - HOOK6["lip_r"] - LID6["seam"], HOOK6["hold"]))
    line("tongue under the lip", HOOK6["lip_r"] - HOOK6["tongue_r"][1] - HOOK6["fit"], "fit %.1f (a knob: the fit print)" % HOOK6["fit"])
    line("bead's 45 degrees before the lip's", lip_y[0] - (bead_y[1] + HOOK6["bead_r"] - HOOK6["lip_r"]) - HOOK6["slide"], "%.1f along y between the two slopes (%.2f square to them): the screws draw the lid onto its bosses, not onto the lip" % (HOOK6["slide"], HOOK6["slide"] / math.sqrt(2)))
    line("bead's flat top", bead_y[1] - bead_y[0] - HOOK6["hold"], "%.1f long at r %.1f before the slope starts" % (bead_y[1] - bead_y[0], HOOK6["bead_r"]))
    line("bead to the head's wall", inner - HOOK6["bead_r"] - R3_PASS, "wall r %.1f" % inner)
    # S1-23: the hook in section, y from the lid's inside at its upper edge and r from the tilt axis. The built F174S showed S1-22's square bead in the 45 degrees before the lip (11.1 mm3)
    lip0, lip1, tt = *HOOK6["lip_y"], HOOK6["tongue_r"][1]
    prof = [(HOOK6["bead_y"][0], HOOK6["bead_r"]), (HOOK6["bead_y"][1], HOOK6["bead_r"]), (HOOK6["bead_y"][1] + HOOK6["bead_r"] - tt, tt), (0.0, tt)]
    hook = [(a[0] + (b[0] - a[0]) * i / 20, a[1] + (b[1] - a[1]) * i / 20) for a, b in zip(prof, prof[1:]) for i in range(21)]
    piv = ((f["back"] - rb) + math.sqrt(rb ** 2 - (lw - (half - rb)) ** 2) - edge, lw)   # the lid's upper outer edge at the crown: it swings shut about this line (along x)

    def lip_gap(y, r, a=0.0):
        """From a point of the lid's hook to the lip and the head's wall. The 45 degrees before the lip is taken as an endless cone: the safe side at its corner."""
        if abs(a) > HOOK6["lip"] or y > lip1:
            return inner - r
        return HOOK6["lip_r"] - r if y >= lip0 else min((HOOK6["lip_r"] + lip0 - y - r) / math.sqrt(2), inner - r)

    def leaned(y, r, a, th):
        """That point, at `a` degrees round the crown, with the lid leaning th degrees back about its upper edge."""
        x, dy, dz, c, s = r * math.sin(math.radians(a)), y - piv[0], r * math.cos(math.radians(a)) - piv[1], math.cos(math.radians(th)), math.sin(math.radians(th))
        z = piv[1] + dy * s + dz * c
        return piv[0] + dy * c - dz * s, math.hypot(x, z), math.degrees(math.atan2(x, z))

    shut = min(lip_gap(y, r) for y, r in hook)
    way = min((lip_gap(*leaned(y, r, a, th / 2)), th / 2) for th in range(31) for a in (0.0, HOOK6["tongue"] / 2, HOOK6["tongue"]) for y, r in hook)
    line("bead clear of the lip's 45 degrees, the lid shut", shut - HOOK6["gap"], "least distance from the bead and the tongue to the lip, its 45 degrees and the wall: %.2f (least %.1f, a knob for the fit print)" % (shut, HOOK6["gap"]))
    line("hook past the lip, the lid swung shut from 15 degrees", way[0] - HOOK6["gap"], "about its upper outer edge (y %.2f, r %.1f), every half degree, at 0, %.1f and %.0f degrees round the crown: least %.2f at %.1f degrees of lean" % (piv[0] + edge, piv[1], HOOK6["tongue"] / 2, HOOK6["tongue"], *way))
    swing =math.hypot((f["back"] - rb) + math.sqrt(rb ** 2 - (lw - (half - rb)) ** 2) - bead_y[0], 0.1)
    line("hooking in (information)", None, "the lid swings about its upper edge; the bead's tip, %.2f from that edge, drops %.1f + %.1f under the lip at %.1f degrees of lean; nothing stands behind the lid"
         % (swing, HOOK6["bead_r"] - HOOK6["lip_r"], R3_PASS, math.degrees(math.asin((HOOK6["bead_r"] - HOOK6["lip_r"] + R3_PASS) / swing))))
    line("TLT-37 the lid carries nothing", None, "two screws and a hook: the arm is counted open at the back; its stiffness in this form is not calculated here (see the spec)")
    line("print", None, "the arm lies on its face: the lip's 45 degrees and the boss's front print without support; the lid stands on its lower edge: the tongue's gusset and the bead (its slope on top) print without support")

    # ---- 2. the strain relief ----
    s0, sw, sd, nd = SADDLE6["slot"]
    z0, z1 = SADDLE6["boss_z"]
    ry, head_y = STRAIN6[0], STRAIN6[0] + SADDLE6["thick"]
    face = lambda x: SADDLE6["face"] + inner - x                        # the boss's front at x
    te = lambda y: min(RAIL_END6[1], max(rail, rail + y - RAIL_END6[0])) if y < plate[0] - (fin_out - RAIL_END6[1]) else RAIL_END6[1] + y - (plate[0] - (fin_out - RAIL_END6[1]))
    bx0 = SADDLE6["x"]
    sz_, bw = SADDLE6["z"], SADDLE6["west"]                             # the saddle's own z; the boss's west face
    sad_w = lambda y: bx0 if y <= ry + nd else min(bx0 + y - (ry + nd), RAIL_END6[1] + R3_PASS)   # the saddle's west side at y
    print("2. the strain relief (TLT-44): boss on the east side wall, x %.1f .. %.1f, z %.1f .. %.1f, rear face y %.1f, front y >= %.1f + (%.1f - x); slot x %.1f .. %.1f, %.1f deep in the boss (y %.1f .. %.1f) and %.1f in the saddle, closed to the west by the boss's own wall from x %.1f, open to the rear: the cables are laid in from the open back;"
          % (bw, inner, z0, z1, ry, SADDLE6["face"], inner, s0, s0 + sw, sd, ry - sd, ry, nd, bw))
    print("   saddle y %.1f .. %.1f, z %.1f .. %.1f, x %.1f .. %.1f, its west side on 45 degrees from y %.1f to x %.2f, no blade; M3 x %.0f DIN 912 at (x %.1f, z %.1f), head on y %.1f, standard insert in the boss's rear face"
          % (ry, head_y, *sz_, bx0, SADDLE6["east"], ry + nd, RAIL_END6[1] + R3_PASS, SADDLE6["screw"], lane_x, STRAIN6[1], head_y))
    line("the cable group's numbers kept", 0.0 if abs(head_y - (STRAIN6[0] + STRAIN6[2][1] + 3.0)) < 1e-9 and abs(sw * (sd + nd) - 2 * STRAIN6[2][0] * STRAIN6[2][1]) < 1e-9 else -1.0,
         "screw at x %.1f, z %.1f, head on y %.1f (--cables' R4 line holds); the slot %.1f x %.1f = %.0f mm2 is the two notches of %.1f x %.1f" % (lane_x, STRAIN6[1], head_y, sw, sd + nd, sw * (sd + nd), *STRAIN6[2]))
    line("wall between the slot and the insert", lane_x - INSERT_OD6 / 2 - (s0 + sw) - WALL_MIN6, "the insert's body Ø%.1f at x %.1f" % (INSERT_OD6, lane_x))
    line("boss over and under the insert", min(z1 - STRAIN6[1], STRAIN6[1] - z0, (sz_[1] - sz_[0]) / 2) - INSERT_OD6 / 2 - WALL_MIN6, "boss z %.1f .. %.1f, saddle z %.1f .. %.1f, round Ø%.1f at z %.1f" % (z0, z1, *sz_, INSERT_OD6, STRAIN6[1]))
    line("slot's floor in the boss", ry - sd - face(s0) - WALL_MIN6, "the boss's front at the slot's west edge is y %.1f, the slot's floor y %.1f" % (face(s0), ry - sd))
    tip = head_y - SADDLE6["screw"]
    line("screw in its insert", ry - tip - INSERT_STD6[0], "tip at y %.1f: the whole insert of %.1f (least thread %.1f)" % (tip, INSERT_STD6[0], ENGAGE_MIN6))
    line("insert hole beyond the screw's tip", tip - (ry - SADDLE6["hole"]), "hole %.1f deep, to y %.1f; the boss is solid to y %.1f there" % (SADDLE6["hole"], ry - SADDLE6["hole"], face(lane_x)))
    line("saddle's wall east of its screw", SADDLE6["east"] - lane_x - TIE_HOLE5 / 2 - WALL_MIN6, "hole Ø%.1f" % TIE_HOLE5)
    line("boss's wall west of the slot", s0 - bw - WALL_MIN6, "x %.1f .. %.1f, from the boss's front (y %.1f at its west edge) to its rear face" % (bw, s0, face(bw)))
    line("saddle's wall west of its notch", s0 - bx0 - WALL_MIN6, "x %.1f .. %.1f beside the notch of %.1f" % (bx0, s0, nd))
    line("boss's west wall to the rail", bw - rail - R3_PASS, "the rail's outer face at |x| %.2f before its thick end (from y %.1f); nothing passes between them" % (rail, RAIL_END6[0]))
    line("slot's mouth for a cable", sw - CABLE_X6 * wd["motor"], "%.1f wide, open to the rear over the boss's whole height; the thickest cable is %.2f (four wires of %.2f)" % (sw, CABLE_X6 * wd["motor"], wd["motor"]))
    ys = [ry + nd + i * 0.05 for i in range(int((head_y - ry - nd) / 0.05) + 1)]
    gap = min(math.hypot(sad_w(y) - te(v), y - v) for y in ys for v in ys)   # both outlines sampled every 0.05
    line("R3 saddle beside the rail's thick end", gap - R3_PASS, "the thick end: |x| %.2f at y %.1f, on 45 degrees to %.2f at y %.2f, on 45 degrees again from y %.2f to the fin's %.1f at the plate; least distance %.2f" % (rail, RAIL_END6[0], RAIL_END6[1], RAIL_END6[0] + RAIL_END6[1] - rail, plate[0] - (fin_out - RAIL_END6[1]), fin_out, gap))
    py = plate[0] - INSERT_STD6[2]
    line("thick end round the plate's inserts", min(te(py) - PLATE5_SCREW[0] - INSERT_STD6[1] / 2, PLATE5_SCREW[0] - INSERT_STD6[1] / 2 - (rail_in)) - WALL_MIN6,
         "the plate's four inserts at |x| %.0f, holes Ø%.1f from y %.1f forward to %.1f; the rail %.2f .. %.2f, its thick end %.2f there" % (PLATE5_SCREW[0], INSERT_STD6[1], plate[0], py, rail_in, rail, te(py)))
    lane = inner - fin_out
    line("R3 saddle in through the lane beside the plate", (lane - (sz_[1] - sz_[0])) / 2 - R3_PASS, "turned a quarter: its %.1f across the lane of %.1f between fin and side wall" % (sz_[1] - sz_[0], lane))
    diag = math.hypot(SADDLE6["east"] - bx0, sz_[1] - sz_[0])
    line("R3 saddle turned upright in the bay", (inner - rail - diag) / 2 - R3_PASS, "before the thick end and above the boss: its section %.1f x %.1f, %.2f across corners, in the bay's %.2f; then back and down onto the cables" % (SADDLE6["east"] - bx0, sz_[1] - sz_[0], diag, inner - rail))
    line("boss clear of the joint's flange and inserts", z0 - (flange) - R3_PASS, "the flange to z %.1f, the joint's inserts to z %.1f" % (flange, top + 8.0))
    # S1-23 (TLT-43 e): the saddle is a printed body; the built F174S showed it through the port. Every line of sight from outside passes the port's rim in the arm's outer face
    eye = [(x, z) for x in PORT6[0] for z in PORT6[1]]
    hr = TIE_SCREW5[0] / 2
    spots = [(sad_w(y), y, z) for y in (ry, ry + nd, ry + nd + RAIL_END6[1] + R3_PASS - bx0, head_y) for z in sz_] + [(SADDLE6["east"], y, z) for y in (ry, head_y) for z in sz_]
    spots += [(lane_x + dx, head_y + TIE_SCREW5[1], STRAIN6[1] + dz) for dx, dz in ((hr, 0), (-hr, 0), (0, hr), (0, -hr))]

    def hidden(p):
        """How far inside the boss's rear face (y ry, x bw .. the side wall, z z0 .. z1) every line of sight from the port's rim to p crosses; negative: p is seen."""
        t = 1.0 if p[1] <= ry else (ry - f["xi"]) / (p[1] - f["xi"])
        return min(min(ex + (p[0] - ex) * t - bw, ez + (p[2] - ez) * t - z0, z1 - ez - (p[2] - ez) * t) for ex, ez in eye)

    seen = min((hidden(p), p) for p in spots)
    line("TLT-43 e saddle and its screw's head hidden behind the boss from the port", seen[0], "lines of sight from the port's rim in the arm's face (x %.1f .. %.1f, z %.1f .. %.1f, y %.1f) to the saddle's corners and the head: each crosses the boss's rear face (x %.1f .. %.1f, z %.1f .. %.1f) or the point shows; worst (%.1f, %.1f, %.1f). The cables count as filling the slot"
         % (*PORT6[0], *PORT6[1], f["xi"], bw, inner, z0, z1, *seen[1]))
    line("how hard the saddle squeezes (information)", None, "24 wires of %.1f and %.1f lie loose in about %.0f mm2 and get %.0f: the print shows; the knob is the slot's depth in the saddle (%.1f)"
         % (wd["motor"], wd["sensor"], sum(HARNESS_WIRES * 3 * wd[k] ** 2 for k in wd), sw * (sd + nd), nd))
    line("print", None, "the boss prints with the arm, its front one plane on 45 degrees, its west wall with it; the slot opens upward on the bed; the saddle prints on its upper or lower face")

    # ---- 3. the back corner of the foot ----
    fil, sr = f["fil"], f["sr"]
    toe = half + fil
    print("3. the back corner of the foot (TLT-43): one outer solid, (sole + arm + the concave fillet r %.0f between them) inside the cylinder r %.0f; no block is left at the corner" % (fil, f["back"]))
    print("   one rounding along the whole edge on r %.0f: r %.0f on the arm's rim down to z %.1f, falling evenly along the fillet's arc (%.2f long) to r %.0f at the toe (|x| %.1f, z %.1f), r %.0f on along the sole's upper edge; under the arm the back is one cylinder from the sole's underside to the head"
          % (f["back"], rb, top + fil, fil * math.pi / 2, sr, toe, top, sr))
    line("the form's numbers kept", 0.0 if (rb, fil, sr, half, f["back"]) == (10, 15, 6, 47, 87) else -1.0, "rb %.0f, fil %.0f, sr %.0f, half %.0f, back %.0f: F174S as the owner chose it; the outline is not touched" % (rb, fil, sr, half, f["back"]))
    line("rounding's change along the fillet", 0.25 - (rb - sr) / (fil * math.pi / 2), "%.2f mm of radius per mm of edge (at most 0.25: a knob, so it reads as one edge)" % ((rb - sr) / (fil * math.pi / 2)), "mm/mm")
    line("no feather at the fillet's toe", FOOT6["sock"] - WALL_MIN6, "the fillet is the arm's: it stands %.1f deep in a recess in the sole's top over %.1f < |x| <= %.1f, from the face to the back, so its toe ends %.1f thick; seam %.1f on the recess's wall at |x| %.1f, which turns at r %.1f (y %.2f) and runs out radially"
         % (FOOT6["sock"], half, toe, FOOT6["sock"], FOOT6["seam"], toe + FOOT6["seam"], FOOT6["turn"], math.sqrt(FOOT6["turn"] ** 2 - (toe + FOOT6["seam"]) ** 2)))
    line("sole under the recess", top - FOOT6["sock"] - JOINT4_HEAD - FOOT6["under"], "recess floor z %.1f; nothing is cut under it but, at most, a joint screw's counterbore height %.1f: %.1f left (least %.1f)" % (top - FOOT6["sock"], JOINT4_HEAD, top - FOOT6["sock"] - JOINT4_HEAD, FOOT6["under"]))
    rr = f["sole"] - sr
    line("recess runs out in the sole's rounded edge", f["sole"] - (rr + math.sqrt(sr ** 2 - (sr - FOOT6["sock"]) ** 2)), "the sole's edge rounding (r %.0f) is below the recess's floor from r %.2f out: the recess opens into it, no wall is left standing at the back" % (sr, rr + math.sqrt(sr ** 2 - (sr - FOOT6["sock"]) ** 2)))
    # S1-23: where the recess's outer wall crosses the sole's rounded edge the sole between them is a horn; its angle in plan is the wall's to the rim's tangent (the built F174S: 0.06 mm at |x| 62.4)
    wx = toe + FOOT6["seam"]
    cross = 90.0 if FOOT6.get("turn") is not None and FOOT6["turn"] <= rr + 1e-9 else math.degrees(math.acos(wx / rr))
    line("no horn where the recess's wall crosses the sole's rounded edge", cross - FOOT6["wedge"], "the wall %s crosses the rounding (from r %.1f out) at %.1f degrees to the rim's tangent (least %.0f, as the lid's seam)"
         % ("turns at r %.1f and runs out radially from the pan axis: it" % FOOT6["turn"] if FOOT6.get("turn") is not None else "runs straight back at |x| %.1f: it" % wx, rr, cross, FOOT6["wedge"]), "degrees")
    line("how to build it (information)", None, "build the one solid, round the edge chain, then split: at z %.1f under the arm (|x| <= %.1f), at z %.1f for %.1f < |x| <= %.1f and, behind r %.1f, as far out as the radial wall (the arm's toe follows it, the seam inside). If the tool refuses the varying radius the builder stops and reports: a constant radius is the owner's choice" % (top, half, top - FOOT6["sock"], half, toe + FOOT6["seam"], FOOT6["turn"]))

    # ---- 4. the clips for the sensor's cable ----
    cw, cd, (nib, nl), cwall, cl = CLIP6["ch"], CLIP6["deep"], CLIP6["nib"], CLIP6["wall"], CLIP6["long"]
    cable = CABLE_X6 * wd["sensor"]
    a_x, a_y, a_z = fin_out + cw / 2, CLIP6["a_y"] + cd / 2, (fin_top - cl, fin_top)
    a_rear, a_out = CLIP6["a_y"] + cd + nl, fin_out + cw + cwall
    b_rear = BRIDGE5[1] + dy
    b_x0 = BRIDGE_STEM5[0]
    b_x, b_y, b_z = b_x0 + cwall + cw / 2, b_rear - nl - cd / 2, (h + CLIP6["b_z"] - cl / 2, h + CLIP6["b_z"] + cl / 2)
    print("4. the clips for the sensor's cable (TLT-44, TLT-45): channel %.1f wide, %.1f deep, a nib of %.1f x %.1f each side of the mouth (mouth %.1f), walls %.1f, %.1f long; the cable is %.2f across (four wires of %.2f)" % (cw, cd, nib, nl, cw - 2 * nib, cwall, cl, cable, wd["sensor"]))
    print("   A on the east fin's outer face: channel x %.1f .. %.1f between the fin and a wall to x %.1f, floor y %.1f .. %.1f, walls to y %.1f, z %.1f .. %.1f; a gusset of 45 degrees before the floor (y %.1f .. %.1f); cable's centre (%.1f, %.2f)"
          % (fin_out, fin_out + cw, a_out, CLIP6["a_y"] - cwall, CLIP6["a_y"], a_rear, *a_z, CLIP6["a_y"] - cwall - (a_out - fin_out), CLIP6["a_y"] - cwall, a_x, a_y))
    print("   B on the bridge's stem, east edge: block x %.1f .. %.1f with its own inner wall, channel x %.1f .. %.1f, floor y %.2f .. %.2f, walls to the bridge's rear face y %.2f, z %.1f .. %.1f; cable's centre (%.2f, %.2f). The fins stand to z %.1f with no notch: the cable crosses above the east fin"
          % (b_x0, b_x + cw / 2 + cwall, b_x - cw / 2, b_x + cw / 2, b_rear - nl - cd - cwall, b_rear - nl - cd, b_rear, *b_z, b_x, b_y, fin_top))
    line("cable in the channel", min(cw, cd) - cable, "loose in the channel")
    line("nibs hold the cable, a wire passes the mouth", min(cable - (cw - 2 * nib), cw - 2 * nib - wd["sensor"]), "mouth %.1f: the wires go in one by one" % (cw - 2 * nib))
    line("TLT-31 clip A to the turning 120T", math.hypot(fin_out, h - a_z[1]) - PULLEY5_R - CLR4, "its nearest corner (x %.1f, z %.1f) is %.2f from the tilt axis; flanges r %.1f" % (fin_out, a_z[1], math.hypot(fin_out, h - a_z[1]), PULLEY5_R))
    line("R3 the 120T out over clip A", h - math.sqrt(PULLEY5_R ** 2 - fin_out ** 2) - a_z[1] - R3_PASS, "the flange's lowest point at |x| %.1f is z %.2f" % (fin_out, h - math.sqrt(PULLEY5_R ** 2 - fin_out ** 2)))
    line("belt inside the fin at clip A", fin_in - hull6(f, a_z[1]), "the belt with R3 round it is %.2f wide (half) at z %.1f; the fin's inner face %.1f" % (hull6(f, a_z[1]), a_z[1], fin_in))
    line("clip A short of the lid", lid(a_out) - 0.3 - a_rear, "its outer rear corner (x %.1f, y %.1f); the lid's inside there y %.2f, 0.3 as every addition" % (a_out, a_rear, lid(a_out)))
    line("R4 clip A and its gusset over the strain relief's key", a_z[0] - (STRAIN6[1] + KEY_HEX / 2 + R4_SPARE), "the key at z %.1f" % STRAIN6[1])
    chord = [[u + (v - u) * i / 100 for u, v in zip((b_x, b_y, b_z[0]), (a_x, a_y, a_z[1]))] for i in range(101)]
    front = min(y for x, y, z in chord if math.hypot(x, h - z) < PULLEY5_R + CLR4) - cable / 2
    line("TLT-31 clip B and the cable behind the turning 120T", min(b_rear - nl - cd - cwall, front) - rear - CLR4, "rear face y %.1f; B's floor from y %.2f; the cable's front, straight from B to A, is at y %.2f where it leaves the 120T's radius + %.1f" % (rear, b_rear - nl - cd - cwall, front, CLR4))
    line("clip B short of the lid", lid(b_x + cw / 2 + cwall) - 0.3 - b_rear, "as the bridge's rear face")
    line("clip B under the board's way in", h - SENSOR_BOARD[1] / 2 - b_z[1] - R3_PASS, "the board slides in from the east at z >= %.2f" % (h - SENSOR_BOARD[1] / 2))
    line("clip B on the stem", min(b_z[0] - (h + BRIDGE_STEM5[1]), h - H + 110.0 - b_z[1]), "the stem's east edge from z %.1f to %.1f" % (h + BRIDGE_STEM5[1], h - H + 110.0))
    plug = (SENS_PLUG_END_X + (BEND_X + 1) * wd["sensor"], rear + HDR_YMID5, h + HDR5_Z)
    spans = (math.dist(plug, (b_x, b_y, b_z[1])), math.dist((b_x, b_y, b_z[0]), (a_x, a_y, a_z[1])))
    line("free cable between holds", CLIP6["span"] - max(spans), "plug's bend to B %.1f, B to A %.1f (straight; at most %.0f, a knob); below A the cable runs down outside the fin into the bay and the strain relief" % (*spans, CLIP6["span"]))
    line("print", None, "A prints with the arm (lying on its face: floor down, the gusset carries it); B prints with the bridge on its rear face: the walls stand on the bed, the floor bridges %.1f" % cw)

    # ---- what F174S takes over from the fifth pass ----
    print("taken over unchanged from the fifth pass, y + %.1f and z + %.1f (x as it is; the builder moves them by this rule and needs no other number):" % (dy, h - H))
    for t in ("rails: RAIL5 with the cable group's R3 lane, |x| %.2f .. %.2f, from the front wall to the plate (y %.1f); thick end: NOT the fifth pass's (RAIL5_END met the strain relief): RAIL_END6 above, both sides" % (rail_in, rail, plate[0]),
              "fins: FIN5 with R3, |x| %.1f .. %.1f, from the plate (y %.1f) to 0.3 short of the lid, top z %.1f; the fifth pass's wire notch is not cut (clip A)" % (fin_in, fin_out, plate[0], fin_top),
              "motor's plate: PLATE5, PLATE5_Z, PLATE5_DIP, PLATE5_SCREW, its slots: y %.1f .. %.1f; the jack in place of the cam is --drive's" % plate,
              "sensor's bridge: BRIDGE5 (y %.2f .. %.2f), BRIDGE5_FEET, POST5_D, its collars, BRIDGE_PLATE5; the stem's lower edge and the notch are --drive's and --sensor's" % (BRIDGE5[0] + dy, BRIDGE5[1] + dy),
              "joint: JOINT5's eight screws and PINS5 keep x and y (the sole does not move); FLANGE5 to z %.1f, insert holes from z %.1f up" % (flange, top),
              "lid: LID_T, SEAM5 and HOOK5_BREAK only; LID_W5, LID_BOSS, LID_BLOCK5, LID_INSERT5 and HOOK5 are replaced by item 1",
              "not taken over: the cam (CAM5_*), TIE_POST5 (the saddle holds the cables), the sole's pocket (POCKET5), PORT5 / RISE5 / CHANNEL5 (--cables), KEY_RELIEF5 (--drive's R4 lines)"):
        print("  - " + t)
    print("RESULT: %d FAIL%s; zero margin: %s" % (len(fails), ": " + "; ".join(fails) if fails else "", "; ".join(zeros) or "none"))
    return 1 if fails else 0


if __name__ == "__main__" and "--form4" in sys.argv:
    print("FOURTH PASS, form E: arm's face %.1f mm from the pan axis, wall %.0f, half width %.0f; disc Ø%.0f x %.0f, %.1f off the face; stack %.1f; motor %.0f mm" % (FORM_XI, FORM_T, FORM_HALF, DISC_D, DISC_T, DISC_GAP, STACK, MOTOR_LEN))
    print("along the tilt axis, world y: front wall %.1f .. %.1f, belt's room %.1f .. %.1f (belt at %.2f), partition %.2f .. %.2f, motor %.2f .. %.2f; the closed cell starts at %.2f" % (*FRONT_WALL, *BELT_ROOM, BELT_Y, *PARTITION, *MOTOR_Y, CELL_FRONT))
    for name, m, text in form4():
        print("  %s %s: %s%s" % ("    " if m is None else "ok  " if m >= 0 else "FAIL", name, "" if m is None else "%+.2f mm; " % m, text))
    for share in (1.0, 0.7, 0.53, 0.35):
        p, lo, hi = heat(share)
        print("  heat (B6) at %3.0f %% of %.1f A: %.1f W, the room's wall %.0f to %.0f K over the air; holds %.2f / %.2f N·m at 7.5:1 / 6.5:1 (asked: %.1f)" % (100 * share, HEAT[0], p, lo, hi, *(MOTOR_HOLD * share * t / 16 * EFFICIENCY for t, _ in SETUPS.values()), UNBALANCE))
elif __name__ == "__main__" and "--form5" in sys.argv:
    print("FIFTH PASS, the back opens: form E as the fourth pass (face %.1f, wall %.0f, half width %.0f); lid r %.1f .. %.1f; disc Ø%.0f x %.1f, stack %.1f" % (FORM_XI, FORM_T, FORM_HALF, R_BASE - LID_T, R_BASE, DISC_D, DISC_T5, STACK5))
    for name, m, text in form5():
        print("  %s %s: %s%s" % ("    " if m is None else "ok  " if m >= 0 else "FAIL", name, "" if m is None else "%+.2f mm; " % m, text))
    print("order, every part in sight from the side it enters:")
    for i, step in enumerate(ORDER5, 1):
        print("  %2d. %s" % (i, step))
    for v in LID_SCREWS:
        print("screws out with the head on the pan, lid %s: " % v + "; ".join("%s %d (%s)" % (k, n, why) for k, (n, why) in screws5(v).items()))
    for share in (1.0, 0.64, 0.53, 0.5, 0.35):
        p, lo, hi, case = heat5(share)
        print("  heat (B5, an estimate) at %3.0f %% of %.1f A: %.2f W; the wall round the motor's room %.0f to %.0f K over the air, the case %.0f K over the wall; holds %.2f / %.2f N·m at 7.5:1 / 6.5:1 (asked: %.1f)"
              % (100 * share, HEAT[0], p, lo, hi, case, *(MOTOR_HOLD * share * t / 16 * EFFICIENCY for t, _ in SETUPS.values()), UNBALANCE))
elif __name__ == "__main__" and "--form6" in sys.argv:
    print("SIXTH PASS, room before form: R1 motor %.0f with %.0f behind its tail, R2 %.0f round a pair of %.0f x %.0f x %.0f, R3 %.0f passing and %.0f over a flange; the chain needs %.1f from the arm's face to its back"
          % (R1_MOTOR, R1_TAIL, R2_ROUND, *PAIR, R3_PASS, R3_BELT, max(d for _, _, d in chain6()) + LID_T))
    for k, f in FORMS6.items():
        rows = form6(k)
        print("%s, %s: sole Ø%.0f, face %+.1f, back %s, half width and head r %.1f, axis %.1f, sole's top %.1f" % (k, f["name"], 2 * f["sole"], f["xi"], "flat at %.1f, corners r %.0f" % (f["back"], f["rc"]) if f["rc"] else "on r %.1f" % f["back"], f["half"], f["h"], f["top"]))
        for name, m, text in rows:
            print("  %s %s: %s%s" % ("    " if m is None else "ok  " if m >= 0 else "FAIL", name, "" if m is None else "%+.2f mm; " % m, text))
        print("       printed outline %.0f x %.0f x %.0f mm (along the lens, along the tilt axis, high); outer volume about %.0f cm3, %.0f %% of E's" % (*f["box"], f["vol"], 100 * f["vol"] / FORMS6["E"]["vol"]))
        if k in ALT6:       # the other side of the pull, not drawn
            why, change = ALT6[k]
            print("  the other way, %s:" % why)
            for name, m, text in form6(k, dict(f, **change)):
                if name.startswith(("R1 depth, 120T", "R5 camera", "pan bore", "ledge")):
                    print("    %s %s: %s%s" % ("    " if m is None else "ok  " if m >= 0 else "FAIL", name, "" if m is None else "%+.2f mm; " % m, text))
    fh = FORMS6[CAB_FORM]
    print("heat in %s (an estimate, no vents; ASSUMED as --form5's heat5): the outer wall round the motor's room, %.1f high, is %.4f m2 (the fifth pass: %.4f); the case of a %.0f mm motor %.4f m2"
          % (CAB_FORM, bay6(fh)[1] - fh["top"], heat6(fh, 1.0)[4], HEAT[0] ** 2 * HEAT[1] / (5 * heat5(1.0)[2]), R1_MOTOR, heat6(fh, 1.0)[5]))
    for share in (1.0, 0.85, 0.57, 0.5, 0.35):
        p, lo, hi, case = heat6(fh, share)[:4]
        print("  heat at %3.0f %% of %.1f A: %.2f W; the wall round the motor's room %.0f to %.0f K over the air, the case %.0f K over the wall; holds %.2f / %.2f N·m at %s (asked: %.1f)"
              % (100 * share, HEAT[0], p, lo, hi, case, *(MOTOR_HOLD * share * t / 16 * EFFICIENCY for t, _ in SETUPS.values()), " / ".join(SETUPS), UNBALANCE))
    bad = [name for name, m, _ in form6(CAB_FORM) if m is not None and m < 0]       # the exit code is the chosen form's: the others are drawn for comparison
    print("RESULT for %s: %d FAIL%s" % (CAB_FORM, len(bad), ": " + "; ".join(bad) if bad else ""))
    sys.exit(1 if bad else 0)
elif __name__ == "__main__" and "--harness" in sys.argv:
    sys.exit(harness())
elif __name__ == "__main__" and "--board" in sys.argv:
    sys.exit(board())
elif __name__ == "__main__" and "--cables" in sys.argv:
    sys.exit(cables())
elif __name__ == "__main__" and "--sensor" in sys.argv:
    sys.exit(sensor())
elif __name__ == "__main__" and "--drive" in sys.argv:
    sys.exit(drive())
elif __name__ == "__main__" and "--mount" in sys.argv:
    sys.exit(mount())
elif __name__ == "__main__" and "--details" in sys.argv:
    sys.exit(details())
elif __name__ == "__main__":
    f = figures()
    for name in SETUPS:
        c, mesh, factor = f[name]
        print(f"{name}: {SETUPS[name][0]}T, belt {SETUPS[name][1]} mm, centres {c:.2f} mm, {mesh:.2f} teeth in mesh, holds 1.5 N·m with a factor of {factor:.2f}")
    print("motor slot, axis below the tilt axis: %.2f to %.2f mm; motor's underside %.2f mm above the flange, the sole's pocket at %.1f" % (*f["slot"], f["motor_bottom"], SOLE_BOX_TOP))
    print("arm's back to the camera's side: %.1f mm; width with a camera of 125 / 150 mm: %.1f / %.1f mm" % (ARM_BACK - CAMERA_Y, *f["width"]))
    print("camera's centre off the pan axis, 125 / 150 mm wide: %.1f / %.1f mm (TLT-07: %.0f / %.0f), bracket as ASSUMED" % (*f["com_off_pan"], *COM_MAX))
    print("arm's back corners %.1f mm from the pan axis (TLT-07: %.0f)" % (f["corner_r"], ARM_R_MAX))
    for name, j in box_j().items():
        print("box %s: torsion constant %.0f mm4 (TLT-37: %.0f)" % (name, j, J_MIN))
    print("box closed over %.1f %% of the %.0f mm between the sole and the bearings, every opening counted that is not closed by material printed with the box (TLT-37: %.0f %%); %.1f %% without the screws' slots and key notches" % (100 * closed()[1], BEARING_SEAT_Z - BOX_Z[0], 100 * CLOSED_MIN, 100 * closed()[0]))
    for o in OPENINGS:
        print("  opening: %s, z %.1f to %.1f, %.1f wide; closed by: %s" % o[:5])
    print("mount's cable clamp to the port side of a camera of 125 / 150 mm: %.0f / %.0f mm (TLT-36: %.0f)" % (*f["clamp_port"], PORT_MAX))
    print("sole: %.1f mm above the boss under the camera (least %.0f), %.1f over the cable channel (least %.0f), %.1f under the motor (least %.0f); clamp plate's flange %.1f (least %.0f)" % (FOOT_TOP - SOLE_UNDER, FOOT_PLATE_MIN, FOOT_TOP - CHANNEL[1], CHANNEL_ROOF_MIN, SOLE_BOX_TOP - SOLE_UNDER, SOLE_BOX_MIN, PLATE_FLANGE, FLANGE_MIN))
    for name, (w, c) in (("+90", loops(True)), ("-90", loops(False))):
        print("loops at %s: 16 wires %.0f mm, camera's cables %.0f mm" % (name, length(w), length(c)))
    print("full +-90 degrees for a swing radius up to %.1f mm; the foot under the camera at most %.1f mm high" % (f["swing_full"], FOOT_TOP))
    print("head, underside of the base to the tilt axis: %.1f mm" % (BASE_H + RIM_TO_FLANGE + H))
