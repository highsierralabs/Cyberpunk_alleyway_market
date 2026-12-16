---
id: T03-cast
title: Vendors, diners and a crowd
status: done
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
- [x] 2026-12-16 · Read the ownership, kit, cut, block and contact instructions. Confirmed W2 and E2 handle grips and W1 and W5 seats with Kitchens.
- [x] 2026-12-16 · M1. Cook and five seated performances built. Inspected W2 at 470, 480 and 510, stool fit at 593 and E2 approach, bite and withdrawal at 610, 625, 638, 650 and 690. See the proxy studies in task scratch.
- [x] 2026-12-16 · M2. Added all fourteen vendors, five seated diners, five browsers, six takeout customers, four groups of three, seven people outside Umbra and eight walking commuters.
- [x] 2026-12-16 · Inspected isolated poses, reran the default previews after refinements, completed the registered task check and stopped the batch sessions.

## 9. Surprises and discoveries

The E2 preview camera sees the near arm over the lips. One staging adjustment switched the working hand and moved the study camera between stools, exposing the noodle pickup and contact at frame 650. Shared camera coordinates with the director. The group study also revealed a shaft in front of a face and an identical outfit directly behind a speaker. Changed the grip side and garment assignments, then verified both in the next render. No unsuccessful repair attempts or governance incidents.

## 10. Decision log

2026-12-16 · Use the approved apartment faceted head, shoe and finger primitives as a starting point. Batch meshes per moving part and key the solved limb and prop transforms natively. This keeps the cast editable without baking a complete duplicate body for every pose.

2026-12-16 · Work deadline 03:58 UTC. First inspect the close actions against contract proxies, then check groups and far poses. Actual food, retail obstructions and lighting remain integrated checks.

2026-12-16 · The retail contact agreement puts the W3 fingertip at about (−3.44, 24.44, 1.17) and an E4 tape at (3.45, 33.8, 1.28). The retail department leaves these positions accessible.

2026-12-16 · Use separate cycles for gait and eye blinks. The walkers follow two straight routes joined by rounded turns inside the block. Retain an open approach to Umbra and keep the camera side of the E2 bite clear. Keyed forearms carry the cook, eat and browse role tags.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

2026-12-16 · The final isolated build produced 787 objects in 1.89 seconds. The registered command `node scripts/gcg-evidence.mjs run task-T03` exited 0. Receipt `.gcg/runs/20261216T033534143Z-task-T03-15e606/receipt.json` follows normalization of the last line endings to LF. The earlier pass at `.gcg/runs/20261216T033456798Z-task-T03-d2c89a/receipt.json` predates that whitespace change. The check builds the module and samples the scene at frames 390 and 1631. It does not judge contact or the final edit.

Inspected the default task previews at frames 480, 672 and 1248. Additional isolated studies show W2 stirring and tipping the scoop at 397, 418, 456, 509 and 524, separate lacquer sticks carrying noodles to the middle diner's mouth at 648, W3 pointing at 836, the E4 cassette at 1022 and 1095, and conversation and umbrella silhouettes at 1160, 1224, 1248 and 1341. Checked the entrance and queue at 233, 341 and 1620, and a passing walk at 462, 468, 474 and 480. The trajectories use continuous distance and do not reset. A preliminary cast-only sample every five frames found a minimum separation of 0.667 m between a walker root and any other person. It measures centers only.

The preview at 672 is behind the diners. Supplied a counter-side camera and bite timing to production. Isolated close studies used proxy counters, seats and bowls. Actual layout, steam, moving cameras, possible small clothing intersections and decoded motion remain integrated judgements. No shared contracts changed. All scratch output stays under the task's ignored directory.
