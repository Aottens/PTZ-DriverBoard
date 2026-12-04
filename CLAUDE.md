# CLAUDE.md — how to work in this repo

A driver board for PTZ camera heads and its firmware, designed together from scratch.
Read `PROJECT.md`, `STATE.md`, `ARCHITECTURE.md` and `DECISIONS.md` before doing anything.
Talk to the owner in **Dutch**; write specs, code, comments and commits in **English**.

## The loop: spec → test → build → review

1. **Spec first.** Every feature has a spec in `specs/modules/<module>.md` with numbered acceptance
   criteria (`POW-03`, `DRV-02`, …), growing out of the ids in `specs/PRD.md`. No net, part or code
   for a criterion that has no number. If the spec is missing or unclear, write or extend it and stop
   for owner approval (gate 1), except in a one-run board build (Rev A, Rev B), whose gate 1 is the
   owner's approval of its prompt in `docs/prompts/`: that build writes its own module specs and carries on.
2. **Test second.** A criterion gets its check before the design that meets it:
   - **Schematic:** an expected pin → net entry in `hardware/check_netlist.py`, derived from the spec
     and a datasheet, never from the schematic. Named per criterion id: `def pow_03_...`.
   - **Board:** ERC and DRC clean through `kicad-cli`, and a check for each number the spec states.
   - **Firmware:** a host test named after the id (`test_drv_02_...`) in `firmware/test/`, against
     pure logic with no hardware.
3. **Build third, by a subagent.** The main session writes spec and failing checks; a subagent makes
   the smallest change that turns them green; the main session reviews the diff before it goes to the
   owner. Firmware and scripts go to a Sonnet subagent (`model: sonnet`). Schematic and layout go to the
   strongest model available, since board layout depends heavily on the model. Mechanics follow the
   same split: geometry and calculation scripts, checks, renders and a Fusion build on frozen numbers
   go to Sonnet (a stronger model only when it stalls); a layout with open choices and the blind
   review go to the strongest model. A one-run board build
   is done by one Fable 5.2 session instead, which delegates where it chooses and keeps its checks
   independent of the schematic.
4. **Review.** One branch and one PR per build on GitHub; the owner reviews and merges (gate 2).
   Anything only a real board can show ships with a checklist in `tests/hardware/` that only the owner
   can tick (gate 3).
5. **Close the loop.** Update `STATE.md`, `BACKLOG.md` and `README.md` in the same PR. The README stays
   a README: a new feature goes under *What works today*; `## Status` is rewritten, never appended to,
   at most 8 lines (checked). A decision made along the way goes in `DECISIONS.md`.
   **Merged = done:** the PR sets its own `BACKLOG.md` row to `done (date, #PR)`, or
   `gate3: <checklist path>` when only the owner's run is left.
   Open points found in a run go under `## Open points` in the run file, each ending in `→` its backlog
   row, IDEA or checklist. `STATE.md` is the handoff, not a log. `scripts/check-tracking.py` checks this
   in CI. **Every PR description has a `## Tracking` section** with the output of
   `scripts/check-tracking.py --summary origin/main`.
6. **Clean up after the merge.** In the owner's checkout on `main`:
   `git fetch --prune && git branch -vv | awk '/: gone]/ && $1 !~ /^[+*]$/ {print $1}' | xargs git branch -D`.
   A branch that is checked out, here (`*`) or in a session's worktree (`+`), is skipped and goes with its worktree.

Use the `project-orchestrator` agent in `.claude/agents/` for pre-flight and post-flight checks.

## Builds and sessions

- A build is one session, one branch and one PR, holding one task or a few that belong together: at
  most three tasks and at most one of them M. An L or XL is a build of its own. A one-run board build
  is the exception: one session, one branch and one PR (Rev A: S2-01 to S3-03; Rev B: RB-02).
- One commit per task, so a task can be reverted alone. Each task gets its own subagent with
  its own brief: criteria ids, failing checks, files to read and what the task before it left. In a
  one-run board build, commits follow its own blocks and subagents are its own choice.
- When a task outgrows its size or review finds a defect in the approach, ship what is done and move
  the rest to the next build.
- A session that changes files gets its own worktree. Never check out or pull in the owner's checkout
  while another session works there.

## The order gate

A board order costs money and weeks, and cannot be undone. Nothing is ordered until all of these hold,
and then only the owner orders:
1. Every criterion in scope is checked, `check_netlist.py` is green, ERC and DRC are clean.
2. A **blind review** in `hardware/review/`: a fresh subagent gets only the functional brief, the
   design files and the datasheets, not our reasoning, and tags each finding `[zeker]` or `[vermoeden]`.
