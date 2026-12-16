# Mercury Lane

A rainy night market in a single, continuous Blender set. The camera moves from a busy crossing past hand-painted counters and backlit tape shelves to the bass leaking through a club door. A luminous moth above the entrance ties the final view to the opening.

Status: approved by the operator, 2026-12-15 Pacific, tag cyberpunk-alleyway-market-design-1

[O] observed here · [N] carried from Cyberpunk_apartments · [W] linked source · [I] proposed or inferred. Production choices below are [I] until tested.

## 1. Overview

### What the user gets

- **A film to play offline** with a location-sensitive stereo mix, planned as ten distinct shots of eight seconds followed by a ten-second moving-world hold. Open `delivery/Mercury Lane.mp4`.
- **An editable Blender set** with the cut cameras, keyframed people, holograms, weather and traffic. Open `delivery/Mercury Lane.blend`. The final soundtrack is mixed into the MP4.
- **A private, reproducible project** with scene builders, recording credits, a shot guide, selected frames and the verification record.

### Requirements

| ID | What the viewer should experience |
|---|---|
| R1 | An outdoor market fills a block between tall buildings. Traffic passes the holographic entrance at one end and a violet synthwave nightclub closes the other. |
| R2 | Cooks work at steaming cooktops. Show food counters, merchants with bins of recognizable computer and electronic spares, and a vintage stall with VHS players and tapes. |
| R3 | Show animated patrons browsing and eating at a bar, people gathered in groups and cooks handling food. Make gestures and props readable in the shot. |
| R4 | Street-level noir combines warm pools of stall light, deep blue shadows, wet reflections, saturated neon, animated holographic ads, constant light rain, pixel textures and low-poly forms. |
| R5 | At least seven distinct eight-second shots, aiming for ten while each offers a different view. Join shots with dissolves. Include pans, arcs and zooms both ways. Finish by pulling out to look down the block from above the entrance, then hold that camera for ten more seconds with life continuing. |
| R6 | The film uses credited, publicly available sound for light rain, murmurs, cooking, passing traffic and muffled club music, changing perspective with the camera. |
| R7 | The MP4 plays offline with sound. The editable Blender file reopens with the shot sequence and motion intact. Include rebuild instructions, credits and gated delivery to the private repository. |

### Non-goals and gaps

No public release, gameplay, dialogue track, club interior tour, paid resources, account creation, global settings changes or unrelated private inputs. The existing GitHub account and Claude Code allowance are the approved services. Content inputs are original work, the offered apartment project and openly reusable sounds. The apartment folder on this machine is plural. Other local projects supply no production assets. No project licence is selected. [I] Real-time viewport speed, playback on other machines, individual listening environments and human aesthetic judgement cannot be certified here.

## 2. Tech stack

Blender Python authors real 3D motion. Node runs the build and checks. The edit stays frame-accurate at integer frame indices.

| Piece | Installed version [O] | Reason |
|---|---|---|
| Blender and embedded Python | 5.2.2 LTS, build d13f752e3b9c, Python 3.13.13 | Editable geometry, materials, animation, cameras and local Cycles renders |
| NVIDIA OptiX | RTX 4070 SUPER, driver 621.24, 12,282 MiB total | Local GPU denoising and ray-traced reflections |
| FFmpeg and ffprobe | 9.0.2 full build | Automate the five stems, encode H.264/AAC and inspect decoded media |
| Node and npm | 24.14.1 and 11.11.0 | Built-ins suffice. An offline install resolved no dependencies. |
| Git and evidence | Git for Windows 2.56.0, Git_Governance 1.1, gcg-evidence 0.4.0 | Guarded commits and observable check receipts |

### Feasibility trials before approval

