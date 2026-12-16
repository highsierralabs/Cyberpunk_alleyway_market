---
id: T04-retail
title: Electronic repair and video exchange
status: done
depends_on: [T00]
owns: [retail/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T04 · Electronic repair and video exchange

## 1. Purpose

Put a recognizable parts market and an analog video shop within reach of the moving camera.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. Start after T00 and use the published layout and timing. The orchestrator schedules access to the shared GPU.

## 3. Scope

Write only `retail/**` and this plan. Keep scratch in `.scratch/T04/`. Report other defects to the orchestrator.

## 4. Interfaces

Consume the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Request additions through T00.

## 5. Plan of work

M1 · Make a counter of sorted components. Use visibly different boards with traces, fans, cable loops, expansion cards, capacitors, labelled bins and price tabs. Provide stall fittings around the browsing contacts.

M2 · Build a VHS shop with tapes, visible spool windows, illustrated sleeves, stacks of front-loading decks, buttons, time displays and an original animated CRT signal. Repeat the club’s slatted sun on one sleeve. Furnish the remaining assigned bays with variation.

## 6. Validation and acceptance

Look along the tape spines, into open parts bins and over the vendor counter. A frame without captions should show both the VHS format and the electronics categories. Check CRT movement.

Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T04` and record the receipt. Mark any remaining visual or listening judgements explicitly.

## 7. Idempotence and recovery

Rebuild to an empty task scratch location from a fresh process. Preserve accepted artifacts until the replacement passes. Keep failed repair counts across restarts.

## 8. Progress

- [x] 2026-12-16 · Scope drafted before production.
- [x] Complete M1, M2 and acceptance after approval.

- [x] 03:20 UTC · Read the shared bay contracts and reviewed the visual language in the gate and cassette. Target 03:45 UTC for the retail pass.

- [x] 03:26 UTC · Previewed W3 at 917 and E4 at 917 and 1040. The first tape arrangement repeated one design. Added distinct planets, peaks, waves, a club poster and a nova and corrected the wraparound sleeve index. Task-T04 passed with 350 retail objects in 0.24 s, 20261216T032555624Z-task-T04-01faf2.

## 9. Surprises and discoveries

The standard shot crops the CRT on the right. Slide the camera from loose shelves toward the screen and end wide enough to include both cassettes and deck.

## 10. Decision log

2026-12-16 · Follow the shared clock and ownership split to allow isolated checks.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Five shops, sorted bins, test scope, terminals, rental stock and a moving CRT raster. W3 and E4 hand positions coordinated with cast. Final overlaps, motion continuity and apparent scale still need the full scene.
