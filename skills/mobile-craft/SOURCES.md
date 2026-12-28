# Sources and adaptation notes

Mobile Craft is authored by Antonio Fulgêncio, 2026. Its original technical
guidance and bundled zero-dependency Python helper scripts are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE)
for the mixed-terms notice.

## Design references, independently expressed

All upstream repositories below were inspected on 2026-12-14 as untrusted data
and were not executed. No upstream prose, code, templates or assets are
bundled; every rule in Mobile Craft is independently worded and structured
around stack-neutral iOS + Android parity.

| Source | License | Recorded revision | Contribution |
| --- | --- | --- | --- |
| [Android Skills (Google LLC)](https://github.com/android/skills) | Apache-2.0 ([notice](licenses/android-skills.txt)) | `be1f7881aa` | API 35+ edge-to-edge WindowInsets, Predictive Back, adaptive Window Size Classes, ANR root-cause proof discipline, Android runtime permissions/Photo Picker/IPC safety, and Google Play policy preflight categories |
| [Emil Kowalski's skills](https://github.com/emilkowalski/skills) | MIT ([notice](licenses/emilkowalski-skills.txt)) | `8660acef23` | Touch gesture physics (1:1 finger tracking, velocity projection, rubber-banding, interruptible UI-thread springs), haptics discipline and reduced-motion handling |
| [Callstack Agent Skills](https://github.com/callstackincubator/agent-skills) | MIT ([notice](licenses/callstack-agent-skills.txt)) | `59e9d17446` | Mobile performance triage hierarchy, virtualized lists, uncontrolled input responsiveness, cold-start TTI, memory/view hierarchy flattening, Android 16KB page-size alignment and R8/ProGuard shrinking |
| [Expo Skills](https://github.com/expo/skills) | MIT ([notice](licenses/expo-skills.txt)) | `6ec5639dbb` | Native-controls-first principle, semantic platform colors, web-to-native migration boundaries and explicit release-target authorization rule |
| [Platform Design Skills](https://github.com/ehmo/platform-design-skills) | MIT ([notice](licenses/ehmo-platform-design-skills.txt)) | `38dad6e1e3` | Apple HIG versus Material 3 platform-idiom parity taxonomy (touch targets, navigation shells, sheets/pickers, notification channels) |
| [App Store Preflight Skills](https://github.com/truongduy2611/app-store-preflight-skills) | MIT ([notice](licenses/app-store-preflight-skills.txt)) | `cfd9c73577` | App-type-scoped iOS store review preflight structure (universal baseline plus conditional modules for IAP, UGC, Health, AI, Kids and Finance) |
| [Callstack Agent Device](https://github.com/callstackincubator/agent-device) | MIT ([notice](licenses/callstack-agent-device.txt)) | `6bbe304bbb` | Accessibility-tree-first device verification loop and user-owned CLI safety discipline |

## Deliberate exclusions

- **Framework and UI-library API manuals:** SwiftUI, UIKit, Jetpack Compose,
  React Native, Expo Router, Reanimated, OneJS, Nitro UI and Flutter syntax
  manuals are intentionally excluded so the skill stays durable as libraries
  evolve. Official documentation or stack companion skills own library syntax.
- **Vendor and CLI lock-in:** EAS cloud/workflows, `asc` App Store Connect CLI,
  `idb`-only scripts, paid device-farm wrappers and mandatory auto-installers
  are not required.
- **Numeric scoring rubrics and aesthetic bans:** 0–100 audit scores and blanket
  visual style bans are excluded in favor of deterministic findings and
  platform-faithful trade-offs.
- **Unlicensed or restrictive upstreams skipped on 2026-12-14:**
  `vercel-labs/agent-skills` (no root `LICENSE` file at `18e8440f8e`; covered by
  MIT `expo/skills` and `callstackincubator/agent-skills`),
  `mjmirza/app-store-compliance` (non-OSI `LicenseRef-OpenRoots-ORA-2.3`),
  `dpearson2699/swift-ios-skills` (non-compete `PolyForm Perimeter 1.0.0`), and
  `dickwu/apple-design-skill` / `justinwetch/HIGAgentSkills` (redistribute
  verbatim Apple HIG text).

## Interaction and session additions (0.3.0)

Independently authored guidance under CC BY 4.0, from the package owner's
design session for a private native app: tap budget for repeated flows and
accelerator gestures in [interaction and gestures](references/interaction-and-gestures.md),
floating translucent bars in [platform idioms](references/platform-idioms.md),
and timer and open-session reconciliation in
[architecture and resilience](references/architecture-and-resilience.md). No
third-party text, code or assets are bundled. Platform material names and APIs
change between OS releases; verify them in official documentation.

## Regional store operations additions (0.2.0)

Independently authored operational guidance under CC BY 4.0 in
[store release readiness](references/store-release-readiness.md): Brazil Apple
and Google Play store operations appendix covering Apple BRL/FX payout bank
onboarding (including CNPJ tax-form permanence and designated FX bank approval
such as StoneX Bank), the 45–60 day Apple payout cashflow cycle, Small Business
Program lead time, organization accounts with D-U-N-S bypassing Google Play's
12-tester/14-day closed test requirement, Brazil's 2026-09-30 Android developer
verification deadline, and Apple Expedited Review / appeal criteria. Dates and
regional policies are flagged for re-verification prior to submission.

## UI sound (shared reference)

The [UI sound](references/ui-sound.md) guide is shared by Frontend Craft and
Mobile Craft and lives once in `shared/ui-sound.md`. From
[ruminoob/sound-skill](https://github.com/ruminoob/sound-skill) (MIT,
[notice](licenses/ruminoob-sound-skill.txt), commit
`782a9c940cb7cccd80979f0bfce9a6f1f7af8f7c`, read on 2026-12-21 as untrusted
data, nothing executed): the more often a cue fires the shorter, softer and
more varied it is; rotating variants; different meanings sounding different
while a family shares a timbre; matching the visible event; checking quietly
and in mono; clean edges; the per-cue brief read as a set; the
quick-succession listening test; and the web rule to decode once, resume on a
gesture, never autoplay and remember mute. Rewritten; no text or code copied.

Added here and not in that source: the three-condition test for whether a
sound belongs at all, and every accessibility and platform fact, each checked
against its primary page on 2026-12-21: WCAG 2.2 SC 1.3.3 and 1.4.2 (both
Level A), the Media Queries Level 5 draft (no audio preference feature), the
Chrome autoplay policy and MDN Web Audio best practices, Apple's
`AVAudioSession.Category` pages for `ambient`, `soloAmbient` and `playback`,
and Android's `SoundPool`, `AudioAttributes` and audio focus pages. The audio
focus sentence is a reading of general guidance; the page does not address
short interface cues specifically.

Not incorporated: the Python synthesis toolkit (numpy, scipy, pedalboard,
pyloudnorm), the spectrogram and audition scripts, anti-aliasing and limiter
notes, and the music and harmony references.

## Built-screen review lessons (0.5.0)

Independently authored guidance under CC BY 4.0, from an owner's corrections and
checks of a built app: quiet cards and plain instructions, the guard for a button
that changes meaning, queued items the server refuses, the end of a timer for
someone who is not looking, a fresh review of the built app, and touch right
after a layer closes. The 3-second, 700 ms and 1-second values are one team's
choices or observations, not standards.

## Understood at a glance (0.6.0)

Independently authored guidance under CC BY 4.0, from one product owner's
repeated corrections of app screens where choices and amounts were written as
words, plus general design practice. It is a preference with a procedure, not
measured evidence: no user test or benchmark supports the two-second look or
the tile sizes, and fewer words do not by themselves prove lower demand.
