# Interaction, gestures, keyboard and motion physics

Touch interfaces have no hover cursor, a thumb that obscures part of the screen,
a system keyboard that consumes half the viewport, and OS-level edge gestures
that compete with app gestures.

## Touch ergonomics and targets

- **Minimum tap targets:** at least `44 × 44 pt` on iOS and `48 × 48 dp` on
  Android, with at least `8 pt/dp` spacing between adjacent destructive and
  confirming actions. When an icon or chip looks visually smaller, expand its
  interactive hit area (`hitSlop` / touch delegate / padding) without bloating
  visual chrome.
- **Thumb-zone priority:** place frequent navigation, primary actions and sheet
  dismissals within natural lower-screen thumb reach; keep destructive or rare
  settings out of accidental bottom-edge tap zones.
- **Press, never hover:** touch has no hover state. Never hide essential
  controls, prices, tooltips or edit triggers behind hover or long-press alone;
  long-press menus are shortcuts on top of visible controls. Give every
  tappable element immediate pressed feedback (opacity, surface tint or subtle
  scale) within one frame so taps never feel dead.
- **Prevent double-submission on taps:** disable or guard mutating primary
  actions while in flight, show pending state inside the button without resizing
  its width, and keep the screen responsive for cancel/back where safe.
- **Guard a button that changes meaning in place.** When "Finish set" becomes
  "Skip rest" under the same finger, a double tap also triggers the second
  action. Ignore touches on that button for a short time after its meaning
  changes, counted from the change and not from an animation; the rest of the
  screen stays live. One team uses about 700 ms; that is its choice, not a
  platform standard. The second action does not wear the main color.

## Tap budget for repeated flows

- **Count the taps of the happy path.** A flow the user repeats many times per
  session (log a set, check an item, confirm a row) takes 1–2 taps. Count them
  on the real screen and remove each tap that only confirms what the app
  already knows.
- **Prefill from the last useful state.** Start each value from memory: the
  last entry for this item, the planned value or the previous row. Keep it
  visible and editable, and never submit a prefilled value the user has not
  seen.
- **Offer block completion beside granular control.** When items usually
  complete together, give one action that confirms the whole group next to the
  per-item control, so nobody has to confirm item by item. Show what the batch
  action will write and keep it undoable.
- **Emphasize what the next action needs.** Give real visual weight to the
  values that decide the immediate action and keep history and secondary
  metadata quiet.

## Quiet cards and plain instructions

- **Small actions in a card stay quiet.** Help, use the last value and options
  are text or icon buttons with no fill or border at rest, with the full touch
  target and pressed feedback kept. A bordered or filled secondary button is
  only for the real alternative beside the main action, or for a control over a
  picture. Mark the open item with a lighter surface, not a colored border.
  Pills and borders that compete with the main button are a defect.
- **An instruction uses words this person would say.** Write the plain sentence
  ("Stop when you could still do 2 more") and keep the trade's acronym or
  notation ("RIR 2") in the explanation opened from it. Years of practice do not
  prove that someone knows the notation. Keep a term that users do say.
