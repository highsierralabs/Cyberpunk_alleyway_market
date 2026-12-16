---
id: T02-food
title: Kitchens under canvas
status: done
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
- [x] 2026-12-16 · Read the frozen placement and cut contracts and checked the staging driver. Agreed grip positions with T03. Work deadline 03:50 UTC.
- [x] M1 · 2026-12-16 03:21 UTC. Built and inspected both featured kitchen interiors with `node scripts/build.mjs preview T02 481 1280`. The glazed bowls, egg, nori, simmering pan, crock, ticket slips and three bands of soft steam read at 1280 × 720. Sent both scratch paths to RUN.
- [x] M2 · 2026-12-16 03:28 UTC. Inspected all nine storefronts, front and elevated angles, individual specialties and high crossing `view08-f1380.png`. Blender showed 654,133 triangles and 61.2 MiB scene memory in the isolated study before silhouette refinements. Final lettering and outline polish remains in acceptance.
- [x] Acceptance · 2026-12-16 03:32 UTC. Checked four W2 motion samples, the nine front studies, both standard closeups and the high crossing. The registered check exited 0. No worker processes left running.

## 9. Surprises and discoveries

2026-12-16 · An upright camera facing west has +Y to screen right by the cross product of its view and up vectors. The prose in the contract README describes the opposite. Reported to RUN and using the physical inward normals for lettering. All coordinate anchors remain as published.

2026-12-16 03:21 UTC · The default shot 4 angle aligns the center bowl and bright gas flame. Advised RUN to try a more elevated frontal view during the move. The first preview also showed a handle ferrule protruding inside the pan. Seat its collar on the outer lip and reduce the flame intensity. No failed repairs.

2026-12-16 03:28 UTC · The rotated wok and ramen table views show the ferrule seated and the burner separated from the food. Compared the plume profiles at 389, 408, 430 and 457. Wisps reach changing left and right extremes while the pan remains visible. Front views show insufficient clearance between the MOON BOWL mark and M, a few menus crossing the bottom of a paper lamp and too much similarity in rooftop outlines.

2026-12-16 03:31 UTC · A second set of all nine front studies shows the new spacing around the name, visible menu headings and separate silhouettes for letter boxes, slanted panels, round-ended signs and ridge signs. Increased clearance at both ends of long subtitles after seeing the DUMPLINGS line crowd the trim. No failed repairs or incidents.

## 10. Decision log

2026-12-16 · Follow the shared clock and ownership split to allow isolated checks.

2026-12-16 · Place each handle grip at (side × 4.11, bay.y + 0.47, 1.25) and end it at (side × 4.157, bay.y + 0.57, 1.273), radius 0.026. Offset both by another 0.72 m in Y for E2. W1 and W5 use E2 bowl depth and rim height at their single reserved diner stations. This lets T03 animate the off-hand and seated contacts independently.

2026-12-16 · Batch by editable assembly and material slot. Drive steam from native relative shape keys on crossed ribbons with a feathered vertex-density field and transparent additive light. This avoids opaque sampling artifacts at eight preview samples and needs no per-frame Python.

2026-12-16 · Use house-specific food, tile marks and outlines to separate the stalls. Keep cameras and test fill in scratch. T07 can use the oblique W2 view and higher E2 table study to frame the final hands.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

2026-12-16 · All nine food bays have house marks, stock, menus, scalloped fabric, practical lights, kitchens and animated vapor. W1 and W5 each have one seated place. E2 has three. The largest observed absolute Y offset among static mesh vertices was 3.248 m. Maximum observed static mesh height was 4.240 m. Seat edges project inside the counter envelope at the reserved marks. W2 uses the shared wok radius and food height. E2 uses the vendor offset and the published bowl coordinates.

The isolated `node scripts/gcg-evidence.mjs run task-T02` process returned 0. Receipt `.gcg/runs/20261216T033227508Z-task-T02-8637fc/receipt.json`. It built 308 objects in 1.56 seconds and the shared driver stepped through frames 390 and 1631. This process check establishes successful execution. RUN owns the separate broken-copy test of the shared check.

Visual evidence in `.scratch/T02/` includes `view03-f0480.png`, `view04-f0672.png`, `view08-f1440.png`, `new-front-*.png`, `new-e2-table.png`, `new-w2-angle.png` and `steam-*.png`. The W2 view shows steam above a distinct rim and separate gas jets. The E2 view shows the egg, soup, nori, glazed bowls and lamp row. The elevated view shows the side signs, flues, awnings and grill trays. All are isolated studies with temporary lighting. Actual hands, lifted food and face occlusion require T07 inspection with T03 and final lighting. In particular, avoid holding the low shot 4 alignment of the central bowl against its background flame. No contract change.
