# Making Mercury Lane

[Watch the film](../delivery/Mercury%20Lane.mp4) · [Open the set](../delivery/Mercury%20Lane.blend) · [Recording credits](../THIRD_PARTY.md) · [File hashes](../delivery/index.json)

The [design](../architecture.md) sets out the brief. [Working conventions](../AGENTS.md), [department plans](../plans/README.md) and the [run log](RUN_LOG.md) record how the project came together.

## How it was built

One metre in the model represents a metre on the street. The two towers face each other across a lane that runs from the curb at Y = 0 to the club at Y = 64. The alley has seven paired shop positions. Each side has its own canvas, signs, lighting and service equipment. Articulated characters reach for props using the same counter and seat heights as the stall builders.

Blender 5.2.2 LTS with bundled Python 3.13.13 creates the set and renders it with Cycles. Faceted geometry, quantized color patches, graphic silhouettes, scan lines and emissive edges give details a consistent scale. A mist pass cools the far end. Two glow sizes separate the bright tubes from the humid air. The film used nine samples per pixel, three bounces, a fixed seed, denoising and a persistent OptiX scene on an RTX 4070 SUPER. The final plate run took about 55 minutes on this machine.

The [shot clock](../contracts/cut.json) defines 192 frames per move at 24 fps. Its static views are department preview angles. [Direction](../production/direction.py) supplies the final paths. Each camera records another 12 frames on each side of a join. Adjacent renders of the same instant share the world clock. The editor overlaps 24 images per join, starting at 7.5 seconds and every eight seconds thereafter. That turns 2,376 renders into 2,160 film frames. After reaching the final pose on frame 1920 the camera remains still for 240 more. The cars continue below the camera, out of frame, as the street grows louder again.

The [sound session](../sound/mix.mjs) uses five recordings at different distances. The wok comes forward at 16 seconds. By the club the low frequencies of the music carry through the wall. The camera dissolves sit within continuous gain changes. The 48 kHz stereo master measured −19.7 LUFS integrated with a true peak of −2.0 dBFS.

### Rebuilding from this repository

Use PowerShell at the repository root. The tested installation had Node 24.14.1, npm 11.11.0, FFmpeg and ffprobe 9.0.2, Git and the standard Windows Blender 5.2 executable below. There are no npm dependencies. Keep the supplied sources and recordings. No download or apartment checkout is needed to regenerate the media. The Git hooks can be enabled in a clone with `git config core.hooksPath .githooks`.

```powershell
$blender = Join-Path $env:ProgramFiles 'Blender Foundation\Blender 5.2\blender.exe'
node scripts/plans-check.mjs --unowned
node scripts/build.mjs fixture
node scripts/build.mjs preview T02
node sound/mix.mjs
node scripts/build.mjs production
$scene = '.scratch/T07/Mercury Lane.blend'
& $blender -b --factory-startup $scene --python-exit-code 1 -P production/render.py -- study
& $blender -b --factory-startup $scene --python-exit-code 1 -P production/render.py -- full
node production/edit.mjs
node scripts/gcg-evidence.mjs run task-T08
```

Stop at an error. The sound command regenerates the tracked master, so use a working copy. The production build writes a new native file in `.scratch/T07/`. Study produces three small frames per camera. Full writes quality-97 JPEG sequences keyed by scene, renderer and clock. Running that same full command again resumes the unchanged queue. A new scene hash starts a fresh queue. The editor checks the frame range and writes `.scratch/T07/Mercury Lane.mp4`. It maps the master to stereo AAC and uses H.264 with BT.709 signaling. The two scratch files are separate from the checked-in release.

Use the stable references in [tests/joins.json](../tests/joins.json) to check this edit. After intentionally changing the cinematography, inspect and accept both sides of each new join before running `node tests/reference.mjs` to regenerate those tiny luminance grids from the original plates. A release requires copying the accepted pair to `delivery/`, updating its SHA-256 index for both files and the master, and recapturing the stills and GIF.

## What was checked, and what was not