- **A control over media can explain itself, then make room.** It may open with
  icon, name and arrow and shrink to the icon after about 3 seconds (one
  product's value); one tap opens the choices in either form. Keep the
  accessible label complete and the target full size and in place, never shrink
  it while it is pressed, open or has screen-reader or keyboard focus, swap
  instantly under Reduce Motion, and let people learn the name elsewhere too.

## Understood at a glance

A phone screen is looked at before it is read. Text-heavy tiles are the easy
default; choose the form of each piece of information before the layout.

- **Use the form recognized fastest.** A choice becomes a picture or simple
  filled icon that fills most of the tile, with its name. An amount becomes a
  bar or shape with its number. An origin or category becomes a short badge
  whose meaning is shown on the screen, or one heading per group when the list is
  already grouped by it. An attribute repeated on rows that already have a name
  becomes an icon alone, if people already know it.
- **Same list, same treatment.** If one option has a picture, all have one; size
  may change with importance. One text-only option beside a grid of pictures is
  a defect.
- **Fewer and larger beats many and narrow.** Remove or join information before
  shrinking it: two tall tiles per row beat three with captions under each, and
  they survive large text better.
- **Keep the word** when the icon alone is ambiguous, for destructive or rare
  actions, and always in the accessible label, including the amount behind a
  bar. Never rely on color alone.
- **Each picture helps to recognize, compare or choose.** Decoration does not
  count. Report a missing picture instead of substituting an unrelated one.

Check on the device render at real size before showing it. Read every visible
word and ask whether a picture, icon, badge or bar says it faster, or whether it
can go. Then look for two seconds and name what the screen says and what to do
next. This is a design check, not proof that users find it easier.

## Accelerator gestures on frequent rows

Swipes and long-press speed up high-frequency lists and cards. They are
shortcuts over visible controls, never the only path.

| Gesture | Use | Required feedback |
| --- | --- | --- |
| Swipe toward the trailing edge (right in LTR) | The primary positive action: complete, confirm, check in | Reveal the confirmation color and icon as the row moves; commit past a threshold or on a fast flick; confirmation haptic on commit; spring back when released early |
| Swipe toward the leading edge (left in LTR) | Quick secondary actions: swap, edit, remove | Reveal labelled action buttons; a destructive action needs a full swipe with undo, or a second tap |
| Long-press | Context menu, reorder or an advanced shortcut | Pressed feedback, then the native context menu or drag lift with an impact haptic |

Follow the platform's own swipe-action component and direction conventions
where they exist; mirror directions in RTL.

- **Never hijack scroll or system gestures.** Lock to the horizontal axis only
  after touch slop (`touch-action: pan-y` in web views), so a vertical scroll
  never triggers a row swipe. Leave the system edge zone (~20–32 pt/dp) free
  for swipe-back and Predictive Back.
- **Cancel cleanly.** On gesture cancel, an interrupting sheet, a call or a
  scroll takeover, the row springs back with no partial commit and no stuck
  reveal.
- **Keep an equivalent control.** Each gesture action also has a visible
  button or menu item with a `>= 44 pt / 48 dp` target, exposed to VoiceOver
  and TalkBack as a named or custom accessibility action.

## IME and keyboard avoidance

Software keyboards break more mobile forms than any other interaction.

- **Never let the keyboard cover the active input or primary submit action.**
  Configure Android `adjustResize` / `WindowInsets.ime` and iOS keyboard inset
  tracking so scrollable forms resize their scroll viewport when the IME opens
  and scroll the focused input above the keyboard with clearance.
- **Match keyboard type and return key to the field:** email, numeric/decimal,
  phone, URL and one-time-code keyboards; `Next` across multi-field forms and
  `Done`/`Search`/`Submit` on the last field; wire autofill hints (email,
  password, passkey, SMS OTP) and never block paste.
- **Dismissal must feel effortless:** support interactive scroll-to-dismiss or
  tap-outside dismissal on forms, plus a visible toolbar `Done` button above
  numeric/decimal pads on iOS (which have no native Return key).
- **Avoid sticky bottom bars colliding with the IME:** either dock the submit
  bar cleanly to the top edge of the keyboard inset or keep it inside the
  scrollable form so it never floats over the active field or vanishes off
  screen.

## Gesture arbitration and physics

- **While the finger is down, the UI is the finger; on lift, physics takes
  over.** Draggable sheets, swipeable cards and dismissible modals track the
  pointer 1:1 with gentle rubber-banding past bounds, then project release
  velocity into an interruptible spring so fast flicks commit even over short
  distances.
- **Interruptibility is mandatory:** catching a sheet mid-close, reversing a
  swipe mid-flight or tapping rapidly must redirect smoothly from the current
  position and velocity—never lock input behind `isAnimating` flags or restart
  from zero.
- **Arbitrate edge-swipe and horizontal scroll conflicts:**
  - Leave the system left/right edge zone (~20–32 pt/dp) unobstructed for iOS
    swipe-back and Android Predictive Back.
  - Inside horizontal carousels or date strips, distinguish horizontal drag from
    vertical page scroll using directional lock and touch slop so diagonal thumb
    scrolls do not hijack the wrong axis.
  - On Android, handle Predictive Back properly across nested navigation graphs,
    bottom sheets and dialogs so back previews and dismisses the top-most layer
    first.
- **Run animations on the UI/compositor thread:** animate transforms and opacity
  on the native UI thread to hold 60/120Hz (ProMotion / LTPO displays); avoid
  per-frame JS-bridge round trips or layout recalculations during drag and
  scroll.
- **Discrete reactive transitions:** content that reveals, swaps, resizes or
  reorders in response to a discrete user tap (expanding details, switching a
  filter preview, showing a save bar) eases smoothly rather than snapping, while
  typing/filter keystrokes and reduced motion stay instant.

## Haptics discipline

Use platform haptics sparingly so they retain meaning:

- **Selection tick:** snapping across discrete detents, wheel/slider notches or
  segmented tabs.
- **Light/medium impact:** meaningful physical transitions (pull-to-refresh
  threshold crossed, drag-and-drop reorder picked up or settled, snap to detent).
- **Notification (success / warning / error):** confirmed outcome or blocked
  action—never fire haptics on every ordinary list tap or scroll pixel.
- Respect OS haptic and reduced-motion preferences, and never assume Android
  budget vibration motors feel identical to iOS Taptic Engine (keep Android
  haptics shorter and more restrained).

## Sound feedback

Sound follows the same discipline as haptics, with stricter defaults:

- Add a cue only for an event that matters when the person is not looking (a
  timer ended, a long task finished, a scan succeeded), and only alongside a
  visible state and an accessibility announcement. Ordinary taps stay silent
  or use the system's own touch sound.
- The Silent switch, ringer mode and Do Not Disturb win. On iOS set the
  `ambient` audio session category for interface cues: it mixes with the
  user's music and the Silent switch silences it. The default `soloAmbient`
  interrupts other audio, and `playback` ignores the switch; neither is for
  feedback. On Android play short cues through `SoundPool` with
  `AudioAttributes` usage `USAGE_ASSISTANCE_SONIFICATION`.
- A feedback cue never pauses or ducks the user's music or podcast.
- Offer an in-app setting, remember it, and check it before playing.
- Add only the cue that was asked for.

Cue design, frequency rules and the platform references are in
[UI sound](ui-sound.md).

Check: count the taps of each repeated happy path. Double-tap every button that
changes meaning; the second action does not run. Complete a row by swipe, by
its visible button and by screen reader; start a swipe diagonally, from the
screen edge and release it early; none commits by accident. Exercise every form
with the software keyboard open on both iOS and
Android, test diagonal scrolling over horizontal strips, interrupt sheets at
mid-travel, and verify Android Predictive Back dismisses sheets/dialogs before
exiting the screen.
