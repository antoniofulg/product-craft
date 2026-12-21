<!-- Generated from shared/ui-sound.md by scripts/sync_shared.py. Edit the source there, not this copy. -->

# UI sound

Read when a product interface is asked to make a sound: a completion chime, an
error tone, a message alert, a tap or toggle click, a timer end. This covers
whether to add the cue, what it must respect and how to play it on the web,
iOS and Android. It does not cover music, video sound design or composing
audio. Platform facts were checked on 2026-12-21 at the linked pages;
re-verify before relying on one.

## Decide whether the sound earns its place

Most interface events need no sound. Add one only when all three hold:

- The event matters when the person is **not looking**: a long task finished,
  a timer ended, a message arrived, a scan succeeded, a call is incoming.
- The same information is already **visible** (and available to assistive
  technology). Sound repeats a signal; it never carries one alone.
- The person can **turn it off** inside the product, and the choice is
  remembered.

Ordinary taps, navigation, hover, typing and scrolling stay silent. A request
for "a sound when the task completes" is one cue, not a sound theme: do not
add clicks to the rest of the interface while you are there.

## Shape each cue by how often it fires

- **Frequency sets the budget.** The more often a cue fires, the shorter,
  quieter and more varied it has to be. A once-a-day success can be a small
  phrase; something heard forty times an hour is a soft tick or nothing.
  Bright, loud sounds tire fastest.
- **Rotate variants for rapid repeats.** Two or three slight variations of a
  frequent cue (pitch or timing) avoid the machine-gun effect. Before keeping
  a cue, listen to it eight times in quick succession.
- **Different meanings sound different; one family shares a timbre.** Success
  and failure must be told apart without seeing the screen, and by more than
  pitch direction alone, since "rising means good" is a convention, not a
  universal. Cues from the same product should sound like they belong together.
- **Match what is seen.** A cue lands on the visible change it belongs to, and
  its weight fits the event: a small state change does not get a fanfare.
- **Survive real playback.** Check each cue quietly, on a phone speaker and
  summed to mono; a sound built on stereo width can cancel to almost nothing.
- **Clean edges.** Fade both ends and let the tail finish inside the file. A
  cue that starts at full level clicks on; one that is cut before it decays
  clicks off.

Write a one-line brief per cue before producing or choosing a file: the event
and its meaning, how often it fires, where it is heard (desk speakers, phone
in a pocket, headphones) and its family. Then read the cues as a set: any two
that could be confused, or any frequent one that is long, goes back.

## Control and accessibility

- **Never sound alone.** Instructions and status must not rely solely on
  sound ([WCAG 2.2 SC 1.3.3](https://www.w3.org/WAI/WCAG22/Understanding/sensory-characteristics.html),
  Level A). Every cue has a visible state and, for a status change, a
  programmatic announcement. Deaf and hard-of-hearing users, muted devices and
  noisy rooms all get the full information.
- **Nothing plays on its own for long.** Audio that starts automatically and
  runs more than 3 seconds needs a way to pause or stop it, or a volume
  control independent of the system volume
  ([SC 1.4.2](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html),
  Level A). It also interferes with screen-reader speech. Keep cues far under
  that and never loop one.
- **A setting, off or quiet by default for non-essential cues.** Offer a mute
  control in the product's settings, persist it, and honor it before any
  playback call. There is no CSS media query for a sound preference: the
  [Media Queries Level 5](https://drafts.csswg.org/mediaqueries-5/) draft lists
  reduced motion, transparency, contrast and data, but nothing for audio, so
  the product's own setting is the only source of truth. Do not infer "wants
  less sound" from reduced motion.
- **Respect the device's silence.** A muted device, Do Not Disturb or a silent
  switch means no cue. Do not route around it.

## Web

- An `AudioContext` created before a user gesture starts **suspended**; call
  `resume()` from a click, tap or key handler
  ([Chrome autoplay policy](https://developer.chrome.com/blog/autoplay),
  [MDN best practices](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices)).
  Create or resume it on the first interaction and never try to play before.
- Fetch and decode each file **once** into an `AudioBuffer`; for every play,
  create a new `AudioBufferSourceNode`, connect it through one shared
  `GainNode` and start it. Source nodes are single-use by design. Do not clone
  `<audio>` elements per play.
- Check the mute setting and `document.visibilityState` before playing; a
  background tab should not chirp unless the cue is the whole point (a timer).
- Ship short cues as small files and load them after the first interaction,
  not in the critical path. A failed fetch or decode fails silently: the
  visible state already says everything.

```js
let ctx, gain; const buffers = new Map();
function audio() {                                       // call from a gesture handler first
  if (!ctx) { ctx = new AudioContext(); gain = ctx.createGain(); gain.connect(ctx.destination); }
  return ctx;
}
async function loadCue(name, url) {
  const data = await (await fetch(url)).arrayBuffer();
  buffers.set(name, await audio().decodeAudioData(data));
}
function playCue(name) {
  if (settings.muted || !buffers.has(name)) return;
  if (ctx.state === "suspended") ctx.resume();          // only works after a gesture
  const src = ctx.createBufferSource(); src.buffer = buffers.get(name);
  src.connect(gain); src.start();
}
```

## iOS

Pick the audio session category by what silence should do
([AVAudioSession.Category](https://developer.apple.com/documentation/avfaudio/avaudiosession/category-swift.struct)):

- `ambient`: for an app that also works with sound off. Mixes with other
  apps' audio, and the Silent switch and screen lock silence it. The right
  choice for interface cues.
- `soloAmbient` (the default): also silenced by the switch and the lock, but
  non-mixable, so activating it interrupts the user's music. Set `ambient`
  explicitly instead of leaving the default.
- `playback`: keeps playing with the Silent switch on. For audio that is the
  product (a player, a timer alarm the user asked for), not for feedback.

Pair a cue with the matching haptic rather than replacing it, and never use
`playback` to push a notification sound past the Silent switch.

## Android

- `SoundPool` (built with `SoundPool.Builder`) is the API for short clips
  that must start with low latency; load at startup and reuse the IDs
  ([reference](https://developer.android.com/reference/android/media/SoundPool)).
- Tag the stream with `AudioAttributes` usage `USAGE_ASSISTANCE_SONIFICATION`,
  which the platform defines for user-interface sounds, so the system applies
  the right volume stream and routing
  ([reference](https://developer.android.com/reference/android/media/AudioAttributes)).
- The [audio focus guide](https://developer.android.com/media/optimize/audio-focus)
  says an app should request focus when it outputs audio and frames it around
  media playback. A sub-second feedback cue should not pause or duck the
  user's music; anything longer that should be heard over it requests
  transient focus and releases it.
- Follow the ringer mode and the system "touch sounds" preference for
  tap-level feedback.

## Check

Trigger each cue on a real device with sound on, muted, with the in-product
setting off and with a screen reader running. The information arrives in all
four cases; nothing plays before a gesture on the web; the user's music is not
interrupted; the cue heard eight times in a row is still tolerable; and no cue
was added that the request did not ask for.
