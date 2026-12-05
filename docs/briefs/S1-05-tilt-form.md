# Brief S1-05: build the tilt form F174S from its laid-out groups

Written as a trial of the harness on 2026-12-05; **not startable yet**: it needs S1-07's flange height, and the
owner's word on the clamp's place (below). Its lines were checked on 2026-12-05 against `main` at bd5a2d4 by the
session that laid out the groups.

## Task
The tilt stage's outer form F174S is built as a model from the groups laid out in `tilt_geom.py`, in a new
Fusion document, with its checks green and a blind review of the result (part of S1-05, which is not on `main`).

## Model, size, branch
- Model: sonnet. The form and the groups' numbers are fixed; this is a build script on fixed numbers. The
  blind review at the end is a fresh fable subagent with only the functional brief and the files.
- Size: L
- Source branch: `main`, after S1-07 is merged
- Kind: fixed numbers

## Criteria
- R1..R6: `specs/modules/tilt.md:527-545`; TLT-44..48: `specs/modules/tilt.md:580-597`
- The S1-05 row's ids: TLT-04, 07, 21..28, 33, 35..43, `specs/modules/tilt.md:91-210` and `:219-507`

## Read
- `specs/modules/tilt.md:508-761` (sixth pass: cables `:631`, sensor `:658`, drive `:682`, tensioner `:702`,
  camera mount `:729`) and `:968-end` (open points)
- `DECISIONS.md:47-72` (F174S; the harness) and `:118-178` (2026-12-03, the arm opens at its back)
- `mechanica/tilt/tilt_geom.py` (about 1930 lines: read by flag, `--cables`, `--sensor`, `--drive`, `--harness`,
  `--mount`, not whole), `mechanica/tilt/form_e.py`, `mechanica/tilt/build_form6.py` as the pattern for a build script
- `mechanica/tilt/export/form7/` (the F174S block model)
- S1-07's report: `docs/briefs/S1-07.md`, `## Report`

## Failing checks
- `python3 mechanica/tilt/tilt_geom.py --form6`, `--harness`, `--cables`, `--sensor`, `--drive`: exit 0 (run at
  512a844). They are the reference, not failing checks: the build must not change them.
- `python3 mechanica/tilt/tilt_geom.py --mount`: exits 0 on the head's own parts, with four lines printed as
  MISS against the ASSUMED bracket and camera (the whole ball round the knob twice, the bracket's stop, the
  balance along the lens); they wait for the owner's decisions and measurements.
- `check_tilt.py` and `check_print.py` run in Fusion and still describe the fifth pass's model: they are
  brought to F174S first, and fail until the model exists.

## Done when
- A `build_*.py` builds F174S in a **new** Fusion document from the numbers `tilt_geom.py` holds, with no
  number of its own.
- `tilt_geom.py` with every flag except `--mount` exits 0; `check_tilt.py` and `check_print.py` print no FAIL
  on the new model, or the report lists each FAIL with its cause.
- A blind review is in `mechanica/tilt/review/`, each finding tagged `[zeker]` or `[vermoeden]`; fixing them
  is not this task.
- `scripts/check-tracking.py` is ok.

## Left by the previous task
- Fixed by the owner (2026-12-04, 2026-12-05): form F174S (straight arm, no waist, back rim r 10, flank fillets r 15, sole edge r 6, sole
  flush on Ø174); tilt axis at 128.5 mm; harness on JST XH and PH with no board in the arm's foot; belt tensioner
  by a jack on the axis (M3 hex bolt, 5.5 spanner from the back), with R4 read as 3 mm over the hex only; 8 Hz is
  the gate.
- **Not fixed, the owner's to decide before this starts:** the clamp 32 mm off the tilt axis, 10 mm over the
  disc's rim (`CLAMP_OFF6`; a form change, to be shown in a block model first), the pinch grip in place of the
  whole ball, the stop as a screw in the carrier, buying a short M3 insert (4 mm), and keeping position L.
- What the groups fix for the builder: one channel under the sole, one rise hole, a saddle, a window in the east
  rail and one port in the arm's face (`--cables`); the magnet on a spigot of the shaft through the pulley's hub,
  an XH header on the AS5600 board, the bridge plate notched and its stem's lower edge at z 81.5 (`--sensor`,
  `--drive`); shaft bore Ø8, three ties M3 x 65 on r 11.85, a spacer ring between the inner rings, a pocket, nut
  slot and Ø3.4 bore in the bearings' block (`--drive`); the disc on three M3 x 8 into inserts in the shaft's
  flange (`--mount`).
- `build_tilt.py` still draws the fifth pass: the cam and its lug, four disc screws into square nuts, the clamp
  on the axis, the shaft bore of 16. `build_form6.py` and the pictures in `export/form7/` show the axis at 127.0;
  it is 128.5.
- ASSUMED and unmeasured: the motor's 6-pin socket in its east side face, the AS5600 board 23 x 23, the clamp's
  knob, the bracket, hex bolt, nyloc nut and spanner sizes.
- From S1-07: the flange face's height above the rim and the rim screws' radius.
- The fifth pass's model (`build_tilt.py`, `export/form_e5/`) is not ready to print and stays as it is.

## Open choices
None: stop and report when you meet one. The camera mount group's three open lines are the owner's.

## Not in scope
- The camera mount group (`--mount`, TLT-48) beyond what is fixed.
- `mechanica/pan/`, `mechanica/base/`, `hardware/`.
- The owner's Fusion documents are never saved, closed or changed.
- In a worktree: no `cd … &&` chains, no heredocs, git as separate commands. No push and no PR unless the owner asks.

## Report
_Filled in by the build session, at most 25 lines._
- Result: <done | partly>, branch `<name>`, commits <hashes>
- Per criterion: `<id>` — `<check>` — ok | red, last lines of output
- Not covered:
- Open points: each ending in `→ <backlog id>`
- For the owner to decide:
