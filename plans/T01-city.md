---
id: T01-city
title: The block, cross street and club
status: done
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
- [x] 2026-12-16 03:14 UTC · Began approved build after reading T00 contracts and kit. The work deadline is 03:50 UTC.
- [x] 2026-12-16 03:25 UTC · Built both milestones. The first T01 preview produced 236 objects and three frames in a separate factory process.
- [x] 2026-12-16 03:26 UTC · Inspected additional reverse, roof, street, balcony and club views without the preview fill. The slats and two sign faces need clearer separation.
- [x] 2026-12-16 03:33 UTC · Separated both signs from cables and stairs, darkened the sunset substrate, checked ground contact and raised six intruding sets of brackets above the shop envelope.
- [x] 2026-12-16 03:35 UTC · Reviewed the finished isolated views, reran the placement readout after the corner details and passed the registered check. No worker processes left running.

## 9. Surprises and discoveries

The stock high frame looks above the crossing. The three-quarter view from the street crops a car at frame 96. The orchestration team has the lane timings for framing. Initial slats washed toward white. A service wire crossed the 24 mark and a fire escape crossed the inn moon. No build failures occurred.

During street detailing, a repeated editing pattern temporarily placed a duplicate bus office at several balcony sites. The unexpected increase in object count revealed it before acceptance. Removed the extra call and verified one bus label at the west corner. The first placement readout also caught six bays with low support brackets and a maximum sampled tire gap of 2.81 mm from the polygonal tread. Raised the lower bracket anchors and seated the wheels by 4 mm. These local findings were resolved on the first targeted adjustment. Zero failed repairs and no shared files affected.

## 10. Decision log

2026-12-16 · Follow the shared clock and ownership split to allow isolated checks. Group static parts by building and use native animation for wheel rotation, car positions and club pulses. Keep all overhead utility lines above the published flight envelope.

2026-12-16 03:26 UTC · Keep the club mark below 6 m and use real slat gaps so the disc can read in the contract view. Use loops of 288 frames westbound and 246 eastbound. Reset vehicles more than 41 m away from the crossing. Keep the sidewalk level within 2 mm of the contract floor, with road 117 mm below it. Shared these elevations for the rain splash handoff.

2026-12-16 03:34 UTC · Articulate the crossing with separate transit, drinks and stereo fronts. Give the two entrance towers different service hardware. Keep the street lights concentrated near the crossing. The isolated city uses 243 objects with 192,237 mesh polygons. This count excludes temporary cameras and preview lighting.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

- [O] `node scripts/gcg-evidence.mjs run task-T01` exited 0. Receipt `20261216T033453938Z-task-T01-00db13`. Blender reported 243 city objects and a 0.92 s module build. This existing process check establishes clean execution only. No new harness case was added.
- [O] Reviewed `node scripts/build.mjs preview T01` frames 96, 1632 and 1824. The cab passes the corner, the violet sun has eight visible bands and the high silhouette keeps both blade signs clear. The wet walk breaks the reflected colors into patches. Read the car, crossing and opposite stores from the reverse side, plus the sloped curb view, high wire view, fire escape, close club doorway and alternative high view in the isolated inspection renders.
- [O] The final Blender readout found zero static mesh face bounding boxes intersecting the 14 reserved bays above the pavement, the open aisle, the camera corridor and a gate proxy. It also found no overlapping text bounds there. Sampled wheel treads seated 1.19–4 mm below the asphalt plane on the inspected frames. From frames 149 to 155 the two central vehicles moved in opposite directions without a position jump. At frames 6 and 16 the club wash read 180.0 and 294.3 W.
- [I] Traffic loops wrap outside the isolated camera views. The finished cut still needs integrated inspection of moving cars, sight lines around people and awnings, rain, glow and the full camera moves. Frame 96 crops the lower taxi in the stock view, and the stock high camera excludes the road. The orchestrator has wider staging suggestions. No remaining T01 blocker.
