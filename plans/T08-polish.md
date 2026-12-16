---
id: T08-polish
title: Exclusive picture and sound polish
status: done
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
- [x] Complete M1, M2 and acceptance after approval.

- [x] 04:34:01 UTC · Solo start. Floor 05:19:01 and deadline 06:04:01 UTC. Captured the unchanged movie and scene, full-size frames and small gallery for comparison. No sibling work in progress.
- [x] Fresh pass confirmed the weakest view is the last three seconds above the umbrellas. A canopy hid faces at 62 s and regular bright rings competed with the group. At 42.5–46.5 s the display hid the seller’s tape and every machine read 0:31:47 under PLAY. The buyer only came into view near 38–39 s at the electronics shop. The tester decoded the whole edit, checked all transitions and rendered 499 in Blender. No playback defect, no speaker test. Also keep the final club lettering clear of the jellyfish.

- [x] 04:34–04:38 UTC · Replaced the late overhead drift with a lift past the ad then a descent toward three people at 47 m. Tried six shoulder and eye positions. The conversation now has a hot skewer, a phone and warm/cool light from the shops. Preserved the two umbrella conversations in shots 2 and 7.
- [x] Made impact glints incomplete arcs, smaller, dimmer and narrower as each ripple dies. Set the projecting jellyfish farther out toward its shop and slightly lower to clear the club wordmark from camera ten.
- [x] Widened the electronics pullback and shifted the target along the board bins to introduce the buyer earlier. Reduced and grouped four upright cases to the left so the tape exchange reads. Preserved NOVA on the upper shelf. The active deck now advances its own digit lamps once a second, the lower one says STOP and secondhand stock has varied power states.
- [x] Compared desktop and reduced proofs. Raised full plate sampling from six to nine to reduce noise under the canopies and in wet reflections. Rebuilt the set from scratch and started a separate full queue because the rain changes globally. Preserve both versions until verification.

- [x] 05:34 UTC · Separate nine-sample queue finished in 3,278.16 s. Checked 0:31:47 to 0:31:49 on the live deck at full resolution. All three members of the group at 47 m are visible as the camera descends. The club name clears the jellyfish at rest. Steam, bun, flame and diner’s bite remain in view. Kept 33 frames each before and after under task scratch. Checked all ten moves and nine final joins in reduced views and scanned native-resolution details at each location. Measured audio error unchanged. Kept the continuous mix. No other polish items left.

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

Approximately 60 minutes of solo work. Registered task-T08 passed with receipt 20261216T053353760Z-task-T08-cde20f. Reopened 2,425 objects with no unresolved image. Ten marker bindings and fixed final lens/pose passed. Maximum sampled step share across the nine dissolves was 0.076. The stereo comparison to the master returned relative squared error 0.000986. New film 91,125,411 bytes. The 320-pixel-wide thumbnails simulate small views, with no device or human speaker test.
