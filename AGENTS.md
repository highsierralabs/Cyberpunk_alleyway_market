# Working on Mercury Lane

This is an original animated night market and stereo film. Read [the design](architecture.md) sections 1 and 3–8 and your plan first. [O] observed, [N] carried from Cyberpunk_apartments, [W] linked source, [I] proposed. Authority runs from operator instructions to the design and frozen contracts, installed source, this guide and the owning plan. Report any disagreement between contract and design.

## Start here

Work in PowerShell from this repository. Only the orchestrator edits this guide, the design, the run log or evidence policy. Put scratch under `.scratch/<task>/`. Do not edit other repositories, use unrelated content, install globally, change preferences or touch live Blender sessions. The offered apartment project is read-only. Disable Python bytecode when importing anything from there. Carry any adapted material into this project so the delivered build stands alone. Do not include personal paths, identifiers or credentials in tracked files or reports.

[O] `npm install --ignore-scripts --offline --no-audit --no-fund` resolves the empty dependency set. Inspect `git status -sb`. The ownership check is `node scripts/plans-check.mjs --unowned`.

### Build commands

[O] Fixture, ownership, module previews, tasks T00–T06, runner status and foundation gate tested. [O] Production build, separate scene inspection and timing rehearsal tested. [O] Full output came from `blender.exe -b --factory-startup ".scratch/T07/Mercury Lane.blend" --python-exit-code 1 -P production/render.py -- full`, then `node production/edit.mjs`. Run with the installed executable below. For a small contact sheet source use `study` in place of `full`. The editor checks the scene and queue against each other. [I] Delivery awaits packaging. Use `contracts/README.md` for exact interfaces.

- `node scripts/build.mjs fixture` for a minimal render, `node scripts/build.mjs preview T02` for a food view and `node scripts/build.mjs production` for integration.
- `node scripts/task.mjs T00` checks one plan. Once registered, use `node scripts/gcg-evidence.mjs run task-T00` or your own ID. Never write evidence records by hand.
- The orchestrator runs `node scripts/gcg-evidence.mjs run gate` after each wave. At release use `node scripts/gcg-evidence.mjs run scene` and repeat for `film` and `package`. Check applicability with `node scripts/gcg-evidence.mjs status`.

## Run governance

Full go-codex-go with a single orchestrator, disjoint workers, a fresh production tester and external review under §7. One discovery, confirmation if changed and a blocker-only reserve. No named ceiling. Each long job has a deadline. If an agreed term must change, record evidence and options in your plan, set blocked and tell the orchestrator. Only the operator can decide. Log other choices when made. Report incidents immediately for `docs/RUN_LOG.md`. No review requests, outputs or triage files in this tree.

## Blender and Python

[O] Blender 5.2.2 LTS ships Python 3.13.13. Run `& "$env:ProgramFiles\Blender Foundation\Blender 5.2\blender.exe" -b --factory-startup --python-exit-code 1 -P <file>`. The binary is outside PATH. Use absolute scratch outputs calculated from the script. The framing proxy showed that a low view behind the gate hides the block. Start the final wide view high enough to see over the projection. A separate factory-startup process ran Cycles with OptiX and denoising on the RTX 4070 SUPER. [N] Look up shader nodes by type and use the compositing node group for glare. [O] Batch static geometry, avoid large per-frame Python callbacks and keep all saved animation native. Inspect API values in the installed runtime. Use the shared placement data for counter and hand contacts.

[O] Production clears timeline markers only on its disposable render copy. A marker left there switches cameras halfway through the extra frames needed by the editor. Opening the native file follows the ten camera markers. The E2 dining view needs to look across the counter to show the bite. Room for the gate depends on both the final height and lens.

## Media

[O] FFmpeg and ffprobe 9.0.2 read the five public inputs and encoded a short 1080p H.264/AAC trial. The prepared traffic excerpt is mono. Map audio streams explicitly, check the stereo master, and verify the encoded result separately. Never imply that a successful decode establishes perceived balance.

## Node and evidence

[O] Node 24.14.1 and npm 11.11.0. Scripts use built-ins. Keep the pinned runner at 0.4.0. Observe mode records what ran on which input. [I] Report stable case IDs and measured subjects. A tolerance is part of the method. A skipped case, missing prerequisite, retry or fallback stays visible in the result. Do not repeat a failing or inconclusive check for a better receipt without identifying what changed.

## Plan files

Every task has a permanent `plans/T##-slug.md` before code. Update its date and Progress at every handoff. Keep evidence, surprises, decisions and failed repair counts current. Draft means pending reconciliation. Ready is executable, in-progress is active, blocked names a dependency or decision, done requires accepted evidence and outcomes, abandoned requires a reason. Reopen the owning plan for repairs.

T00 owns shared scripts, manifests, locks, configs and contracts, which freeze before parallel work. Request additions with reason and exact diff under Contract change requests. Do not work around a contract or edit a sibling. One executor per plan. Use isolated checks while siblings work. Only T08 has the exclusive, limited polish mandate. Stop after two failed repairs to the same behavior, record what happened and escalate for reconsideration.

## Definition of done

Run your acceptance steps and task check, inspect what is visible or audible to the extent possible, record evidence and remaining gaps in Outcomes, and stop your processes. Checks must demonstrate failure on a broken copy. Observe the case and time budget in §6. Report receipts, what you saw, cross-task issues and incidents. Never claim a check you did not run. A check proves only what it tested.

## Git

Main branch. Enable hooks in a fresh clone with `git config core.hooksPath .githooks`. LF text, path-scoped staging, printable ASCII imperative subjects up to 72 characters with `T02: `, `T02 M1: ` or `RUN: ` prefix. No AI attribution. Only the orchestrator writes git state, tags or pushes to the verified public origin on owner request after the gate. Never rewrite pushed history, use blanket staging or force-add ignored files. Scratch, Blender backups and raw evidence runs are ignored. See [governance](docs/GOVERNANCE.md).

## Sources

Read 2026-12-15 Pacific. [O] Installed Blender API, FFmpeg, Git_Governance 1.1, go-codex-go and the pinned scripts. [N] Apartment kit and motion notes. [W] The [recording sources and FFmpeg reference](architecture.md#feasibility-trials-before-approval) are linked in the design.
