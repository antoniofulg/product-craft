# Architecture, offline resilience, lifecycle and security

Desktop web assumptions break on phones: networks drop inside elevators, the
OS kills backgrounded apps within seconds to reclaim RAM, incoming calls and
biometric prompts interrupt mid-checkout, and cold-start deep links arrive
before authentication finishes hydrating.

## Offline-first and poor-network resilience

- **Read cache before spinner:** render last-known cached data immediately on
  launch and screen revisit with a subtle staleness/sync indicator rather than
  blanking the screen behind a full-screen spinner on every flaky 3G drop.
- **Never paint a failed request as empty or zero:** distinguish "0 items",
  "offline—showing cached data from X ago" and "could not load—retry". Keep
  user-entered form drafts intact when a request fails.
- **Idempotent mutation queues:** for user actions that must not be lost
  (bookings, messages, check-ins, settings saves), attach a client-generated
  idempotency key, persist pending drafts locally, reconcile cleanly on
  reconnect, and surface explicit pending/failed/retry states rather than
  silently dropping writes.
- **A refusal the app does not understand never erases what the person did.**
  Dropping a queued item on any `4xx` can lose a whole session of work.
  - On an unknown refusal or a validation error, keep the item, show it as not
    synced and retry with a growing wait, and again after an app update. This
    also covers a new app that meets an older server.
  - Let the other items pass; hold back only those that depend on the refused one.
  - Erase only when the server states, in a response the app recognizes, that
    this item can never be accepted. Then tell the person what was not saved.
- **No half-destructive mode switches:** toggling between options or sources in a
  mobile editor retains the inactive branch's draft in memory/storage so
  switching back restores input; undo after save reverts only that save without
  wiping newer edits.

## OS process death and interruption survival

- **Survive OS process death:** Android aggressively kills backgrounded app
  processes (and recreates activities on return); iOS suspends and terminates
  backgrounded apps under memory pressure. Persist in-progress form drafts,
  multi-step wizard progress, active filters and navigation arguments in OS
  state-restoration storage (`SavedStateHandle` / state restoration / local
  draft store), not only in volatile in-memory singletons.
- **Test with `Don't keep activities` / `adb shell am kill`:** verify returning
  from background or process death restores the user's screen and draft cleanly
  without crashing on null in-memory state or kicking the user back to login.
- **Survive mid-flow interruptions:** an incoming phone call, Face ID /
  biometric prompt, system permission sheet, low-battery alert or app switch
  (such as checking an SMS/authenticator 2FA code) must never wipe form input,
  reset scroll position or corrupt an in-flight payment or booking state.

## Timers and continuous sessions

For flows with rest timers, countdowns or a session that stays open (a workout,
a shift, a trip, a recording):

- **Suppress automation when the next action is immediate.** Do not start a
  timer or open a modal between chained or grouped items, where the user acts
  again at once. Start it after the last item of the group.
- **Derive time from timestamps.** Store start and event timestamps and compute
  elapsed time from the clock, so backgrounding, process death or a locked
  screen cannot stop or corrupt a timer.
- **Signal the end to someone who is not looking.** With the app open, vibrate
  and, where it fits, play a [sound](ui-sound.md) beside the visible state. With
  the phone locked or the app in the background, a scheduled local notification
  carries the signal; do not count on the app's own haptics there. Without
  notification permission, say that nothing will signal the end while the phone is
  locked. Decide whether the screen stays on while the timer is in use, and release
  it when the timer ends.
- **Reconcile a session left open.** On return, detect a session with no recent
  activity. Close it at the timestamp of the last real event, or at the end
  time a system source reports (HealthKit, Health Connect), with consent. Never
  save "now minus start" as the duration. Tell the user what was assumed and
  let them correct it.

## Permissions, privacy and secrets

- **Ask in context, never on cold launch:** request Camera, Location, Contacts,
  Photos or Notifications only at the moment the user triggers a feature that
  needs them, after a brief plain-language pre-prompt explaining the benefit.
- **Use least-privilege OS pickers first:** use the native system Photo Picker
  (Android `PickVisualMedia` / iOS `PHPickerViewController`) and document picker
  instead of requesting broad `READ_MEDIA_IMAGES` / full photo-library access.
- **Handle permanent denial gracefully:** when the user denies a permission
  (including Android "Don't ask again" or iOS "Selected Photos Only"), explain
  what still works, offer a direct button to open OS App Settings, and never
  trap the user in an infinite modal loop.
- **Store secrets in OS hardware-backed storage:** auth refresh tokens, session
  credentials and sensitive keys go in **iOS Keychain** and **Android
  Keystore** (encrypted storage)—never in plain `UserDefaults`,
  `SharedPreferences`, `AsyncStorage`, logs or unencrypted SQLite files. Enforce
  TLS everywhere (no `NSAllowsArbitraryLoads` or `usesCleartextTraffic` in
  production builds) and keep authorization enforced on the server.
- **Android IPC surface hygiene:** keep activities, services, receivers and
  content providers `android:exported="false"` unless intentionally reachable
  from outside the app; validate every incoming Intent extra and deep-link
  parameter as untrusted input.

## Universal Links, App Links and cold-start auth races

- **Verify both warm-start and cold-start deep links:** test opening a Universal
  Link (iOS `apple-app-site-association`) and App Link (Android
  `assetlinks.json`) when the app is (a) foregrounded, (b) backgrounded, and
  (c) completely terminated.
- **Handle unauthenticated deep-link races cleanly:** if a deep link points to
  an authenticated route before the session finishes hydrating, hold the target
  route in pending navigation state, finish auth/sign-in, and resume directly
  into the destination instead of dropping the link on the home tab.
- **Graceful fallback for invalid or expired links:** route unknown, expired or
  unauthorized link targets to a clear screen with recovery actions rather than
  a blank route or crash.

## Web-to-mobile token and domain parity

When the product also ships a web app managed with `frontend-craft`:

- **Share the contract, not the layout:** share semantic design tokens (color
  roles, spacing scale, radius semantics, typography roles), domain models,
  validation rules, currency/date formatting contracts and copy vocabulary.
- **Keep mobile native:** never translate web navigation bars, desktop data
  tables, hover-dependent menus or web modal dialogs 1:1 into mobile screens.
  Adapt them to native stacks, sheets, cards and OS pickers per
  [platform idioms](platform-idioms.md).

Check: leave a session open, kill the app and return hours later; the saved
duration ends at the last real event. Let a timer end with the phone locked and
face down. Make the server refuse one queued item with an unknown `4xx`; the item
survives and the others sync. Test one critical form with airplane mode toggled mid-submit, test
Android process death (`adb shell am kill` while backgrounded), test a cold-start
deep link while signed out, and verify zero secrets sit in plain storage.
