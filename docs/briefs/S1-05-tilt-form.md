# Brief S1-05: build the tilt form F174S from its laid-out groups

Written as a trial of the harness on 2026-12-05; **not startable yet**: its source branch is another session's
unmerged work, and it needs S1-07's flange height. The facts below were read from `claude/tilt-second-pass` at
512a844 by a subagent that could not finish; the director checks every line marked (unchecked) before starting.

## Task
The tilt stage's outer form F174S is built as a model from the groups laid out in `tilt_geom.py`, in a new
Fusion document, with its checks green and a blind review of the result (part of S1-05, which is not on `main`).

## Model, size, branch
- Model: sonnet. The form and the groups' numbers are fixed; this is a build script on fixed numbers. The
  blind review at the end is a fresh fable subagent with only the functional brief and the files.
- Size: L
- Source branch: `main`, after `claude/tilt-second-pass` and S1-07 are merged
- Kind: fixed numbers

## Criteria
- TLT-44..48 and R1..R6: `specs/modules/tilt.md:508-761` (sixth pass; exact lines unchecked)
- The S1-05 row's ids: TLT-04, 07, 21..28, 33, 35..43, `specs/modules/tilt.md:91-210` and `:219-507`

## Read
- `specs/modules/tilt.md:508-761` (sixth pass) and `:968-end` (open points)
- `DECISIONS.md`: the entries of 2026-12-04 on F174S, the harness, and the arm that opens at its back (lines unchecked)
- `mechanica/tilt/tilt_geom.py` (about 1930 lines: read by flag, `--cables`, `--sensor`, `--drive`, `--harness`,
  `--mount`, not whole), `mechanica/tilt/form_e.py`, `mechanica/tilt/build_form6.py` as the pattern for a build script
- `mechanica/tilt/export/form7/` (the F174S block model)
- S1-07's report: `docs/briefs/S1-07.md`, `## Report`

## Failing checks
- `python3 mechanica/tilt/tilt_geom.py --cables`, `--sensor`, `--drive`: exit 0 per `STATE.md` on that branch (unchecked).
- `python3 mechanica/tilt/tilt_geom.py --mount`: three lines not met (the ball round the knob, the bracket's
  stop, the balance along the lens); they wait for the owner's measurements.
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
- Fixed by the owner (2026-12-04, 2026-12-05): form F174S (straight arm, back rim rounded, concave foot, sole
  flush on Ø174); tilt axis at 128.5 mm; harness on JST XH and PH with no board in the arm's foot; belt tensioner
  by a jack on the axis (M3 hex bolt, 5.5 spanner from the back); camera clamp 32 mm off the axis; 8 Hz is the gate.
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
