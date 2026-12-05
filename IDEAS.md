# PTZ driver board — Ideas inbox

The owner drops ideas in chat. Claude records each one here, proposes a phase and module, and guards the scope. An idea
gets no criteria until its phase is planned.

How an idea moves: **new** → **triaged** → **specced** → **backlog** → **done** or **rejected** (with the reason). Every
`### IDEA-nn` section has a row in the table and the other way round (`scripts/check-tracking.py`).

## Ideas

| Id | Idea | Status | Phase | Module |
| --- | --- | --- | --- | --- |
| IDEA-01 | Field control box with joystick over ESP-NOW | triaged | after v1 | firmware |
| IDEA-02 | Remote axis node above pan | new | decide in R-06 | hardware |
| IDEA-03 | Power over Ethernet | new | after v1 | hardware |
| IDEA-04 | Capstan drive instead of a belt | new | if the rig shows a visible wave | mechanics |
| IDEA-06 | Machined, anodised, thicker cradle in place of the bought L-bracket | new | after a loaded print of the tilt stage | mechanics |
| IDEA-07 | Passive breakout board in the tilt arm's foot | dropped | superseded by IDEA-02 if that comes | hardware |
| IDEA-05 | Ruthex tripod inserts instead of the two captive nuts | planned | RB-10 | mechanics |

### IDEA-01 — Field control box with joystick over ESP-NOW
From the June work in `PTZ-head` (`controlbox_main.cpp`, `ptz_link_packet.h`), which measured the raw link. The board
needs no extra hardware for it: the radio is on the module. It comes in as one more control source (FW-05).

### IDEA-02 — Remote axis node above pan
A small second board in the yoke with the tilt, zoom and focus drivers, fed by power and CAN through the pan shaft. Solves
the wire count (MEC-04) and moves heat out of the base, at the cost of a second design. CTL-06 keeps this door open. A slip
ring is off the table (MEC-07), so it is no longer needed for that.

### IDEA-03 — Power over Ethernet
No wall adapter in fixed installs. Open question: can it deliver enough for the motors, given what the power calculation
in slice 1 shows?

### IDEA-04 — Capstan drive instead of a belt
A thin cable around a small shaft and a large drum: about 18:1 in one stage on a Ø100 mm drum, fitting the base of Ø165 mm, with no teeth to hear and almost no backlash. A limited pan range suits it. Open questions, none researched yet: cable wear and stretch, how to mount and tension it, and whether it stays quiet.

### IDEA-05 — Ruthex tripod inserts instead of the two captive nuts
The owner has Ruthex heat-set inserts for 1/4"-20 and 3/8"-16 (chat, 2026-11-30). They would replace the two steel nuts, their pockets and the retainer in the base shell (BASE-11). The owner decided for them the same day (`DECISIONS.md`); the sizes are in `mechanica/base/base-spec.md`, A3. Still open: their pull-out load in PETG.

### IDEA-06 — Machined, anodised, thicker cradle in place of the bought L-bracket
The owner (chat, 2026-12-02): the L-bracket he has is stiff enough for his Canon R8; if the head has to be truly
robust, a thicker machined and anodised part could replace it later. No design or criteria until a loaded print shows
what the bracket does under a heavier camera (`specs/modules/tilt.md`, O3, TLT-26). The phase is Claude's proposal.

### IDEA-07 — Passive breakout board in the tilt arm's foot
The owner (chat, 2026-12-04), choosing JST XH for the head's cables: XH is wire-to-board, so the pair at the arm's
foot (TLT-04) becomes a small board with headers instead of loose in-line plugs: "we design a board for this, I want
it done well". Passive, six cables in and six out. Spec: `specs/modules/headboard.md`. Withdrawn by the owner the same day
(`DECISIONS.md`): a harness for now. The owner also asked whether one cable with supply and control could go up
later: that is IDEA-02; no room is reserved for it in the head (owner, chat, 2026-12-04).
