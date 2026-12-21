# Opt-in generative AI video and image-to-video directing

Read only when the user explicitly asks for generative AI video or
image-to-video (I2V) beats—for example stylized motion ads, a filmed-looking
product ad, conceptual editorial cutaways or tactile B-roll that cannot be filmed or built cleanly in
HTML/SVG. Real product interfaces belong to [product demos](demo.md);
graphics-first compositions belong to [motion](motion.md); synthetic voice and
music belong to [audio](audio.md#opt-in-synthetic-audio-only-when-requested).
Directing rules here are provider-neutral: do not hardcode model IDs or pricing
tables that go stale.

## Opt-in consent, budget and disclosure gate

Generative imagery and video are **strictly opt-in**, never a silent default.

- **Consent and cost cap first:** never invoke a paid or cloud generation API
  without explicit user consent, an estimated credit or dollar cost, and a hard
  budget cap for the run.
- **Disclosure plan upfront:** confirm which target platforms require a
  synthetic-media label and record the required disclosure for the post draft
  per [rights and disclosure](rights-and-disclosure.md#ai-labels).
- **Local open-weight option:** when the user has local hardware and wants
  zero API spend, local open-weight models remain an optional alternative;
  propose any model download or tool install with its size and command and wait
  for explicit approval ([workspace](workspace.md#propose-installs-then-wait)).
- **Credentials hygiene:** read API keys only from environment variables or the
  OS Keychain—never print, echo, log or commit them. If the user pastes an API
  key into chat, never use it; tell them to rotate it immediately
  ([rights and disclosure](rights-and-disclosure.md#ai-labels)).
- **No faked product truth:** never use generative video to fabricate shipped
  product UI, benchmark numbers or customer proof
  ([demo](demo.md#truthfulness-rules)).

## Animated poster, not filmmaking

Treat short-form I2V as an **animated poster**, not live-action cinematography
(the opted-in exception is the
[generated live-action product ad](#generated-live-action-product-ad-in-one-long-clip)).
Still composition carries the concept; motion exists only to make already
composed elements breathe, settle or reveal.

- **Approve the still first:** generate and review every still frame at its
  target framing before calling an I2V model. If the still does not read clearly
  at feed size, fix the still—never spend video credits hoping motion will
  rescue weak composition.
- **Beat-1 reference chaining:** generate and get user approval on the **beat 1
  still first**. Then pass that approved beat 1 still as a visual reference
  image when generating stills for beats 2 through N. Chaining from beat 1
  holds lighting, texture, line weight, palette and framing inside one visual
  world across the entire cut.

## Brand-slots contract and accent scarcity

Replace generic aesthetic adjectives with a concrete brand-slots table in
`STYLE_GUIDE.md` before writing prompts:

| Slot | What it locks | Rule |
| --- | --- | --- |
| `FIELD` | Dominant background ground (tone, surface, lighting plane) | Holds most of the frame; stays calm behind subjects and captions |
| `INK` | Primary typography, linework and structural detail | High contrast against `FIELD`; consistent stroke or edge feel |
| `ACCENT` | Single emphasis color | **Accent scarcity:** at most one accent element per frame |
| `TYPE FEEL` | Typographic weight, voice and posture | Use for poster art direction; keep essential copy in vector/HTML overlays so spelling stays exact |
| `CONSTRAINTS` | Brand-specific materials, geometry, framing and off-limits motifs | Excludes generic AI tropes (neon grids, glossy stock gradients, unrelated props) |

Enforce **accent scarcity** strictly: name the single element in each beat that
carries `ACCENT` and keep every surrounding element inside `FIELD` and `INK`.
When an AI generator spreads the accent across multiple objects, visual
hierarchy collapses at feed speed.

## Shot table, continuity locks and frame pinning

Plan every generative beat in a shot table before rendering any clip:

| `shot_id` | `still_ref` | `first_frame` / `last_frame` pin | `camera_verb` | `subject_motion` | `continuity_lock_line` | `duration` |
| --- | --- | --- | --- | --- | --- | --- |

- **One dominant motion per beat:** choose one clear `camera_verb` or one clear
  `subject_motion` per beat, plus at most subtle ambient life (soft light drift,
  paper texture, gentle settle). Two competing motions read as visual noise at
  feed speed.
- **Continuity lock line:** end every I2V prompt with an explicit immutability
  instruction stating that every visible element in the frame remains the only
  thing that appears, with composition, framing, palette and lighting locked.
- **First-frame and last-frame pinning:** when chaining adjacent generated shots
  that share a space or transition cleanly, pin the previous shot's verified end
  frame as the next shot's `first_frame`—and, where supported, pin `last_frame`
  to the next approved target still—so geometry and lighting carry across the
  join without teleporting.

## Multi-scene consistency: `FIXED:` block, Face Rule and 2-retry ceiling

When directing multi-shot generative sequences (3+ sequential clips), prevent
visual drift and runaway credit burn with three mechanical locks:

1. **Verbatim `FIXED:` block:** keep a single immutable `FIXED:` prompt block
   defining environment lighting, lens/framing, wardrobe (plain, logo-free) and
   surface palette, and copy it **verbatim** into every shot prompt in the
   sequence. Paraphrasing or substituting synonyms shifts model latent space
   and breaks visual continuity.
2. **The Face Rule (separate identity from scene attachment):** when a
   presenter or character recurs across shots, keep a clean **frontal**
   character reference image strictly separate from the previous shot's
   scene/object continuity attachment. Never anchor a new shot on a downward-
   looking, motion-blurred or side-profile frame; explicitly state in the prompt
   which attachment defines the face and which defines the setting/prop, and
   inspect a multi-shot `faces.jpg` contact strip every 3 shots to catch
   character aging or feature drift. Keep product screens, packaging text and
   UI labels **out** of generative AI—composite real captures cleanly on top.
3. **Surgical `defect -> corrective phrase` catalog with a strict 2-retry
   ceiling:** diagnose failed shots by exact timestamp and observed defect
   before regenerating, and stop after **at most 2 retries per shot** (on the
   3rd failure, fall back to animated real stills, Playwright UI capture or an
   alternate deterministic path rather than burning generation credits):

| Observed defect | Surgical corrective instruction |
| --- | --- |
| Identity or face aging/drift | Re-attach clean frontal character reference; separate face reference from scene reference; shorten shot to `<= 4s` |
| Extra limbs, warped hands or unnatural grip | Remove hand/touch verbs; describe object state change directly and simplify motion to one slow camera push |
| Garbled on-screen text or distorted product label | Remove text from the generative prompt; generate a clean blank surface and composite real UI/label in post |
| Background flicker or palette shift | Re-paste exact `FIXED:` block verbatim; lock camera verb to static or slow push; pin `first_frame` |
| Unrequested cut or second take inside one generation | State "one continuous shot, no cuts" in the prompt and remove any wording that implies a scene change |
| End-of-clip "realification" or geometry warp | Trim ahead of drift timestamp or split into two shorter anchored beats |

## Generated live-action product ad in one long clip

Use when the user opts in to a filmed-looking product ad made without a shoot
and the chosen model can generate one long clip conditioned on several
keyframes. Confirm the model's maximum clip length before planning. The
animated-poster rules above still govern stylized work; this section governs
the realistic case.

1. **Plan as a shoot before opening the tool.** Write one audience, one
   message and four visual moments in order: `problem scene -> product enters
   -> product in use -> closing product shot`. Approve one still per moment. A
   plan with two messages or a fifth moment becomes two ads. Set aspect ratio
   and resolution for the final placement now.
2. **Pin two stills first, describe the other two.** Pin `product enters` and
   `closing product shot`, where the product must not move off-reference. The
   problem and in-use moments go in the prompt text. Pin one of them only
   after an attempt shows person or product drift at that moment.
3. **Write the prompt as a shooting script.** In order: action, camera
   movement, mood, lighting, pace, with one camera verb per moment (the
   one-motion and `<= 4s` rules above apply to poster beats). A multi-take output is the default failure
   of long generations, so when one shot is intended the prompt must say "one
   continuous shot, no cuts".
4. **Review plan against result at each of the four moments.** Pass only when
   the person is the same person, the product matches the reference pack, the
   scene is continuous and no unrequested cut appears. Visual polish alone
   does not pass. Limit: 2 regenerations of the clip, then the fallbacks in
   the 2-retry rule above.
5. **Keep a cost ledger per delivered ad:**
   `attempt | change made | quoted cost | defect seen | outcome`. Include
   edits. Report `total cost / delivered ad` at handoff, and stop when the
   next attempt would exceed the approved cap.

Limits that do not move:

- The product in frame is generated from a reference image of the pack that
  actually ships, and label text is composited from the real artwork. If the
  label cannot be tracked cleanly on the moving pack, keep it out of frame
  and end on a real packshot.
- Software or app products: any interface appears only as a real capture
  composited in post ([demo](demo.md#truthfulness-rules)). Never generate
  screens, metrics or results.
- A generated person is a depiction, never a customer. No generated
  testimonial, no generated before-and-after and no generated physical result
  of using the product ([claims](rights-and-disclosure.md#claims-and-testimonials)).
- The problem scene shows a situation, not a body flaw, and never addresses a
  personal attribute of the viewer
  ([Policy Radar](direct-response.md#paid-ad-policy-radar)).
- Realistic generated footage carries the platform's AI label
  ([AI labels](rights-and-disclosure.md#ai-labels)).

### Change one thing in an approved clip

When a reviewer wants one element changed (setting, wardrobe, time of day) and
the model has a video-edit mode, edit the approved clip instead of
regenerating the scene:

- Name exactly one change per edit and quote its cost before running it.
- Compare everything that was **not** requested (person, product, movement,
  camera rhythm) side by side with the original at the four planned moments.
  An edit can alter elements outside the request.
- Any change in an unrequested element fails the edit. Retry once per
  requested change with the unchanged elements named as locked, then keep the
  original clip. Edit attempts go in the cost ledger and count against the
  approved cap.
- No edit mode: regenerate from the same approved stills and `FIXED:` block,
  inside the regeneration limit above.

## I2V failure modes and QC gates

- **Maker-hands intrusion and the negative-prompt attention trap:** I2V models
  often hallucinate photorealistic human hands entering the frame whenever a
  prompt includes touching, pressing, placing or writing verbs. Adding
  `"no hands"` or `"without hands"` commonly makes the bug worse because model
  attention latches onto the word "hands". **Fix:** never mention hands in the
  prompt; describe the motion as belonging to the object itself (for example,
  "the switch depresses cleanly on its own" or "the card slides into place")
  and append the continuity lock line so no new element enters the frame.
- **Final-2-seconds drift ("realification") QC gate:** inspect the last 2
  seconds of every generated I2V clip (frame-by-frame or via a dense contact
  sheet). Models routinely drift near the end of a clip—"realifying" illustrated
  or craft textures into generic photography, warping typography or spawning
  stray objects. Trim cleanly ahead of the drift or regenerate; never pass an
  uninspected tail into the edit.
- **Aspect-ratio regeneration over cropping:** for multi-aspect poster layouts
  (`9:16`, `4:5`, `1:1`, `16:9`), regenerate stills per target aspect ratio
  using the approved beat-1 reference rather than center-cropping a vertical
  frame, which breaks poster balance and margins.
- **Caption vs poster-label band separation:** when a visual beat holds an
  embedded poster label near the lower third (~80% frame height), pin burned-in
  captions clear of it (~60% frame height, still inside the conservative safe
  box in [social](social.md#safe-zones) and
  [captions](captions.md#place-inside-the-safe-band)) so neither collides.
- **Pre-generation moderation and rights pre-screen:** before spending credits,
  screen every prompt and reference image for real-person likenesses without
  written consent, third-party trademarks or logos, recognizable third-party
  trade dress (such as fake OS messaging bubbles, notes apps or platform UI
  chrome), and provider moderation triggers that waste credits mid-batch. See
  [rights and disclosure](rights-and-disclosure.md).

## Deterministic graphics alternatives

Skip generative I2V whenever deterministic rendering gives sharper, editable,
hallucination-free footage:

- **Manim** (MIT): mathematical diagrams, equations, proofs, vector transforms
  and technical plots.
- **MapLibre** (BSD-3-Clause): geographic flyovers, animated routes, choropleths
  and camera-tracked map callouts.
- **HyperFrames / Motion Canvas / SVG** ([motion](motion.md)): typography,
  staged UI reveals, charts and product explainers.

Propose installing Manim or MapLibre only with explicit user approval
([workspace](workspace.md#propose-installs-then-wait)).

Check: the user explicitly opted in and approved the budget cap, beat 1 and all
stills were approved before I2V calls, prompts avoid hand tokens and uncleared
IP, the final 2 seconds of every clip passed drift inspection, captions clear
any poster-label band, and required platform AI labels are queued for the post
draft. For a live-action product ad: the plan-versus-result review passed at
all four moments, no unrequested cut remains, the product matches the pack
reference, and the cost ledger is in the handoff. For an edit: the
unchanged-element comparison passed.
