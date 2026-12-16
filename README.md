# Mercury Lane

**[Download the 90-second film](delivery/Mercury%20Lane.mp4)** and play it locally with sound. [Open the editable set](delivery/Mercury%20Lane.blend) to explore the block.

A taxi crosses the wet street. Above it, a moth opens its wings. Follow the sound of a wok through the night market, past the spare parts and tape rentals, to the bass behind the doors of Umbra.

![The winged Mercury Lane sign below the camera, a line of stalls between blue towers and a violet club in the distance](docs/screenshots/lane.jpg)

| From the street | Under the awnings |
|---|---|
| ![A yellow taxi crosses beneath the moth](docs/screenshots/crossing.jpg) | ![A merchant offers computer boards, fan modules and coiled cable](docs/screenshots/parts.jpg) |
| ![A tape seller holds a cassette next to a running deck and a sunset on the CRT](docs/screenshots/rewind.jpg) | ![Three friends talk under rim-lit umbrellas](docs/screenshots/umbrellas.jpg) |
| ![A luminous jellyfish hangs above the lane](docs/screenshots/medusa.jpg) | ![A violet sun and the queue at Umbra](docs/screenshots/umbra.jpg) |

## What to watch for

- **Across the counter** the cook lifts a ladle through steam. The next camera slides up to a diner as she takes a bite.
- **At the video exchange** the top deck counts up as the city on the glass flickers. Look for the club’s striped sunset on a rental box.
- **Back at the gate** the camera settles above the entrance. For the last ten seconds, watch the rain, shoppers and moth instead of the camera.

![A cook tends the wok before the picture dissolves to the noodle bar](docs/screenshots/supper.gif)

## How to explore

| Time | View |
|---|---|
| 0:00 · 0:08 | Cross street and market entrance |
| 0:16 · 0:24 | Hot wok and noodle bar |
| 0:32 · 0:40 | Spare parts and VHS rentals |
| 0:48 · 0:56 | Umbrellas and the flight over the stalls |
| 1:04 · 1:12 | Umbra and the return to the gate |
| 1:20–1:30 | High view down the block |

In the editable set, scrub to frame **499** for the cook, **648** for the bite or **1920** for the high view. The timeline follows the active camera. Render a still with **F12** to see the lighting, reflections and glow.

## Good to know

The downloaded movie plays offline in a player that supports H.264 and AAC. It contains the stereo soundtrack and all nine dissolves. The editable file has ten camera markers that switch directly. It opens in a lighter solid view. Dense geometry can slow viewport playback. We tested on one Windows workstation, without a physical phone or speaker test. See [known limits](docs/BUILD.md#known-limits).

## Under the hood

The [Blender scene](delivery/Mercury%20Lane.blend) contains all 14 stalls and 57 people in a single set. The [build guide](docs/BUILD.md) covers the cameras, rendering and checks. The [recording credits](THIRD_PARTY.md) link to all five recordings. The [stereo master](sound/mix.flac) is available separately.

## Build cost

| | |
|---|---|
| Time | 3 h 34 min elapsed through the accounting cutoff, 3 h 24 min active |
| Operator | Answered two opening questions and approved the design with a dissolve requirement. No further decisions requested. |
| Contributors | One gpt-6.3-astra orchestrator and four gpt-6.3-astra workers. Claude Code with claude-opus-5-5 reviewed twice. |
| Output | 247,929 output tokens over 535 recorded Codex responses, excluding Claude and the remaining closeout |
| Metered cost | Not metered. The reviewer reported separate estimates. |

[Detailed figures and coverage](docs/BUILD.md#build-cost)

## License

The original code, documentation, artwork and film are available under the [MIT License](LICENSE). Source recordings retain their [individual terms](THIRD_PARTY.md).
