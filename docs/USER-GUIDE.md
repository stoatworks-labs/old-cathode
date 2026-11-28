# Old Cathode user guide

Old Cathode is **an analogue television signal path for [Resolume](https://resolume.com) Arena
and Avenue**, as an FFGL effect.

Rather than stacking overlays, it encodes the picture onto a colour subcarrier the way a
broadcast encoder would have, damages the resulting composite waveform **as a single signal**, and
then decodes it again with a synchronous demodulator that has no more information than a real
receiver had. Only then does it paint the result onto a phosphor screen, with a shadow mask, a beam
that defocuses when it's bright, curved glass, and a viewer sitting somewhere in particular.

> **Before you rely on this:** the signal path is verified numerically through an offline render
> harness that drives the real plugin class in a headless GL context. Colour bars round-trip to
> the right hues, mask compensation is measured rather than guessed, and the PAL delay line holds
> hue to 0.0° under a decoder phase error that shifts NTSC by up to 26°. It **loads in Resolume
> Arena 7.27.0 with all six shader stages compiling in the host, and it's been run there on real
> content**.
>
> This codebase was created with AI assistance, directed and reviewed by a human author.

---

## Why this matters when you're operating it

Almost everything you recognise as "the CRT look" here is a **consequence** of the signal path
rather than a feature drawn on top. That has one very practical result:

> **The controls interact the way the real thing did.** They aren't independent sliders, and if
> you try to dial them as if they were, they'll fight you.

Three you'll meet within five minutes:

- **Turning chroma bandwidth down smears colour sideways *and* reduces cross-colour.** One
  control, two visible effects, because they were always the same trade.
- **Losing signal costs you the colour before it costs you the picture.** Chrominance sits at the
  top of the band and goes under the noise floor first.
- **Switching to PAL changes what Tint does.** A PAL decoder averages each line with the one
  above, so a phase error cancels. In NTSC, Tint rotates every hue; in PAL it costs saturation
  instead.

---

## The four groups are the signal's own order

The inspector groups controls as **Signal → Sync → Tube → Geometry**, which is also the order the
picture travels in. Work in that order and each decision stays made; jump around and you'll keep
re-tuning things you've already set.

![Broadcast NTSC on a shadow-mask tube: dot crawl over the bars, the frequency sweep dying where the luma filter runs out and turning to rainbows where it crosses the subcarrier, halation around the caption.](broadcast.jpg)

**Signal** is the transmission: system, source, bandwidths, and everything that damages the
composite waveform (noise, ghosting, dropouts, interference).

**Sync** is the receiver failing to lock: vertical hold, jitter, tracking, head switch, hum,
interlace.

**Tube** is the display itself: mask, scanlines, beam bloom, persistence, halation.

**Geometry** is the glass and where you're sitting: curvature, corner radius, perspective, zoom,
vignette.

---

## Two settings that are references, not tastes

- **Luma / Chroma Bandwidth: `0.75` is exactly what the standard specifies.** Below that is a
  worse channel than ever shipped; above it is a better one. If you want "correct television"
  rather than "degraded television", that's the number.
- **Saturation, Tint, Brightness, Contrast: `0.5` is unity.** Tint at 0.5 means no phase error at
  all.

---

## Source: what the tape format actually changes

**Broadcast, VHS SP, VHS LP, VHS EP** set bandwidths, the noise floor, and the **colour-under
delay**, which is why tape colour arrives slightly *after* the luminance it belongs to. That
lag is the single most recognisable "this is a VHS" cue, and you get it from the Source control
on its own, without offsetting anything by hand.

![VHS EP: tracking band, dropouts, head-switch tear, and colour arriving late.](vhs.jpg)

**Head Switch** is worth a note: the tear normally sits just below the bottom of a correctly
set-up picture, which is why it's normally invisible. Bringing it into frame is a "badly adjusted
set" move you make on purpose, not a default.

---

## The mask lives on the glass

![The four mask patterns: shadow mask, aperture grille, slot mask, RGB stripe.](masks.png)

- **Shadow Mask:** a delta triad of round dots, the consumer television mask.
- **Aperture Grille:** continuous vertical stripes, plus the two damper wires that give a
  Trinitron away.
- **Slot Mask:** stripes broken into staggered slots.
- **RGB Stripe:** hard-edged. It isn't a real mask, but it's legible at pitches where the others
  turn to mush.

> **The mask is on the glass, not on the picture.** It foreshortens with the tube under
> perspective and **stays put when the picture moves**. That's why a pan looks right rather than
> dragging a texture along with it.

**Mask Pitch is in output pixels.** At a low output resolution a realistic pitch turns to
aliasing porridge, and that's when RGB Stripe earns its keep.

**Beam Bloom** isn't a glow filter: the beam is a spot with a Gaussian profile that gets
*fatter where it is brighter*, because more current defocuses it. Highlights swell into the mask
gaps; shadows do not.

---

## Presets

The **Preset** control at the bottom of the effect is the quickest way in. Each preset is a place
the signal has been, not a random collection of slider positions:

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

A preset sets the Signal, Sync and Tube controls and the screen shape. **Perspective and Zoom are
yours**: where the viewer sits is your business, and a preset leaves them alone. Touch any control
a preset set and the dropdown drops back to **Custom**: the sliders are the truth again.

**Resolume's own preset menu** for the effect (the dropdown at the top of its panel) has the same
eight and one more, **Black-and-White Set**: a monochrome receiver with no shadow mask, because
black-and-white tubes didn't have one. In that menu the tape preset is spelled **VHS Good Copy**,
because Resolume drops commas from preset names. Old Cathode writes them into
`Documents/Resolume Arena/Presets/Video Effects/SW Old Cathode/` (or the Avenue equivalent) the
first time Resolume loads it, before Resolume reads that folder, so they're there on the first
launch with nothing to install.

They're ordinary Resolume presets. Old Cathode only ever replaces one it wrote and you haven't
touched: edit one and your version stays, delete one and it stays gone. Delete the whole
`SW Old Cathode` folder to get them all back. To stop Old Cathode writing anything there, set the
environment variable `STOATWORKS_ARENA_PRESETS=off`.

---

## Compositing

![Perspective, curvature and vignette: the mask foreshortens with the glass.](perspective.jpg)

**Outside the tube face the effect outputs transparent, not black.** You can composite a
television over whatever's on the layer below (a room, a stand, a wall of other sets) without
keying anything out.

---

## Installing

Drop the plugin into Resolume's plugin folder and restart it:

```
macOS    ~/Documents/Resolume Arena/Extra Effects/
Windows  %USERPROFILE%\Documents\Resolume Arena\Extra Effects\
```

Avenue uses the same layout under its own folder name. It turns up as **Old Cathode**.

**Needs Resolume Arena or Avenue 7.3.1 or newer.** The macOS builds are Developer ID-signed and
notarised and just load; the Windows builds are unsigned, but only the installer trips
SmartScreen (see [UNSIGNED.md](UNSIGNED.md)).

### OpenFX hosts (Resolve, Vegas, Nuke, Natron)

Old Cathode also comes as an OpenFX plugin, with the same signal path and the same controls.
Copy `OldCathode.ofx.bundle` from the `-ofx-` download into the OpenFX folder
and restart the host:

```
macOS    /Library/OFX/Plugins/
Windows  C:\Program Files\Common Files\OFX\Plugins\
Linux    /usr/OFX/Plugins/
```

One difference worth knowing: Persistence is rebuilt from previous frames each
render, so very high settings cost render time and truncate the longest trails
slightly compared with the Resolume build.

**On Resolve's Fusion page, use v1.0.8 or later.** The Fusion page reports the
frame rate on the effect but not on its clips; earlier OpenFX builds read a
clip's rate and failed every render there. From v1.0.8 the signal's
time-varying faults run at the composition's own rate in Fusion, and 24 fps is
assumed only where a host reports no rate at all.

---

## Looking at it without Resolume

`octest` renders the real chain to a PNG through a headless GL context, driving the actual plugin
class through the actual FFGL entry sequence, so it tests the shipped code rather than a copy.

```bash
./build/octest --out /tmp/frame.png --width 1920 --height 1080
```

Every image in this guide was made that way.

---

## Audio reactivity

Every slider here is a plain float, which means Resolume can drive any of them from its own
audio analysis: click the dropdown beside a parameter, choose **FFT**, and pick a frequency
band and gain. No plugin setting is involved; it's the host animating the control for you.

The ones that repay it are the *signal-path degradations*, because a transmission that gets
worse when the music gets loud reads as the broadcast struggling rather than as an effect:

- **Interference** or **Noise** on the low band: the picture breaks up on the kick.
- **Jitter** or **Vertical Hold** on a tight bass band, with the gain low: the frame trembles
  on hits, and at higher gain it loses lock entirely.
- **Ghosting** on overall level, for a signal that smears as the mix fills up.

Drive one or two, not five. Each of these is a *cause* in the signal path, and the picture is
most convincing when only one thing is going wrong at a time.

BPM animation works the same way from the same dropdown. A **Dropouts** ramp that resets each
bar gives you a tape that stumbles on the downbeat.

---

## Troubleshooting

| Symptom | Cause |
|---|---|
| **Plugin doesn't appear in Resolume** | Wrong folder, or Resolume older than 7.3.1. An older, pre-notarisation download may still be quarantined, and Resolume skips those silently. |
| **Mask looks like noise** | Mask Pitch is in output pixels and your raster is too small for it. Raise the pitch, or use RGB Stripe. |
| **Colours rotate when I adjust Tint** | Expected in NTSC — Tint is a decoder phase error. In PAL it costs saturation instead. |
| **Colour disappears before the picture does** | Correct. Chrominance is at the top of the band and drowns first. |
| **Colour arrives late, offset from the picture** | Colour-under delay from a VHS Source setting. That is the tape, not a bug. |
| **A tear across the picture I didn't ask for** | Head Switch has been brought up into the visible frame. |
| **Reducing dot crawl softened my picture** | That is the notch filter, and it is the real trade. |
| **Corners are cropped** | Curvature — as on a real tube. Reduce it or zoom out. |
| **Black surround instead of transparency** | Something below in the composite. The effect itself outputs transparent outside the tube face. |
| **The picture keeps rolling** | Vertical Hold is above 0. Late-Night UHF, Rental Tape and Dying Tube all set some on purpose. |
| **No presets in Resolume's preset menu** | Resolume reads that folder at startup: restart it once after installing. Check `STOATWORKS_ARENA_PRESETS` isn't set to `off`. |

---

## See also

- [README](../README.md): the full control reference, group by group, and downloads
- [UNSIGNED.md](UNSIGNED.md): Gatekeeper and SmartScreen
