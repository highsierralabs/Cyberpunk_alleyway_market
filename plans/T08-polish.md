---
id: T08-polish
title: Exclusive picture and sound polish
status: draft
depends_on: [T07]
owns: []
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T08 · Exclusive picture and sound polish

## 1. Purpose

Resolve the weakest frames first and keep expressive details clear at both large and small viewing sizes.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. Start after T07 and use the published layout and timing. The orchestrator schedules access to the shared GPU.

## 3. Scope

Only this plan is owned. The exclusive polish pass may make scoped presentation changes under the workflow rules. Keep scratch in `.scratch/T08/`. Report other defects to the orchestrator.

## 4. Interfaces

Consume the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Request additions through T00.

## 5. Plan of work

M1 · Maintain the list from the first preview including frame references, tester observations, contact errors and mix cues. Work alone after the newcomer pass. Review production stills at desktop and phone-like sizes. Record the start time and deadline.

M2 · Adjust framing, light, motion, styling, visual detail and mix within existing contracts. Keep before and after frames. Return other defects to their owners. Log each decision and every item left with its reason. Preserve the 45–90 minute window under §6.

## 6. Validation and acceptance

Inspect the weakest view again and all ten moves. Confirm no new obstruction or abrupt cut and check camera lock through the hold. Run the gate before review. Change no threshold, interface or requirement.

Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T08` and record the receipt. Mark any remaining visual or listening judgements explicitly.

## 7. Idempotence and recovery

Rebuild to an empty task scratch location from a fresh process. Preserve accepted artifacts until the replacement passes. Keep failed repair counts across restarts.

## 8. Progress

- [x] 2026-12-16 · Scope drafted before production.
- [ ] Complete M1, M2 and acceptance after approval.

## 9. Surprises and discoveries

- First integrated proof, `.scratch/T00/rough/setA.jpg` and revision. The final composition looks down the block with the gate clear. Keep the club separated from the top edge. Inspect the landing at 1920 and the lit windows relative to the foreground.
- At the tape counter in `.scratch/T00/revision/revis.jpg` one illustrated sleeve hides some of the merchant’s hands. Lower it or shift the rack if this persists in the production frames. Ensure the CRT and buyer each have screen time.
- In the umbrella view the faces initially disappeared under the canopies. Warm and cool reflected shop light in the test restored them. Check it with the finished cast, including any walkers at frame edges.
- The first flight over the roofs should feature the pulsing jellyfish before revealing the canopy patterns and groups below. Check that the change in viewing angle feels intentional.
- Check the late kitchen close-up against the first provisional plate to avoid clipping the tall bun or the flame.

## 10. Decision log

2026-12-16 · Rank issues by visible impact and preserve before and after comparisons.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending.