3. Every KRITIEK and BELANGRIJK finding is fixed or accepted in writing in `DECISIONS.md`.
4. All parts are in stock at JLC on the day of the order.
5. The JLC preview is checked for pin 1 and rotation of each polar part, by a checklist in the PR.
6. Every manufacturability and sourcing flag is sorted in the PR as a real problem, fixed, or harmless,
   with the reason.

## Hardware rules

- **Claude cannot measure.** Every claim about behaviour is a calculation with its inputs written down,
  a datasheet page, or a run by the owner. Say "the calculation shows X", never "this works".
- **Datasheet per part.** Each active part has its datasheet revision noted in the spec, and its pinout
  is checked against the pages, pin by pin.
- **The schematic holds the truth.** The LCSC number is a field on the symbol, so BOM and schematic
  cannot drift apart (scoreboard review, K7).
- **All SMD on the top side** unless a spec says otherwise (bottom-side CPL rotation was the scoreboard's
  largest open risk, B1).
- **Silkscreen is part of the design:** pin 1, polarity and voltage at every connector, port names, and
  board name with revision and date (scoreboard review, B2 and K1).
- **Leave the knob.** Anything the real world can move stays adjustable from firmware or a solder jumper:
  current per axis, thresholds, offsets, polarities.
- **Every power-up of a new board is current-limited first**, from a checklist in `tests/hardware/`.
- **Route the hard nets first:** motor supply and outputs, then fast buses, then sensitive signals, then
  the rest. Keep antenna zones free of copper and holes on every layer.
- **A layout may overturn the pin table.** Pins are provisional until a first layout: swap them where
  that untangles routing, in the one pin source. When an area stays tangled, delete and reroute it
  rather than patching it.
- **Check the board in its housing by code,** with connectors and their mating plugs, and write the
  assembly steps as part of the design: a bolt, tool or plug that cannot reach is a design error.

## Mechanics rules

- **Calculate first, Fusion second.** The module's geometry script (`mechanica/<module>/*_geom.py`) holds
  the whole layout and runs without Fusion. Design happens there; Fusion builds only what that script
  passes.
- **Every clearance is a numbered criterion with a minimum,** never a remainder: room for a hand, a tool,
  a wire, a plug, a tolerance stack. A margin of zero over its minimum is fine; a clearance without a
  minimum is a gap in the spec.
- **Real parts before detail.** A bought part's size is measured by the owner or read from its datasheet
  before anything is fitted round it; until then it is marked ASSUMED and sized on the largest candidate.
- **Build per group** (cables, sensor, drive, camera mount), each with its own criteria and checks, and
  **one blind review before printing,** not one per pass.
- **Outer form first.** The owner picks the form from block models; the technique goes in after.
- The owner's saved Fusion documents are never saved, closed or changed; a build goes in a new document.

## Firmware rules

- Logic that decides anything (trajectories, limits, protocol parsing) is plain C++ with no framework
  includes, so it runs in host tests. Hardware access stays in thin glue.
- A motor never runs without a watchdog: lost control input, a failed sensor read or a fault flag stops it.
- Pins live in one place only, which `check_netlist.py` reads too, so firmware and board cannot disagree.

## Ideas intake

The owner drops ideas in chat. Record each one in `IDEAS.md` and ask the owner to confirm its phase. No
criteria or design for an idea until its phase is planned.

## Toolchain notes

- **KiCad 10.0.6.** CLI: `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli`. Python with `pcbnew`:
  `/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3`.
- **KiCAD-MCP-Server** in `~/Tools/KiCAD-MCP-Server`, wired through `.mcp.json`; loads at session start.
- **Review:** plugin `kicad-happy`, enabled in `.claude/settings.json`.
- **Routing:** Freerouting 2.4.1, `~/.kicad-mcp/freerouting.jar`, run with
  `/opt/homebrew/opt/openjdk@26/bin/java` directly on a DSN export of the file. Not through the MCP's
  `autoroute`, which exports its own possibly stale copy from memory. When it stalls on dense or
  sensitive nets, write a small grid router for those nets rather than hand-placing them one by one.
- **Production:** `hardware/fab/make_jlc.py` fits rotation and centre on the EasyEDA footprint JLC uses
  (template: `RunningScoreboard/hardware/fab/make_jlc.py`). Rerun after every board change.
- **Firmware:** PlatformIO at `~/.platformio/penv/bin/pio`. Stack still to decide (`specs/PRD.md`, FW-01).

## Commit style

`<area>: <imperative summary>`, for example `hardware: add input protection (POW-02)`.
Reference criterion ids in the body. One commit per task, one build per PR.
