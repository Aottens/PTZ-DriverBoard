"""The layout of base and pan stage on Ø174 (S1-07, corrected in S1-10): every number a build reads, in one place.

Plain constants, no imports: `pan_geom.py` checks them against PAN-31..37 and S1-09's Fusion build reads them.
Why each is what it is: specs/modules/pan.md, "The layout on Ø174". Sizes a test print can move (fits, hole
diameters, wall and floor) stay in the PARAMS of build_base.py and build_pan.py.

Coordinates: origin on the pan axis, x east, y north, the pan motor south. Heights of the stage are above the
shell's rim; heights in the base are above the floor's top face. Angles in degrees from east, counter-clockwise.
"""

# --- Base shell ---
BASE_OD = 174.0
INTERIOR_H = 39.0                 # floor to rim: a 40 mm motor with its face 3 mm inside the deck and 2 mm under its tail
BOARD_TURNED = True               # half a turn from where it lay: the motor plugs' edge faces the pan motor
BOARD_AXIS = (0.0, 13.25)         # the board's own point (board_data.json) under the pan axis: the middle of its low strip
RIM_R = 80.5                      # six bosses of boss_d, full height, 3.5 mm inside the wall
RIM_ANGLES = [53, 127, -33, -147, -62, -118]   # mirror about y only: the deck fits one way round
RIM_SCREW = (50.0, 3.0)           # M3 x 50 from under the floor into an insert in the deck; counterbore for its head
RECESS = {"east": ("A201", -15.0, 15.0), "west": ("A202", -23.5, 10.0)}   # connector, and the recess's inner sides in y from its centre
VENT_W = 3.5
VENT_Z = [(4.0, 15.0), (21.0, 15.0)]          # above the floor: start, height
VENTS = {"intake": [-2.5, -7.5, -12.5, -17.5, -22.5, -27.5], "exhaust": [-164.5, -159.5, -154.5, -140.5, -135.5, -130.5]}
GX12_ANGLE, SMA_ANGLE, PORT_Z = -173.0, 140.0, 20.0
GX12_NUT_D, GX12_INSIDE, SMA_NUT_D = 17.0, 15.0, 9.0
FAN = (30.0, 10.0)                # square, thick; it blows west along the driver row
FAN_X, FAN_LIFT = 59.0, 4.0       # centre of its thickness; its north side stands against the east recess's wall
FEET_R, FEET_ANGLES = 62.0, [45, 135, -45, -135]   # four stick-on feet, as built
TIE = (4.0, 1.6, 5.0, 8.0, 2.4)   # a cable arch under the deck: drop, bar, length along the wires, width across them, width of each foot. Its footprint: pan_geom.arch_rect
WIRES = {                          # wires in the bundle, the centre line it follows from the bore's mouth, where it is tied
    "north": (12, [(0.0, 0.0), (0.0, 44.0)], [(0.0, 36.5)]),
    "south": (12, [(0.0, 0.0), (-49.6, 0.0), (-49.6, -28.0), (30.0, -28.0)], [(-33.0, 0.0), (-49.6, -26.0)]),
}

