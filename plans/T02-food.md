---
id: T02-food
title: Kitchens under canvas
status: draft
depends_on: [T00]
owns: [food/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T02 · Kitchens under canvas

## 1. Purpose

Make the night market smell of broth and hot oil through visible food preparation, steam and inviting counters.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. Start after T00 and use the published layout and timing. The orchestrator schedules access to the shared GPU.

## 3. Scope

Write only `food/**` and this plan. Keep scratch in `.scratch/T02/`. Report other defects to the orchestrator.

## 4. Interfaces

Consume the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Request additions through T00.

## 5. Plan of work

M1 · Build the close wok kitchen and noodle bar to the contact points. Model curved woks, burner rings, distinct ingredients, sauce bottles, order slips and detailed bowls. Leave held objects to cast. Animate a layered translucent curl above the heat. Test the tightest action first.

M2 · Populate all food bays with differing specialties, menus, hanging lights, fabrics, stools, low storage and use marks. Keep sign planes readable from the busy aisle.

## 6. Validation and acceptance

Inspect a cook’s view, customer view and high angle. Recognizable food and a clear cooktop must survive the steam. Check moving steam samples and confirm the reserved people and utensils will fit.

Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T02` and record the receipt. Mark any remaining visual or listening judgements explicitly.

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
