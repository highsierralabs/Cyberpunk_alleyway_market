---
id: T07-production
title: Direction, assembly and motion picture
status: done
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
- [x] Complete M1, M2 and acceptance after approval.

- [x] 03:38 UTC · Accepted all dependencies. Rough staging covered 30 sample views. Corrected dining profile, VHS screen width and umbrella bounce in studies. Production render deadline 06:15 UTC. Check-only target 10 minutes for this stage.

- [x] 03:42 UTC · M1. Saved 2,407 objects in a 19,221,549-byte compressed scene. Reopened it with `node scripts/inspect.mjs scene .scratch/T07`. All three actions had five distinct samples, ten camera markers passed through frame 2160 and no external image was unresolved. Inspected thirty reopened views in `study/` and all nine midpoints of the timing rehearsal. A six-sample 1080p sequence is rendering, with the first street frames near 1.1 s each after startup. `node production/edit.mjs --timing` produced 2,160 rehearsal frames and 90 seconds of stereo. The rehearsal uses static views only and is excluded from acceptance.

- [x] 04:30 UTC · M2. Blender background render completed 2,376 plates in 2,681.75 s by the queue clock. Encoded 2,160 frames in 90.000 s. Reopened, decoded and inspected the actual film, the landing and all nine blend strips. The production copy supplied separately to the tester has the same hashes. Isolated fault results are in T00.
- [x] First accepted hashes before polish, SHA-256. Blender `8b54eb9f8f8b9de79cab39227e13f516cb7e0e7ad21ad765b4a556e653a4d222`. MP4 `44ba6e5812e784291bdab8a3eaa6a211cf6c39101f08df7800525bffc2fde36c`. Keep those copies while finishing the approved polish.

## 9. Surprises and discoveries

The opposite side of the counter reveals the noodles reaching the mouth. The first VHS feature needs a wider lens than the contact preview. At the high stop the gate now lies below the club, centered between foreground blade signs.

## 10. Decision log

2026-12-16 · Retain independent native camera actions across the overlaps. Strip markers only in the disposable render process. Use six fixed samples with spatial denoising and mild temporal filtering. Hash the scene, render script and shot contract into the scratch path so a partial queue can resume safely. Adapted Cycles setup, atmospheric compositor and FFmpeg edit from the offered apartment project.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Passed `node scripts/gcg-evidence.mjs run task-T07`, receipt 20261216T042632324Z-task-T07-f579a7 and after tightening internal motion sampling 20261216T042950533Z-task-T07-0bf99e. Inspected interval samples in the 10 camera sequences, the actual MP4 at each transition plus adjacent endpoints, a reduced gallery and a full-resolution parked frame. Positions 1921 to 2160 are locked in the native file. Mean luma changes of 3.18–3.77 over sampled hold pairs show the world remains live. The AAC comparison produced relative squared error 0.000986. The track was measured, with no human listening. Seller hand visibility in Rewind and the jellyfish near the far club lettering go to polish. No broken behavior under repair.
