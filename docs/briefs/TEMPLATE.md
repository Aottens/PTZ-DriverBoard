# Brief <task-id>: <short title>

The director writes everything down to `## Not in scope`; the build session commits this file first and
fills in `## Report` last. Rules: `CLAUDE.md`, "The director and its briefs".

## Task
<the one sentence from the task's row in `BACKLOG.md`>

## Model, size, branch
- Model: <haiku | sonnet | opus | fable>, and why not a cheaper one
- Size: <S | M | L>
- Source branch: <branch the worktree is cut from>
- Kind: <fixed numbers | spec and calculation | layout with open choices | blind review>

## Criteria
<ids in scope, each with file:line of its definition>

## Read
<files with line ranges, on the source branch; nothing else needs reading>

## Failing checks
<command, and what is red now; for a spec task: the checks this task must write>

## Done when
<a state anyone can verify: which command prints what, which file exists>

## Left by the previous task
<fixed numbers with their source, open points, unmerged branches>

## Open choices
<the choices this session may make, or "none: stop and report when you meet one">

## Not in scope
<what stays untouched; for mechanics: the owner's Fusion documents are never saved, closed or changed;
in a worktree no `cd … &&` chains, no heredocs, git as separate commands>

## Report
_Filled in by the build session, at most 25 lines._
- Result: <done | partly>, branch `<name>`, commits <hashes>
- Per criterion: `<id>` — `<check>` — ok | red, last lines of output
- Not covered:
- Open points: each ending in `→ <backlog id>`
- For the owner to decide:
