---
id: T03-cast
title: Vendors, diners and a crowd
status: ready
depends_on: [T00]
owns: [cast/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T03 · Vendors, diners and a crowd

## 1. Purpose

Let viewers follow a cook’s hand, a diner’s bite and the exchange between a vendor and customer. Give the crowd faces, occupations and different rhythms.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. Start after T00 and use the published layout and timing. The orchestrator schedules access to the shared GPU.

## 3. Scope

Write only `cast/**` and this plan. Keep scratch in `.scratch/T03/`. Report other defects to the orchestrator.

## 4. Interfaces

Consume the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Request additions through T00.

## 5. Plan of work

M1 · Prototype the cook and a seated eater against the contracted counter contacts. Shape articulated limbs and hands around the tool. Add readable eyes, hair shapes, layered clothing and personal details. Check approach, action and recovery in profile.

M2 · Fill the remaining vendors, browsers, queue and groups. Stagger gestures, turns, umbrellas and walking paths. Keep clear of the gate, traffic and camera. Use native animation and efficient background instances.

## 6. Validation and acceptance

Inspect pose strips from close and far. Elbows, bites and held props should track, seat heights should fit and no walk should reset in sight. Record any contact needing the integrated view.

Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T03` and record the receipt. Mark any remaining visual or listening judgements explicitly.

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