Run the following in order against the **delivered** files. The final status command only reads evidence.

```powershell
node scripts/gcg-evidence.mjs run gate
node scripts/gcg-evidence.mjs run scene
node scripts/gcg-evidence.mjs run film
node scripts/gcg-evidence.mjs run package
node scripts/gcg-evidence.mjs status
```

- **Gate.** Plan ownership, timing and layout invariants, tool pins, fresh construction of five visual departments, sound source hashes and decode, edit syntax and the package check. The process receipt establishes an exit code.
- **Scene.** Reopen with factory settings and auto-execution disabled. Check unresolved image paths, camera markers and switching, lens and pose during the hold, and distinct transformed points for each of nine cooking, five eating and seven browsing limbs. This tests change over sampled times. The gestures and contacts are visual judgements.
- **Film.** Decode every frame, check dimensions, rate and duration, then sample changes within each shot and during the hold. Test how change is distributed around each join. Compare the decoded midpoint against a half mix of the independently rendered camera views at that instant. The mean absolute residual divided by camera difference must be below 0.23. On the accepted edit these ratios ranged from 0.044 to 0.065. Compare decoded stereo with the lossless master and check for silent seconds.
- **Package.** Verify local Markdown paths, inventory hashes and the size limit for each indexed file. The [run log](RUN_LOG.md#closeout) describes the evidence. `docs/verification/cyberpunk-alleyway-market-v1.0.0/` retains the release assessment and its receipts. The evidence harness operates in observe mode. It grants no approval.
- **Deliberate faults.** On copies outside the project, clean controls passed before changes. Frozen limbs, a creeping lens, a missing texture, a held shot, a still ending, a hard join, a substituted camera, silence and a bad hash exposed different failure modes. Blacking out the crossing or the goods passed automatic film checks and failed the planned visual inspection. The [fault ledger](../plans/T00-foundation.md#fault-ledger) records what each experiment can show.
- **Independent use.** A separate tester saw only the pre-polish production files, decoded the film, sampled every half second and rendered the cook at frame 499. That pass led to a lower tape display, an advancing deck, more time for the electronics buyer and a new overhead descent. After the final render I inspected all ten sequences, the nine joins and the parked view in full-resolution details and smaller contact sheets.
- **Review.** Claude Code reported `claude-opus-5-5` in a discovery review and a focused confirmation. Its read-only packets included selected project files and a film contact sheet in the first round. The reviewer could not execute Blender or play the film. We confirmed two discrepancies in the staging notes and two gaps in the pose and dissolve checks. All four were addressed and confirmed. A separate suggestion about script permissions did not reproduce. In Blender 5.2.2 with auto-execution disabled, the moving rain, ripple weights, bubbles and TV scan bar changed without an execution failure. The last camera intentionally leaves traffic below frame. A follow-up timing question was settled by comparing the delivered midpoints to the two plates. Estimated incoming weights were 0.491–0.529.

## Known limits

- The Blender timeline switches directly between cameras. The polished dissolves, temporal filtering and stereo sound are in the movie. The solid viewport favors responsiveness. Render a frame to see the final lights and compositing.
- Test coverage is one Windows workstation. No physical phone or tablet, alternate graphics driver, other Blender release, real-time viewport speed or third-party media player was tested. Small stills are a layout check only.
- Numeric checks cover measurable motion, stream continuity and signal agreement. They cannot certify exact finger contact in every frame, the appeal of a shot, intelligibility or mix balance to a human listener. No human listening test took place.
- The high view favors the entire market. Traffic can be heard beyond the bottom of the frame. To see it, use the opening shot. Fine product labels are easiest to read at full resolution.
- The film inspector needs the tracked join reference file. Missing or malformed input can stop the command before it writes a case report. Treat that as missing evidence. Restore the verified input before running a new check.
- The SHA-256 index identifies the shipped bytes. Re-rendering on other devices, different encoder versions or changing a seed can change those bytes. A CPU render may be much slower.

## Build cost

Filled in at the closeout.