# --- Heights above the rim ---
DECK = (0.0, 11.0)                # 11 mm, so its top face is one plane with the lip and it prints top face down (S1-10)
BEARING_L = (2.0, 9.0)            # 2 mm up in the deck, so the cap under it clears the driver's heat sinks
LIP = (9.0, 11.0)                 # over the lower bearing's outer ring: the deck's own top 2 mm, no boss
LIP_BORE_R = 20.5
CAP = (-2.6, 1.4)                 # and a lip of 0.6 mm on it, onto the inner ring
CAP_D = 39.0
SHAFT_END = 3.0
SPACER = (9.0, 12.5)
PULLEY = (12.5, 21.5)             # a plain toothed disc, belt plane at 16; the belt's hull is 12.65..19.35
DISC = (21.5, 24.7)               # the stop disc; its tooth overlaps the block by 1.7 mm
STOP_BLOCK_Z = 23.0
STOP_BLOCK_R = 37.5               # the block's inner face: PAN-32's 1.5 mm outside the disc's rim
HUB_TOP = 28.0
PLATE = (26.2, 35.2)
BEARING_U = (28.2, 35.2)
BOSS = (35.2, 36.7)
TEETH = (36.7, 45.1)              # the shaft's own ring for the sensor belt
S_TEETH = (37.3, 43.6)            # the sensor pulley's teeth, on a flange of 0.6 mm
FLANGE = (45.1, 53.9)
IDLER = (11.75, 20.25)            # two F623 with a 0.5 mm shim
IDLER_POCKET = (7.25, 7.75)       # in the deck's top round each idler: radius (flange + 1.5) and floor; where its wall to the 16T's slot would be under 1.6 mm it is cut away
IDLER_SKIN = 0.2                  # closes the bolt hole at the pocket floor, so the floor prints as one bridge; drilled out with 3.6 mm
IDLER_FOOT = (14.2, 7.85, 10.25)  # the lower spacer's foot, which the pocket's wall locates: diameter, underside, top
ARM = (26.2, 35.2)                # the sensor carriage's arm, in a notch of the frame's plate
SEAT = (45.1, 50.2)               # the sensor board's seat; a bar of 2 mm and screw heads of 1.7 mm on it
COVER = (11.5, 54.4, 56.0)         # lower edge, under the lid, top
MOTOR_FACE = 3.0                  # the motor's face, under its slide plate
SLIDE_Z = (3.0, 6.0)              # the slide plate, in a pocket in the deck's underside; 3 mm of deck is left over it

# --- Plan: drive ---
MOTOR_SQ, MOTOR_L = 42.3, 40.0    # ASSUMED until the owner measures his motor (PAN-31)
MOTOR_LEADS = ("east", 6.5, 10.0, 16.0)   # the lead housing on one side face at the tail: side, how far it stands out, its length along the body (17HE15-1504S drawing of 6.7.2022), its width (ASSUMED). S1-12, K2
LEAD_ROOM = (28.7, 2.0)           # the floor has no ribs east of the motor up to this x, over the housing's width and travel and this much beyond each end
BELT_C = 55.7                    # belt centres with the slide in the middle of its marks
TRAVEL_OUT, TRAVEL_IN = 1.5, 0.5
SETUPS = {"7.5:1": (120, 270, True), "6.25:1": (100, 240, False)}   # teeth, belt, round the idlers
IDLERS = [(-13.6, -47.1), (13.6, -47.1)]      # columns between deck and frame plate, on one bolt from above
IDLER_SPACER_D = 10.4
SLIDE = (31.2, 20.5, 17.2)        # the slide plate round the motor's axis: half width over its ears, half length of its body (as wide as the motor), half length of the ears
SLIDE_SCREWS = [(-26.5, -12.0), (26.5, -12.0), (-26.5, 12.0), (26.5, 12.0)]   # from the motor's axis: M3 x 8 from above through slots in the deck into nuts under the plate's ears
SLIDE_NUT_DEPTH = 1.4             # nut pockets under the ears: 1.6 mm of plate is left over a nut, which stands 1.0 mm out below
SLIDE_SCREW = 10.0                # M3 x 10 on a washer: 5 mm of deck, 1.6 of plate, the nut
MOTOR_SCREW = 6.0                 # M3 x 6 countersunk, heads flush in the plate's top: 3 mm of thread in the motor (its depth ASSUMED 3.5 or more)
MOTOR_PILOT_D = 23.0              # hole in the plate for NEMA 17's pilot of 22
DECK_SHAFT_HOLE_D = 17.0          # in the deck over the motor, a slot as long as the travel: the 16T's hub passes
KEY_HOLE_D = 5.0                  # a notch in the edge of the frame's plate over each north slide screw, as long as the travel
PLATE_SHAFT_HOLE_D = 22.0         # a notch in the plate's edge for the 16T and the motor shaft's end, as built

