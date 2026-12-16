---
id: T09-release
title: Private release and viewing guide
status: done
depends_on: [T08]
owns: [delivery/**, README.md, docs/BUILD.md, docs/screenshots/**, THIRD_PARTY.md]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T09 · Private release and viewing guide

## 1. Purpose

Let a visitor play the finished film first, open the editable scene, and find accurate credits, verification limits and rebuild instructions.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. Start after T08 and use the published layout and timing. The orchestrator schedules access to the shared GPU.

## 3. Scope

Write only `delivery/**`, `README.md`, `docs/BUILD.md`, `docs/screenshots/**`, `THIRD_PARTY.md` and this plan. Keep scratch in `.scratch/T09/`. Report other defects to the orchestrator.

## 4. Interfaces

Consume the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Request additions through T00.

## 5. Plan of work

M1 · Package the reviewed candidate, confirm media hashes and size, and extract a hero, varied full-size examples and a compact moving sample from the final encode. Check all image and guide links. Use the workflow showcase and build templates.

M2 · Write a visitor-first README, build notes, notices and known limits. Reserve cost sections for the orchestrator. Verify release artifacts in place before closing the plan. The orchestrator retains evidence and handles tags and private pushes.

## 6. Validation and acceptance

Check every link and inspect all preview media. Require green gate and release checks on the tree with the actual scene and movie. Do not change reviewed art, invent a licence or expose any private inputs.

Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T09` and record the receipt. Mark any remaining visual or listening judgements explicitly.

## 7. Idempotence and recovery

Rebuild to an empty task scratch location from a fresh process. Preserve accepted artifacts until the replacement passes. Keep failed repair counts across restarts.

## 8. Progress

- [x] 2026-12-16 · Scope drafted before production.
- [x] Complete M1, M2 and acceptance after approval.

- [x] 05:54 UTC · Two review rounds complete. Packaging deadline 06:19 UTC. Read both showcase templates and the local viewer examples. Use the film itself for pictures. No interface screenshot is applicable to a movie. Preserve reviewed bytes and put local cross-checks in the build guide.

- [x] M1 · Copied the accepted scene and movie without re-encoding. Verified SHA-256 against the T08 candidate. Seven full HD JPEGs at 94, 804, 1002, 1258, 1367, 1631 and 2018, plus a 512 × 288, 99-frame, 8.25 s preview (9,916,514 bytes) from the film. Inspected every still and three GIF samples. No desktop UI is shown. No license added.
- [x] M2 · The guide, build page, original recording links, reuse notices and index are in place. Registered task-T09 exited 0 in 20261216T055525711Z-task-T09-e7d7dc. Verify the three delivered-file commands on the committed candidate and the final gate after closeout.

- [x] 06:17 UTC · Committed candidate 46a7f5b passed scene 20261216T055615035Z-scene-0940d6, film 20261216T055623317Z-film-29a16b, package 20261216T055626493Z-package-df38d1 and gate 20261216T055644778Z-gate-411211. The private branch resolved to the same commit after upload. Final receipt selection, build cost and release tagging are with RUN.

## 9. Surprises and discoveries

The 123 MB Git pack took about twenty minutes to upload. No transfer failure. The remote commit matches.

## 10. Decision log

2026-12-16 · Follow the shared clock and ownership split to allow isolated checks.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Seven full-size frames, the preview GIF, guide, notices, editable scene, movie and master are present. The scene is 19,570,780 bytes and the MP4 is 91,125,411 bytes. GitHub accepted the movie with a warning that it exceeds 50 MB. Use Download raw file on hosts that do not play it directly. No project license chosen. Playback on a physical phone and a human listening test remain outside the checks.
