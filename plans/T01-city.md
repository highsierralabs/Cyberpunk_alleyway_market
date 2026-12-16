---
id: T01-city
title: The block, cross street and club
status: ready
depends_on: [T00]
owns: [city/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T01 · The block, cross street and club

## 1. Purpose

Give the camera two unmistakable ends to the same city block and a lived-in skyline above the counters.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. Start after T00 and use the published layout and timing. The orchestrator schedules access to the shared GPU.

## 3. Scope

Write only `city/**` and this plan. Keep scratch in `.scratch/T01/`. Report other defects to the orchestrator.

## 4. Interfaces

Consume the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Request additions through T00.

## 5. Plan of work

M1 · Build wet segmented paving, drains, patched curbs, two layered tower faces and a crossing with lane markings. Vary glazing, unit numbers, exterior services, cables, fire escapes and shutters by height. Look up from the curb and back from the high view.

M2 · Animate detailed moving vehicles with independent timing, lights and wet glints. Construct a recessed club entrance with a ribbed violet sunset, queue rails and wall fixtures. Leave the entrance projection and people to their owners.

## 6. Validation and acceptance

Inspect moving cars from both sides of the gate and club silhouette at distance. Preserve the reserved stall footprints, wide path and hero flight. Check no vehicle pops or hovers in view.

Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T01` and record the receipt. Mark any remaining visual or listening judgements explicitly.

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