[O] Ran `blender.exe -b --factory-startup --python-exit-code 1 -P .scratch/trial/benchmark.py` using the installed binary. This disposable test used the authorized apartment kit read-only. Two 65 m walls, emissive window batches, 24 colored local lights, a reflective pixel floor, 19,200 small cubes, 10,000 transparent rain streaks and a moving camera tested synchronization and reflections. Persistent Cycles at 1920×1080 with five samples, three bounces, denoising and JPEG output printed `TRIAL 0 OPTIX 5 samples 1.046 seconds`, then `0.433`, `0.419` and `0.422` seconds. The image showed pink and cyan reflections and visible streaks. The bright test grid would overwhelm the stalls. Use irregular dark bays and localized light. These are four synthetic frames without the final cast, steam or compositor, not a production time estimate.

[O] `ffprobe -v error -show_entries stream=sample_rate,channels,duration -of csv=p=0 <input>` showed 90 seconds each for the three apartment excerpts, 26.735 seconds for the wok and 154.389 for the music. A four-frame `ffmpeg` trial at 24 fps passed five audio inputs through `lowpass=f=245` on the club layer and `amix=inputs=5` into `libx264` and `aac`. Probe output was `h264, 1920x1080, 24/1, 4 frames` and `aac, 2 channels`. This establishes decoding and encoding only.