# --- Plan: shaft, frame, stop ---
BEARING = (35.0, 47.0, 7.0)       # 6807-2RS, twice
SHAFT_D, CABLE_BORE_D = 34.9, 18.0
RING_D = 38.0                     # what touches a bearing's inner ring. ASSUMED: the ring's shoulder is about 38.7
GROOVES, TIES, YOKE = [90, 210, 330], [30, 150, 270], [0, 60, 120, 180, 240, 300]
GROOVE_W, GROOVE_R = 5.2, 15.45
TIE_R, TIE_HEAD_D = 13.9, 6.2     # three M3 x 50 through the shaft's wall into nuts in the cap; counterbore as m3_head_d
YOKE_R, FLANGE_D = 25.0, 62.0
CENTRE_D, CENTRE_H = 20.0, 1.2
LEG_R, LEGS = (43.0, 51.0), [(-40, 70), (110, 220)]
LEG_SCREWS, LEG_SCREW_R = [-30, 0, 30, 60, 120, 150, 180, 210], 47.0
LEG_SCREW = (12.0, 3.2)           # M3 x 12 from under the deck, head 3.2 mm deep
LEDGE_BORE_D = 43.0               # under the upper bearing: its outer ring's shoulder. ASSUMED
PLATE_R = 55.0
STOP_R, STOP_TOOTH, STOP_BLOCK, STOP_AT = (36.0, 41.0), 6.0, 4.0, 0.0

# --- Plan: sensor take-off ---
RING_TEETH = 68                   # on the shaft and on the sensor pulley
SENSOR_BELT = 232
SENSOR_Y, SENSOR_TRAVEL = 48.0, 1.0
SENSOR_FLANGE_D = 44.7
CARRIAGE_W = 13.5                 # half width of arm, column and seat
COLUMN_Y = (71.9, 79.2)           # the column from the deck to the seat, north of the pulley; its north face is one plane with the feet's and the seat's
FEET = [(-19.5, 75.0), (19.5, 75.0)]          # M3 from above through slots in the feet, beside the column, into inserts in the deck
FOOT = (23.0, 70.5, 79.2)         # the feet's half width, south and north edge
BOARD_POCKET = 11.7               # half width of the sensor board's pocket in the seat (a 23 mm board, ASSUMED)
SEAT_Y = (35.5, 79.2)            # the seat, open to the south for the board
SEAT_SCREWS = [(-7.0, 75.55), (0.0, 75.55), (7.0, 75.55)]   # in the middle of the column: 1.65 mm beside an insert
SENSOR_SLOT = (-6.0, 58.5, 6.0, 65.5)   # through the deck, north of the frame: the sensor's cable with its PHR-4 housing (9.9 x 4.5, ASSUMED) goes down to the board's sensor plugs. S1-12, K1; PAN-38

# --- Plan: cover ---
COVER_WALL, COVER_INNER = 2.0, 1.6
COVER_POSTS, COVER_POST_R, COVER_POST_D = [45, 135, 225, 315], 47.0, 9.6
COVER_HOLE_D = 66.0
COVER_SCREW = (20.0, 4.0)         # M3 x 20 through a post, 4 mm in its insert in the frame's plate: head seats at 51.2

# --- How each part lies on the bed (PAN-22): no support except the frame's ledge ---
PRINT = {
    "deck": "top face down: pockets, seats and arches open or stand upwards; bridges: two idler pockets, three arches",
    "slide_plate": "top face down: countersinks on the bed, nut pockets open upwards",
    "sensor_carriage": "north face down: feet and column on the bed, the arm stands on the column",
    "pulley": "either face down: a plain disc",
    "frame": "top plate down; support under the upper bearing's ledge (build notes)",
}
