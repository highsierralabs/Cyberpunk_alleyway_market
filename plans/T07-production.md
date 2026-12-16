---
id: T07-production
title: Direction, assembly and motion picture
status: in-progress
depends_on: [T01, T02, T03, T04, T05, T06]
owns: [production/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T07 · Direction, assembly and motion picture

## 1. Purpose

Turn the six departments into one walk down Mercury Lane, with a deliberate visual reveal in each shot and a breathing final composition.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. Start after T01, T02, T03, T04, T05, T06 and use the published layout and timing. The orchestrator schedules access to the shared GPU.

## 3. Scope

Write only `production/**` and this plan. Keep scratch in `.scratch/T07/`. Report other defects to the orchestrator.

## 4. Interfaces

Consume the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Request additions through T00.

## 5. Plan of work

M1 · Assemble the set, stage local and ambient lighting, build native camera paths and cut markers. Block out the high retreat first. Inspect the beginning, middle and end of every move and correct collisions with the responsible owner. Maintain the polish list.

M2 · Benchmark representative frames, render resumable sequences at production settings, blend nine one-second cross-dissolves on extra motion handles, mux the soundtrack and save the editable scene. Prepare a separate production copy for the fresh tester. Record hashes and fault results. Rebuild affected ranges after polish or approved repairs.

## 6. Validation and acceptance

Inspect the actual edit, including the hold at full and reduced size. Inspect every midpoint for a blend of the two actual shots. Confirm marker frames, lens, motion, mix and reopen behavior against R1–R7. Give the orchestrator an unchanged production copy for the tester and path faults.

Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T07` and record the receipt. Mark any remaining visual or listening judgements explicitly.

## 7. Idempotence and recovery

Rebuild to an empty task scratch location from a fresh process. Preserve accepted artifacts until the replacement passes. Keep failed repair counts across restarts.

## 8. Progress

- [x] 2026-12-16 · Scope drafted before production.
- [ ] Complete M1, M2 and acceptance after approval.

- [x] 03:38 UTC · Accepted all dependencies. Rough staging covered 30 sample views. Corrected dining profile, VHS screen width and umbrella bounce in studies. Production render deadline 06:15 UTC. Check-only target 10 minutes for this stage.

- [x] 03:42 UTC · M1. Saved 2,407 objects in a 19,221,549-byte compressed scene. Reopened it with `node scripts/inspect.mjs scene .scratch/T07`. All three actions had five distinct samples, ten camera markers passed through frame 2160 and no external image was unresolved. Inspected thirty reopened views in `study/` and all nine midpoints of the timing rehearsal. A six-sample 1080p sequence is rendering, with the first street frames near 1.1 s each after startup. `node production/edit.mjs --timing` produced 2,160 rehearsal frames and 90 seconds of stereo. The rehearsal uses static views only and is excluded from acceptance.

## 9. Surprises and discoveries

The opposite side of the counter reveals the noodles reaching the mouth. The first VHS feature needs a wider lens than the contact preview. At the high stop the gate now lies below the club, centered between foreground blade signs.

## 10. Decision log

2026-12-16 · Retain independent native camera actions across the overlaps. Strip markers only in the disposable render process. Use six fixed samples with spatial denoising and mild temporal filtering. Hash the scene, render script and shot contract into the scratch path so a partial queue can resume safely. Adapted Cycles setup, atmospheric compositor and FFmpeg edit from the offered apartment project.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending.
