# Old Cathode

> **AI-assisted project.** This codebase was created with [Claude](https://claude.com/claude-code)
> (Anthropic), directed and reviewed by a human author. I've checked the signal path
> numerically with an offline render harness that drives the real plugin class in a
> headless GL context: colour bars round-trip to the right hues, the mask compensation is
> measured rather than guessed, and the PAL delay line holds hue to 0.0° under a decoder
> phase error that shifts NTSC by up to 26° (see [Status](#status)). It **loads in
> Resolume Arena 7.27.0 with all six shader stages compiling in the host, and it's been
> run there on real content**, not just through the offline harness. Check it in your own
> rig before you trust it in a show.

An analogue television signal path for [Resolume](https://resolume.com) Arena and
Avenue, as an FFGL effect: everything that used to go wrong with the telly, going wrong
for the right reasons.

**Video:** [What it does, in 45 seconds](https://www.youtube.com/watch?v=Dee384n2h5w)

The [project page](https://stoatworks-labs.com/software/old-cathode/) has the downloads, the [user guide](https://stoatworks-labs.com/software/old-cathode/guide/) and the video.

![Broadcast NTSC on a shadow-mask tube](docs/broadcast.jpg)

<sub>Broadcast NTSC, shadow mask. Dot crawl over the bars; the frequency sweep
dies where the luma filter runs out and turns to rainbows where it crosses the
subcarrier; halation around the caption. All rendered by `octest`, the repo's
offline harness.</sub>

| | |
| --- | --- |
| ![VHS EP with tracking error](docs/vhs.jpg) | ![Off-axis view](docs/perspective.jpg) |
| VHS EP: tracking band, dropouts, head-switch tear, colour arriving late | Perspective, curvature and vignette — the mask foreshortens with the glass |

![The four mask patterns](docs/masks.png)

<sub>Shadow mask · aperture grille · slot mask · RGB stripe</sub>

Rather than stacking overlays, Old Cathode encodes the picture onto a colour
subcarrier the way a broadcast encoder would have, damages the resulting
composite waveform as a single signal, and then decodes it again with a
synchronous demodulator that has no more information than a real receiver had.
Only after that does it paint the result onto a phosphor screen with a shadow
mask, a beam that defocuses when it's bright, a curved glass face, and a viewer
sitting somewhere in particular.

Almost everything you recognise as "the CRT look" is a **consequence** of that
path rather than a feature that was drawn on:

| What you see | Why it happens |
| --- | --- |
| **Dot crawl** | The subcarrier sits *inside* the luminance band. Unless the set notches it out, it is still there when the picture is drawn — and it creeps, because its phase advances every line and every frame. |
| **Cross-colour** | Fine luminance detail near the subcarrier frequency gets demodulated as if it were colour. A herringbone jacket turns into rainbows. |
| **Chroma smear** | Colour is carried in a fraction of the bandwidth luminance gets, so it bleeds sideways across edges. |
| **Coloured snow** | Noise is added to the composite, so the decoder un-mixes it along with everything else. It arrives as grey grain *and* coloured speckle, in the right proportion, without being asked for. |

The practical upshot is that the controls interact the way the real thing did.
Turning the chroma bandwidth down smears colour sideways *and* reduces
cross-colour. Losing signal costs you the colour before it costs you the picture,
because chrominance sits at the top of the band and goes under the noise floor
first. Setting the system to PAL changes what the Tint control does, because a
PAL decoder averages each line with the one above it and a phase error cancels.

## Try it in your browser

**<https://old-cathode-demo.stoatworks-labs.com>**

It isn't the plugin. It's the GLSL from `source/shaders/`, copied across unedited and
run in WebGL2 over clips generated in the page, with the parameters this plugin's
constructor declares and the conversions its own code applies. There's nothing to
install, and nothing you load leaves your machine.

All six stages run, at the standard's own raster, in 16-bit float. Put the fine-detail
clip up and turn Dot Crawl down to watch the notch trade the subcarrier for the detail
above 3MHz, which is the same trade the real sets made.

It's a port, so it isn't evidence about the plugin: a browser isn't Resolume,
GLSL ES 3.00 isn't desktop GL 4.1 core, and nothing on that page measures
anything. The page says so itself, in a disclosure at the foot. The numbers worth
trusting are in [Status](#status) and come from the offline harness in this repo.

<!-- downloads:start -->

## Download

**[v1.0.10](https://github.com/stoatworks-labs/old-cathode/releases/tag/v1.0.10)** — prebuilt for macOS, Windows and Linux. Pick your platform:

<details>
<summary><b>macOS</b> — Universal (Apple Silicon + Intel)</summary>

| Build | Download | Size |
| --- | --- | --- |
| Universal (Apple Silicon + Intel) · .dmg disk image | [`old-cathode-1.0.10-macos-universal.dmg`](https://github.com/stoatworks-labs/old-cathode/releases/download/v1.0.10/old-cathode-1.0.10-macos-universal.dmg) | 271 KB |
| Universal (Apple Silicon + Intel) · .zip archive | [`old-cathode-macos-universal.zip`](https://github.com/stoatworks-labs/old-cathode/releases/latest/download/old-cathode-macos-universal.zip) | 223 KB |
| Universal (Apple Silicon + Intel) · .zip archive (OpenFX — Resolve, Vegas, Nuke) | [`old-cathode-ofx-macos-universal.zip`](https://github.com/stoatworks-labs/old-cathode/releases/latest/download/old-cathode-ofx-macos-universal.zip) | 284 KB |

</details>

<details>
<summary><b>Windows</b> — x64</summary>

| Build | Download | Size |
| --- | --- | --- |
| x64 · .exe installer | [`old-cathode-1.0.10-windows-x86_64-setup.exe`](https://github.com/stoatworks-labs/old-cathode/releases/download/v1.0.10/old-cathode-1.0.10-windows-x86_64-setup.exe) | 270 KB |
| x64 · .zip archive | [`old-cathode-windows-x86_64.zip`](https://github.com/stoatworks-labs/old-cathode/releases/latest/download/old-cathode-windows-x86_64.zip) | 144 KB |
| x64 · .zip archive (OpenFX — Resolve, Vegas, Nuke) | [`old-cathode-ofx-windows-x86_64.zip`](https://github.com/stoatworks-labs/old-cathode/releases/latest/download/old-cathode-ofx-windows-x86_64.zip) | 82 KB |

</details>

<details>
<summary><b>Linux</b> — x64</summary>

| Build | Download | Size |
| --- | --- | --- |
| x64 · .zip archive (OpenFX — Resolve, Vegas, Nuke) | [`old-cathode-ofx-linux-x86_64.zip`](https://github.com/stoatworks-labs/old-cathode/releases/latest/download/old-cathode-ofx-linux-x86_64.zip) | 731 KB |

</details>

All builds, checksums and release notes: [github.com/stoatworks-labs/old-cathode/releases](https://github.com/stoatworks-labs/old-cathode/releases).

macOS builds are signed and notarised and open normally. The Windows builds are unsigned, so SmartScreen warns once.

<!-- downloads:end -->

## OpenFX — Resolve, Vegas, Nuke, Natron

The same signal path also builds as an OpenFX plugin, so it runs in DaVinci
Resolve (Edit and Color pages, and Fusion), Vegas Pro, Nuke and Natron. The
standards table is the same code; the five GPU stages are mirrored on the CPU,
constant for constant, and the subcarrier's frame-to-frame phase walk comes
from the timeline frame number, so any frame renders identically however the
host gets to it, and the dot crawl still crawls.

**Resolve's Fusion page reports the frame rate on the effect but not on its clips.**
The first OpenFX builds read a clip's rate, which Fusion leaves out, and failed
every render there. Now Old Cathode asks the output clip, the source clip and then
the effect, so in Fusion the signal's time-varying faults run at the timeline's own
rate (checked at 24 and 25 fps). It only assumes 24 fps, Resolve's default timeline
rate, where a host reports no rate at all.

Grab the `old-cathode-ofx-*` zip for your platform from the release and copy
`OldCathode.ofx.bundle` into the standard OpenFX folder, then restart the host:

```
macOS    /Library/OFX/Plugins/
Windows  C:\Program Files\Common Files\OFX\Plugins\
```


## Controls

Grouped in the inspector as **Signal**, **Sync**, **Tube** and **Geometry**,
which is also the order the picture travels in.

### Signal

| Control | What it is |
| --- | --- |
| **System** | NTSC or PAL. Sets the subcarrier, the raster (754×486 or 921×576 active samples), and how the phase walks line to line and frame to frame. |
| **Source** | Broadcast, VHS SP, VHS LP or VHS EP. Sets bandwidths, the noise floor, and the colour-under delay that makes tape colour arrive slightly *after* the luminance it belongs to. |
| **Luma / Chroma Bandwidth** | Scales the standard's own figures. **0.75 is exactly what the standard specifies** — below that is a worse channel, above it is a better one than ever existed. |
| **Saturation, Tint** | 0.5 is unity and no phase error. Tint is an error in the receiver's colour reference, so in NTSC it rotates every hue and in PAL it costs you saturation instead. |
| **Dot Crawl** | How much subcarrier the luma filter leaves behind. Down means a notch filter: clean picture, softer detail. That was the actual trade. |
| **Ghosting / Ghost Delay** | Multipath — the same transmission arriving a second time off a building, later and weaker. |
| **Noise** | Thermal noise at the tuner front end, added before the decoder. |
| **Dropouts** | A worn tape losing head contact: brief white dashes. |
| **Interference** | A beat from an adjacent channel, drifting slowly across as a herringbone. |

### Sync

| Control | What it is |
| --- | --- |
| **Vertical Hold** | The field no longer starts where the flyback expects. The picture rolls and takes the blanking bar with it. |
| **Jitter** | Line-to-line timebase error. Vertical edges go ragged. |
| **Tracking** | The head is off the recorded track: a band of hash that walks vertically, with the servo's correction skewing the lines either side of it. |
| **Head Switch** | The tear at the point in the field where playback changes heads — normally just below the bottom of a correctly set-up picture, which is why it is normally invisible. |
| **Hum** | Mains ripple on the supply rails. Lifts the black level in a slow drifting bar and bows the left edge with it. |
| **Interlace** | Only half the lines are refreshed each frame. Fine horizontal detail twitters. |

### Tube

| Control | What it is |
| --- | --- |
| **Mask Pattern** | None, **Shadow Mask** (delta triad of round dots — the consumer television mask), **Aperture Grille** (continuous vertical stripes plus the two damper wires that give a Trinitron away), **Slot Mask** (stripes broken into staggered slots), **RGB Stripe** (hard-edged, not a real mask, but legible at pitches where the others turn to mush). |
| **Mask Pitch / Strength** | Dot pitch in output pixels, and how far from flat. The mask lives on the glass, so it foreshortens with the tube under perspective and stays put when the picture moves. |
| **Scanlines / Beam Bloom** | The beam is a spot with a Gaussian profile, and it gets *fatter where it is brighter* because more current defocuses it. That is why highlights swell into the gaps and shadows do not. |
| **Persistence** | Emissive decay. Blue goes first and green hangs on longest, so a white object dragged across leaves a faintly green wake. |
| **Halation** | Light scattered sideways inside the glass faceplate. |
| **Brightness / Contrast** | 0.5 is unity on both. |

### Geometry

| Control | What it is |
| --- | --- |
| **Curvature** | The face is not flat, so the picture painted on it bulges. Corners crop, as they do on a real tube. |
| **Corner Radius** | The rounded rectangle of the tube face. |
| **Perspective X / Y, Zoom** | A real projection: the eye ray is intersected with the plane of the screen. 0.5 is straight on. |
| **Vignette** | Falloff towards the edge of the glass. |

Outside the tube face the effect outputs **transparent**, not black, so you can
composite a television over whatever is on the layer below.

### Preset

At the bottom of the effect. Each one is a place the signal has been, and sets the
Signal, Sync and Tube controls and the screen shape; Perspective and Zoom are yours
and a preset leaves them alone. Touch a control it set and the dropdown drops back to
**Custom**.

| Preset | The story |
| --- | --- |
| **Studio Monitor** | A production monitor fed by cable: sharp, stable, an aperture-grille tube with barely any curve. |
| **Rooftop Aerial** | A living-room set on an aerial: a multipath ghost, a little snow, a curved shadow-mask tube. |
| **Late-Night UHF** | The same set after midnight, on the fringe of the coverage area. |
| **VHS, Good Copy** | Standard play, looked after: colour-under softness and the head-switch flag, nothing failing yet. |
| **Rental Tape** | Six-hour mode, fourth owner: tracking noise, dropouts, a wandering vertical hold. |
| **PAL Broadcast** | The 5.5 MHz system on a broadcast feed: sharper luma than NTSC. |
| **Arcade Cabinet** | RGB into a slot-mask tube: no composite artefacts to speak of, everything is the tube. |
| **Dying Tube** | The end of its emission: bloom, lag, hum and dark corners. |

## Presets in Resolume's own menu

Resolume's preset menu for the effect (the dropdown at the top of its panel) carries
the same eight, plus one of its own: **Black-and-White Set**, a monochrome receiver
with no shadow mask, the way black-and-white tubes were made. The eight set the
plugin's Preset control to match, so the two dropdowns agree. In that menu the tape
one is spelled **VHS Good Copy**: Resolume drops commas from preset names.

There is nothing to install. The first time Arena or Avenue loads the plugin it writes
them into `Documents/Resolume Arena/Presets/Video Effects/SW Old Cathode/`, before
Resolume reads that folder, so they're there on the first launch. They're ordinary
Resolume presets: the plugin only ever replaces one it wrote and you haven't changed,
so an edited preset keeps your edit and a deleted one stays deleted. Delete the whole
folder to get them all back, or set `STOATWORKS_ARENA_PRESETS=off` to stop the plugin
writing anything. None of them store Perspective or Zoom.

The preset XML is committed under `presets/arena/` and compiled into the plugin. Its
source is `presets/arena.json`, built by `stoatworks-backend/resolume-presets`.

## Install

Drop the plugin into Resolume's plugin folder and restart it:

- **macOS:** `~/Documents/Resolume Arena/Extra Effects/` (or `Resolume Avenue`)
- **Windows:** `%USERPROFILE%\Documents\Resolume Arena\Extra Effects\`

It turns up in the effects list as **Old Cathode**.

The macOS builds are signed and notarised and just load. The Windows builds are
unsigned; see [docs/UNSIGNED.md](docs/UNSIGNED.md) for getting them past
SmartScreen.

## Build

```bash
git clone --recurse-submodules https://github.com/stoatworks-labs/old-cathode.git
```

```bash
cmake -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build
```

macOS produces a universal (arm64 + x86_64) `OldCathode.bundle`; Windows a
`.dll`. `cmake --install build` drops the bundle straight into the Resolume
folder above.

## Looking at it without Resolume

`octest` renders the real chain to a PNG through a headless GL context. It drives
the actual plugin class through the actual FFGL entry sequence, so it's testing
the shipped code rather than a copy of it.

```bash
./build/octest --out /tmp/frame.png --width 1920 --height 1080
```

```bash
./build/octest --list
```

```bash
./build/octest --out /tmp/vhs.png --set "Source=3" --set "Tracking=0.55" --set "Dropouts=0.5" --frames 40
```

Its default test card is built to make wrong answers visible rather than to look
nice: colour bars to check the round trip, a frequency sweep to find where the
luma filter gives up and where cross-colour starts, a hard edge for chroma bleed,
a ramp for linearity. `--flat` and `--measure` are what the mask gains were
calibrated with.

`--pipe` puts real footage through the chain instead, reading raw RGBA frames
from stdin and writing them to stdout:

```bash
ffmpeg -i in.mov -f rawvideo -pix_fmt rgba - | ./build/octest --pipe --width 1920 --height 1080 --script params.txt | ffmpeg -f rawvideo -pix_fmt rgba -s 1920x1080 -r 30 -i - out.mp4
```

`--script` is parameter automation: a text file of `frame  Parameter Name
value` lines, held before the first key and after the last, and linearly
interpolated between. That's how the video above was made.

## Status

Verified through the offline harness on an M4 Max:

- **Level is preserved end to end.** A flat 0.5 field comes back 0.502 through the
  full encode/decode round trip.
- **Colour bars round-trip to the right hues**, with dot crawl visible over them
  and cross-colour appearing exactly where the frequency sweep crosses the
  subcarrier.
- **Mask compensation is measured, not guessed.** Every pattern lands within ~1%
  of the maskless baseline.
- **The PAL delay line works.** Under a 16.8° decoder reference error, NTSC hue
  shifts by 6.5–26° across the bars while PAL holds hue at 0.0° and loses ~8%
  saturation instead, which is the trade PAL exists to make.
- **All 33 controls demonstrably do something.** `tools/sweep.py` renders every
  parameter at both ends of its range and fails if any made no difference. It's
  the only way to catch a uniform name that doesn't match between the C++ and the
  GLSL, because that fails silently rather than at build time.
- **Cost is 0.34 ms/frame at 1080p and 0.83 ms at 4K.** The expensive filtering
  runs at the SD raster, so it barely scales with composition size. Both figures
  are from one machine, not from CI.

Verified inside Resolume Arena 7.27.0 (macOS, Apple M4 Max, GL 4.1 Metal - 90.5):

- **It loads, and all six shader stages compile in the host.** `InitGL` succeeded
  on every one of 142 instantiations during a session. Arena builds the effect
  over and over for its browser previews, so that's 142 clean shader compiles.
- **Arena registers it correctly**, reported by Arena's own REST API alongside its
  128 built-in effects: idstring `OC01`, name `Old Cathode`, category
  `Video Effects`, description intact.
- **It's been run on real content in the host**, not just through the offline
  harness.

Verified in Resolume Arena 7.29 on macOS (1.0.9), with the universal build CI ships:

- **All nine presets in Resolume's own menu are listed, and each recalls exactly the
  values asked for**, plugin's Preset control included (`arena_presets.py check`), and a
  contact sheet of all nine through Arena's own output looked right.

Verified on Windows (1.0.9), Arena 7.27.1 on a VM with Mesa's software renderer, through
the plugin-bench gate on the shipped `.dll`:

- **It loads, registers as `OC01`, and all 40 controls match** name, order, type, range
  and default. It renders, and 32 controls visibly move the picture; Source, Chroma
  Bandwidth and Dot Crawl were inconclusive against the effect's own moving noise.
- **All nine presets install and recall exactly** there too.

Not verified:

- **Windows on a real GPU.** The Windows run above was software rendering in a VM.
- **The OpenFX build has run in one real host only**: Resolve Studio 21.1's
  Fusion page, where v1.0.8's fix rendered in a render job (2026-10-04). Never
  Resolve's Edit or Color page, Vegas, Nuke or Natron.

<!-- attributions:start -->
This project is built on other people's work — see [ATTRIBUTIONS.md](ATTRIBUTIONS.md).
<!-- attributions:end -->

## Licence

MIT — see [LICENSE](LICENSE).

Built on the [Resolume FFGL SDK](https://github.com/resolume/ffgl).