[W] Source pages checked on 15 December Pacific time. [Light rain](https://commons.wikimedia.org/wiki/File:Light_Rain_Distant_Thunder_July_5th_2016.wav), [café](https://commons.wikimedia.org/wiki/File:Cafe_ambiance.ogg), [street](https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise1.ogg), [soundofsong’s wok](https://freesound.org/people/soundofsong/sounds/679946/) and [Fupi’s Slampe](https://opengameart.org/content/slampe-synthwave-house) are marked CC0 or public domain. The latter two downloaded successfully without logging in. See the [FFmpeg filter reference](https://ffmpeg.org/ffmpeg-filters.html).

## 3. System design

One physical set and a shared clock. Read the two ends in silhouette even at thumbnail size. A line of warm lanterns threads through steel blue buildings. Sharp pink highlights trace the wet central aisle. The moth has translucent luminous wings and a warm core projected above the market wordmark. The club uses a slatted violet sun that repeats on one cassette sleeve. Each business has its own silhouette, signage, price cards and wear.

The foundation provides common construction, material, animation and framing helpers and read-only placement data. Independent departments import only that kit, their own code, Blender and built-ins. City builds the street, buildings, utility layers, club and traffic. Food and retail furnish assigned bays. Cast supplies people, held props and gestures using contact points shared with the stalls. Effects supplies projection rigs, weather, splash rings and atmosphere. Audio uses the same shot timings. Integration alone assembles those outputs, directs lights and cameras, saves native animation, renders recoverable frame sequences and makes the cut. Release packages the approved bytes. No scratch paths, external drivers requiring script permission or remote dependencies for playback.

### Proposed cut

| Start | Movement and subject | Sound in front |
|---|---|---|
| 00:00 | Rise from a reflected traffic signal as headlights sweep across a puddle. Pan up to the winged gate. | Tyres, rain |
| 00:08 | Slip beneath the projection, between shoulders and scalloped awnings. | Market voices |
| 00:16 | Arc close around a cook’s ladle, a glowing wok and a twist of steam. | Oil and spatula |
| 00:24 | Slide along bowls and seated diners. Tighten on the bite. | Murmur, counter sounds |
| 00:32 | Tilt from labeled trays of boards, coils and memory sticks to a merchant and a browser. | Voices under canvas |
| 00:40 | Push along illustrated VHS spines toward a working deck and a scan-lined CRT. | Rain on the canopy |
| 00:48 | Circle a group under umbrellas as a projected ad turns overhead. | Passing conversation |
| 00:56 | Cross the alley above the awnings between cable runs. Look down into the crowd. | Rain, lower voices |
| 01:04 | Advance toward the club queue and pulsing ribbed sun. | Low-passed beat through the door |
| 01:12 | Widen and retreat above the entrance to frame the lanterns, crowds, towers and club. | Return to the full street mix |
| 01:20–01:30 | Hold the final lens and pose as weather, figures, projections and traffic continue. | Living ambience, soft tail |

## 4. Contracts

T00 freezes `contracts/block.json` (metres, axes, footprint, bays, sight lines, counter and hand contact points), `contracts/cut.json` (ordered cue IDs, frames, timing, sound perspective and preview views) and `kit/` (geometry, texture, animation, named collections, entry points and preview helpers). All camera times use one-based Blender frames. Department entry points must be isolated, deterministic and safe to reload in a fresh process. Shared changes go through T00. The mix master, production scene and movie use paths declared by the foundation. No department imports a sibling to discover an anchor.

## 5. Quality and budgets

[I] Aim for 1080p, 24 fps, 48 kHz stereo, 2,160 unique time positions for the proposed cut. Keep the first 1,920 frames for movement and 240 for the hold. Use dissolves between all shots. Render a half-second of extra movement on each side of each eight-second boundary for a one-second dissolve centered on that boundary. Keep the full closing hold. Aim for a roughly 65 m block, over a dozen furnished bays, several distinct counters, dozens of people, and two lanes of traffic. Favor asymmetry, specific customer actions, readable faces and shop identities over filling every gap. Preserve a clean middle distance toward the club. Avoid same-phase loops, texture shimmer and blown-out lettering.

Start with modest denoised samples and persistent rendering. Time the busiest frames in final lighting before selecting samples. Render resumable chunks to ignored scratch and retain a local full-resolution master. Target a comfortable margin below 100 MiB per tracked file with compressed native scenes and efficient encoding. If needed use lossless split transport with verified reconstruction to keep the original local deliverables intact. Avoid paid storage. All numerical targets here beyond requested timings are adjustable.

## 6. Verification

[I] On this Windows host, inspect actual outputs. Each case below reads a named artifact through a reporting check registered with the harness, except the listed visual inspections. Receipts are evidence of measurements only.

| ID | Evidence and subject | What still needs inspection |
|---|---|---|
| R1 | Manual only. Examine the entrance, high crossing, club and hero on a decoded contact sheet plus full-size frames. No receipt. | Reject a disconnected block, a hidden end or no passing vehicle. |
| R2 | Manual only. Look at full-resolution cook, electronics and tape views with their surrounding frames. No receipt. | The cooktop, specific spare parts and VHS decks and tapes must read as such without the guide. |
| R3 | Blender case on the shipped scene samples independent changes in cast pose over time. | Check decoded gesture sequences for recognizable eating, cooking, browsing, groups and hand contacts. Transforms alone cannot show this. |
| R4 | Film case decodes pixels during the parked camera hold and checks for moving detail above compression noise. | Inspect scene-wide rain, texture scale, wet reflections, luminous ads, legibility and motion at desktop and phone-like sizes. |
| R5 | Scene case samples camera assignment, pose and lens over the timeline. Film case reads duration, frame count and representative decoded pictures across each move and every dissolve midpoint. | Inspect transition strips for blended views on all nine joins. Check shot variety, smoothness, framing, absence of occlusion and pullback to the specified view. Compare against a deliberately frozen copy. |
| R6 | Audio case decodes the muxed track and compares it with the timed master, checking channels, level and continuity. Source verification covers all five stems. | Inspect stem cues, filtering and mix balance. No human listening test or speaker-specific claim. |
| R7 | Reopen the delivery scene in clean Blender and check for missing media. Decode the actual film with FFmpeg. Check package hashes, docs links, gate and private remote state. | A fresh tester uses a separate production copy. Other hosts and players remain untested. |

Run `node scripts/gcg-evidence.mjs run gate` for plan ownership, tooling, assemble checks and bounded smoke tests. Until T00, run `node scripts/plans-check.mjs --unowned`. Separate release checks use `node scripts/gcg-evidence.mjs run scene`, `run film` and `run package` on delivered files. Release also requires the orchestrator’s recorded inspections, the fresh tester and the agreed review. Keep every retry, skip or fallback visible. Observe-mode assessment does not grant approval.

Full budget per the workflow. At most three cases per commitment plus repair reproductions, ten minutes per gate, one fault per distinct output path up to twelve, and check-only effort capped at half the production effort. Set deadlines before each unit. Demonstrate failure of each new case. Test a passing copy before planting faults in copies outside the tree. Test actual picture, timing, sound and reopening paths. For judgements use full frames and reduced contact sheets instead of attempting to classify style. Maintain an exclusive polish pass with the workflow’s 45-minute floor and 90-minute deadline, ending earlier only if no actionable issues remain after inspection.

## 7. What is agreed

**Publication amendment.** On 2026-12-16 the operator authorized public GitHub distribution under the MIT License. This supersedes the private release and licensing limits of the original build. Source recordings retain their existing terms.

Approved by the operator on 2026-12-15 Pacific (tag `cyberpunk-alleyway-market-design-1`). Only the following rows require approval to change. Other choices can move with a reason recorded in §9.

| Id | Agreed | Where |
|---|---|---|
| A1 | Deliver the editable Blender scene, offline film and documented project meeting R1–R7. | §1 |
| A2 | Use street-level noir and end above the entrance looking down the block. | §§1, 3 |
| A3 | Use Blender for one animated 3D set and FFmpeg for the stereo film. | §§2–3 |
| A4 | Use original work, approved apartment resources and public audio. No public release, paid assets or unrelated private files. | §1 |
| A5 | Use workspace Git_Governance, parallel Codex workers, the evidence harness and private GitHub milestone and tag pushes. | §§6, 8 |
| A6 | Full mode with no named ceiling. One review, confirmation if changed and one extra repair and confirmation only for a remaining blocker. | §6 |
| A7 | Claude Code sends selected design, contracts, source, tests and preview frames to Anthropic for review by `claude-opus-5-5`. | §6 |

## 8. Task decomposition

| Plan | Work and owned paths | Needs |
|---|---|---|
| T00 | Toolkit, contracts, scripts, tests, package manifests and toolchain lock | — |
| T01 | City and street in `city/` | T00 |
| T02 | Food stalls in `food/` | T00 |
| T03 | Cast and action in `cast/` | T00 |
| T04 | Parts and tapes in `retail/` | T00 |
| T05 | Holograms and weather in `effects/` | T00 |
| T06 | Recordings, mix and provenance in `sound/` | T00 |
| T07 | Cameras, lights, assembly, edit and integrated candidate in `production/` and scratch | T01–T06 |
| T08 | Exclusive polish, no product path ownership | T07 |
| T09 | `delivery/`, README, build guide, screenshots and notices | T08 |

T00 alone → T01–03 in parallel → T04–06 in parallel → T07 → fresh production test → T08 alone → review and bounded fixes → T09 → release checks. Workers share only the fixed kit, clocks and layout. RUN owns design, governance, the evidence contract and retained receipts.

## 9. Decision log

| Id | Choice and reason |
|---|---|
| D-01 | Use the offered plural apartment repository as a read-only source of modeling methods and existing field excerpts. Build a new block around a moth motif. The other market repository supplies no assets or code. |
| D-02 | Render in a separate local Blender process for repeatability and isolation from the interactive session. Choose Cycles for wet reflections after the trial in §2. |
| D-03 | Choose ten movements and a separate live hold. The operator ratified dissolves before approval. The edit overlaps extra animated frames to keep the eight-second rhythm. No still-frame zooms. |
| D-04 | Put sound in the film. The editable scene contains its cameras and movement independent of the edit and external audio files. |
| D-05 | Use prepared CC0 or public-domain recordings with changing gain and frequency response. Keep the club behind a wall throughout. |

## 10. Open risks

| Risk | Mitigation |
|---|---|
| Packed geometry slows synchronization or exhausts memory | Batch static detail by material, instance repeated props, benchmark a dense shot first and keep frame checkpoints. |
| Neon and steam mask the human action | Check moving close-ups first. Separate heads and hands from bright signs with negative space and rim light. |
| A pullback intersects the gate or loses the crowd | Reserve the final camera path and inspect its start, middle, end and hold before final rendering. |
| Look or sound changes across cuts | One palette, reference shots, staggered cycles, continuous ambience and smooth cue transitions. |
| Media size or source availability | Verify hashes and permission records, keep the five usable sources, test packaging before release. |
