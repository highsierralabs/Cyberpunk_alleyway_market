# Sources and credits

## Sound

The five recordings below supply the entire soundtrack. The [manifest](sound/sources.json) lists downloaded or prepared file hashes and source pages. The [mix session](sound/mix.mjs) contains the cuts, filters, gain curves and stereo placement. Source pages checked on 15 December 2026 Pacific.

| Recording | Creator | Terms | Use in the film |
|---|---|---|---|
| [Light Rain Distant Thunder, July 5th 2016](https://commons.wikimedia.org/wiki/File:Light_Rain_Distant_Thunder_July_5th_2016.wav) | kvgarlic | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Filtered excerpt from 0:17. A darker layer continues under the stall roofs. |
| [Cafe ambiance](https://commons.wikimedia.org/wiki/File:Cafe_ambiance.ogg) | Marble Toast | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Excerpt from 7:17 split between muffled crowd and closer voices. |
| [Frying rice on a wok](https://freesound.org/people/soundofsong/sounds/679946/) | soundofsong | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | High-quality preview. Four overlapping passes, EQ and a slight pan toward the kitchen. |
| [Sunday in the city street noise 1](https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise1.ogg) | cori | Public domain | Excerpt from 2:54, compressed and filtered. Two pass-bys move across the stereo field. |
| [Slampe – Synthwave House](https://opengameart.org/content/slampe-synthwave-house) | Fupi | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Passage from 0:18.55. Two low-pass bands and short echoes place the music behind the doors. |

The prepared rain, café and street excerpts came from the supplied Cyberpunk_apartments project. The ready-to-use files and the wok and music recordings are in [sound/recordings](sound/recordings/).

## Construction and tooling

The authorized apartment project also supplied construction helpers, the two-scale glow and mist approach, and starting points for the Cycles render queue and FFmpeg edit. The market, merchandise, signs, cast, motion and camera staging were built for this film. The project does not import files from that repository at playback or build time.

[Git_Governance](https://github.com/highsierralabs/Git_Governance) supplied the repository hooks and profile. The go-codex-go workflow supplied the plan and evidence tools. See [toolchain pins](toolchain.lock.json) and [the profile](docs/GOVERNANCE.md). Blender, FFmpeg, Node and Git are used as installed tools and are not bundled.

The [MIT License](LICENSE) covers original project material. The recordings retain the terms listed above.
