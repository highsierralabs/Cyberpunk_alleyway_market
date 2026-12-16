---
id: T06-sound
title: The market heard from five distances
status: done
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
- [x] Complete M1, M2 and acceptance after approval.

- [x] 03:13–03:15 UTC · Five files checked against recording pages and stored with author, terms, source and hashes. Four sections of the wok overlap smoothly. Two street excerpts carry directional passes. Tested full decode and inspected stereo waveform and cue levels.
- [x] 03:15 UTC · task-T06 passed with 20261216T031503663Z-task-T06-0046a6. Midpoint high-frequency energy peaks in the wok shot (8 s band summaries above 5.5 kHz, −31.1 dB). Club shot reaches −22.1 dB in the double 160 Hz low-pass measurement vs −38 dB at VHS. Those are mixed signals, not isolated sources.

## 9. Surprises and discoveries

The strongest pass in the street excerpt starts near 29 seconds. It now crosses the opening image with a moving stereo pan.

## 10. Decision log

2026-12-16 · Smooth raised-cosine transitions lead picture changes. The distant club is filtered in two bands and gains low mids near its entrance.

2026-12-16 · Follow the shared clock and ownership split to allow isolated checks.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

A 90.000 s, 48 kHz stereo FLAC with integrated loudness −19.7 LUFS and measured true peak −2.0 dBFS. No human speaker test. Final AAC comparison remains with T07.
