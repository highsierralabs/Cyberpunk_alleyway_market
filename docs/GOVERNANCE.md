# Repository governance

This repository follows the git governance baseline, version 1.1
(https://github.com/highsierralabs/Git_Governance/blob/main/BASELINE.md). Its thirteen
rules and its rules for parallel work apply as written. This page records the settings
it leaves open and anything this repository adds. A repository that runs parallel work
on task branches adds three rows: worktree location, task branch names, and whether
task branches are pushed.

| Setting | Value |
|---|---|
| Branch cycle | Direct commits on `main` |
| Who commits, and when | The orchestrator commits each finished unit at the operator’s standing request through `cyberpunk-alleyway-market-v1.0.0`. Only the orchestrator commits during parallel work. After release, commit only on request. |
| Commit unit | One finished plan task or milestone, or one run record. |
| Id scheme | Use `T05: ` or `T05 M2: ` for plan work and `RUN: ` for the run’s files listed in `plans/README.md`. The commit-msg hook enforces the prefix. |
| Attribution | Off |
| Tag scheme | Annotated `cyberpunk-alleyway-market-design-<n>` and `cyberpunk-alleyway-market-vX.Y.Z` tags. Never move a tag. |
| Line endings | LF-normalized (`* text=auto eol=lf`) |
| Gate command | `node scripts/plans-check.mjs --unowned` before foundation. Then `node scripts/gcg-evidence.mjs run gate` including ownership checks, with release checks at delivery. |
| Who pushes, and when | The orchestrator pushes approved design, gated milestones and release to the private origin. Further pushes require the owner’s request. |
| A push publishes | Treated as yes, so the tree stays fit to publish. Nothing is public. |
| Gate-then-amend | Off |
| Parallel work | Shared tree with disjoint `owns` lists. The orchestrator holds RUN’s paths. |

## Hooks

The hooks live in `.githooks/` and are switched on once per clone:

    git config core.hooksPath .githooks

They validate only. They never stage, write or commit.

## Additions

Every change goes through its owning plan. Changes to the design follow the agreement in `architecture.md` §7.
