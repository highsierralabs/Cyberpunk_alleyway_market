---
id: T00-foundation
title: Foundation and common clock
status: done
depends_on: []
owns: [scripts/**, kit/**, contracts/**, tests/**, package.json, package-lock.json, toolchain.lock.json]
reads: [architecture.md, AGENTS.md]
updated: 2026-12-16
---

# T00 · Foundation and common clock

## 1. Purpose

Give every artist the same scale, lighting test, contact points, scene clock and recoverable build commands.

## 2. Context and orientation

Read the design’s proposed cut in §3, requirements in §1 and evidence obligations in §6. The read-only apartment kit and the four-frame feasibility trial establish a starting point.

## 3. Scope

Write only `scripts/**`, `kit/**`, `contracts/**`, `tests/**`, `package.json`, `package-lock.json`, `toolchain.lock.json` and this plan. Keep scratch in `.scratch/T00/`. Report other defects to the orchestrator.

## 4. Interfaces

Define the shared spatial and timing interfaces in `contracts/block.json` and `contracts/cut.json` and the kit API described in §4. Freeze the public surface before the first wave.

## 5. Plan of work

M1 · Freeze the spatial contract. Mark opposite curbs, projection volume, service bays, customer and vendor hands, sight lines, half-second dissolve handles, stool heights and weather exclusions. Show the hardest food handoff and last camera path with a proxy render. Provide shared material, shape, batching, camera, loop and label helpers. Credit any adapted apartment kit code.

M2 · Add isolated preview and task commands, the wave gate and artifact checks. Separate input sets, keep qualification text, and exercise a good and a broken fixture. Register scene, film, package, gate and each task with the orchestrator. Prove all cases can fail by integration.

## 6. Validation and acceptance

A clean isolated fixture renders from scratch. Run ownership, task, gate and available build commands. Record which production steps await content. Check report subjects and input sets against §6. Keep a fault ledger here.

Run `node scripts/task.mjs T00` before registration. Once registered, require exit 0 from `node scripts/gcg-evidence.mjs run task-T00` and record the receipt. Mark any remaining visual or listening judgements explicitly.

## 7. Idempotence and recovery

Rebuild to an empty task scratch location from a fresh process. Preserve accepted artifacts until the replacement passes. Keep failed repair counts across restarts.

## 8. Progress

- [x] 2026-12-16 · Scope drafted before production. Toolchain pinned and planning scripts copied.
- [x] Complete M1, M2 and acceptance after approval.

- [x] 03:10 UTC · Built and inspected the isolated wok and gate. A first hero framing masked the whole block. Raising the eye to 13.7 m cleared the view. Before registration, the task and gate rejected an incorrectly transcribed plan-tool digest. Matched both scripts to the installed bytes and regenerated that pin. Task and fixture gate passed in 3.3 s.
- [x] 03:11 UTC · Added checks for native camera and pose motion, decoded film, distributed transitions, audio and release packaging. Full verification awaits production media. Check authoring deadline for this unit is 03:18 UTC. No failed product repairs.

- [x] 03:12 UTC · Registered check task-T00 passed, receipt 20261216T031206766Z-task-T00-812bda. Plans and gate exercised. Only downstream production can supply real release artifacts.

- [x] 03:38 UTC · T04 control passed on a private archive copy outside the tree. Replacing only the retail builder there with an empty function rejected the missing mesh output, exit 1. After the worker wave, corrected one direction in the guide. A camera facing −X has +Y to its right. No layout value or API changed.

- [x] 04:29 UTC · Reopened the existing timing case. The first spacing missed a 131-frame freeze in the middle of the second move. Check once per second within each move. The initial hard-join mutation also added 204 frames from a retained timestamp, so reset its timestamps before judging that result.

## 9. Surprises and discoveries

A high viewing angle clears the gate. Keep flight near the center and well above 7.6 m at the entrance.

## 10. Decision log

2026-12-16 · Follow the shared clock and ownership split to allow isolated checks.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Foundation and isolated previews work. Cut and contact contracts frozen. All eight end-use cases rejected their corresponding faults on disposable media. The spatial judgements in R1 and R2 still rest on inspection.

### Fault ledger

All planted faults used throwaway copies outside the repository. Controls ran first. These are demonstrations of sensitivity, separate from the receipts on the delivered product.

| Path | Fault | Expected | Observed | Still needs inspection |
|---|---|---|---|---|
| R2 module construction | Empty retail entry point in isolated archive | T04 module execution | Passed before, then exit 1 on missing meshes | Recognizable goods in picture |
| R3 native gestures | Clear animation on the cooks’ forearms and ancestors, leave role markers and scene intact | actions | Five samples became one. Exit 1, other cases passed | Contacts and visibility |
| R5 native lens | Add a 3 mm lens change at 2048 without disturbing markers | cameras | Exit 1. Detected departure at 1921, other cases passed | How the pullback feels |
| R7 file portability | Connect a missing external palette map to a material in a saved scene | reopen | Exit 1 on the unresolved image only | Other Blender versions |
| R1 traffic in the rendered image | Black out the lower part of the street shot | Manual R1 view | All automatic film cases passed. At 3 seconds I saw the crossing and vehicles completely masked | Other obscured frames |
| R2 displayed stock | Hide the display surfaces at the VHS stand | Manual R2 view | All automatic film cases passed. At 44 seconds only top shelves and the top of the CRT remained | Small-component legibility |
| R4 moving world | Clone the 80-second endpoint for the entire hold | motion | Exit 1. Three of four measured changes near zero | What produced visible change |
| R5 moving shot | Repeat decoded frame index 230 through 360 at normal cadence | timing | Old sample pair passed. After moving to six internal one-second pairs the minimum was 0.00 and exit 1. Clean minimum 26.22 | Shorter interruptions, direction and composition |
| R5 transition | Replace first blend with a single step | dissolves | Rebuilt the mutant with 2,160 frames after an extra timestamp offset. Largest change fraction 0.948, exit 1 on this case only | Type of gradual transition |
| R6 audible program | Preserve the AAC stream and encode silence | stereo | Exit 1 on audio only | Listener judgement |
| R7 integrity | Alter one scene hash in an isolated media package with local guide fixtures | bundle | Passed first and rejected only the scene afterwards, exit 1 | Accuracy of text and final links |

The media and scene controls were the first integrated candidate, with the same inspectors as the release. Checked before review. Eleven planted faults including one module fixture. The first timing sample spacing was a check defect, repaired before acceptance. No product repair. Inspection of actual final galleries and guide links remains a release task.
