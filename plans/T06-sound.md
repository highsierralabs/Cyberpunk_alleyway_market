---
id: T06-sound
title: The market heard from five distances
status: ready
depends_on: [T00]
owns: [sound/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T06 · The market heard from five distances

## 1. Purpose

Make the location audible through continuous light rain, human voices, cooking and two distant ends pulling in and out of the mix.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. Start after T00 and use the published layout and timing. The orchestrator schedules access to the shared GPU.

## 3. Scope

Write only `sound/**` and this plan. Keep scratch in `.scratch/T06/`. Report other defects to the orchestrator.

## 4. Interfaces

Consume the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Request additions through T00.

## 5. Plan of work

M1 · Verify the five source pages and terms in §2, preserve source hashes, authors, edits and local licensed excerpts. Use the offered prepared apartment stems, the wok recording and Fupi’s music. Confirm each decodes before arranging.

M2 · Cue gradual perspective changes across cuts. Bring the pan forward near the cook, pull tyres back indoors under canvas and low-pass the music through the club wall. Keep the beat distant in the hero. Export a stereo master with predictable headroom and duration.

## 6. Validation and acceptance

Inspect isolated levels, fade tails, time alignments and the summed stereo waveform. Verify cue gain changes and stream format. Report any lack of human listening separately. Give the release owner the recording manifest.

Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T06` and record the receipt. Mark any remaining visual or listening judgements explicitly.

## 7. Idempotence and recovery

Rebuild to an empty task scratch location from a fresh process. Preserve accepted artifacts until the replacement passes. Keep failed repair counts across restarts.

## 8. Progress

- [x] 2026-12-16 · Scope drafted before production.
- [ ] Complete M1, M2 and acceptance after approval.

## 9. Surprises and discoveries

None recorded yet.

## 10. Decision log

2026-12-16 · Follow the shared clock and ownership split to allow isolated checks.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending.
