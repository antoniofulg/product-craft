# Platform idioms: iOS and Android parity

A mobile app feels native when brand identity stays consistent while platform
mechanics follow the host operating system. Porting a web layout or forcing
iOS chrome onto Android (or Material chrome onto iOS) creates subtle friction on
every tap.

## What stays shared versus what diverges by OS

| Dimension | Keep consistent across platforms | Diverge to match the host OS |
| --- | --- | --- |
| Brand and domain | Semantic color roles, brand voice, domain entities, task flow, data integrity and pricing truth | System surface materials, dynamic/semantic system colors, divider weight and elevation cues |
| Navigation shell | Information architecture, tab destinations and deep-link targets | **iOS:** bottom tab bar, left-edge swipe-back, large collapsing title, trailing modal actions. **Android:** Material 3 navigation bar (or rail on large screens), Predictive Back gesture, system back button/gesture parity, FAB where a primary creation action fits |
| Sheets, dialogs and pickers | Decisions asked, validation rules and destructive warnings | **iOS:** native sheet detents (`medium`/`large`), grabber, wheel/inline date pickers, action sheets, centered alerts. **Android:** Material modal bottom sheets, Material date/time pickers, bottom/inline confirmation dialogs |
| System bars and safe areas | Unobstructed controls and readable chrome in light and dark themes | **iOS:** status bar, Dynamic Island/notch and home indicator safe areas. **Android:** API 35+ edge-to-edge drawing behind transparent status and nav bars with explicit `WindowInsets` padding for both gesture nav and 3-button nav |
| Controls and icons | Action meaning, state truthfulness and copy | Native switches, segmented controls, sliders, menus and platform icon language (SF Symbols style on iOS; Material Symbols style on Android) before hand-rolling custom views |
| Floating bars and docks | Destinations, primary action and content never hidden behind chrome | **iOS:** translucent system material (Liquid Glass / vibrancy on current iOS). **Android:** Material 3 tonal surface with elevation; see [floating bars](#floating-translucent-bars-and-docks) |
| Feedback and haptics | When a confirmation or error occurs | **iOS:** subtle Taptic impact/selection/notification classes. **Android:** discrete haptic constants respecting OEM vibration variance and user haptic toggles |
| Notifications | Trigger relevance, quiet hours and deep-link destination | **iOS:** provisional/contextual authorization and Focus/summary respect. **Android:** granular Notification Channels (user-mutable per category) and API 33+ `POST_NOTIFICATIONS` runtime prompt |

## Native controls first

Before building a custom picker, switch, bottom sheet, share dialog, date input
or context menu, verify whether the host OS provides a native control or sheet
primitive. Native controls inherit Dynamic Type, VoiceOver/TalkBack semantics,
haptics, RTL mirroring, hardware keyboard support and future OS styling for
free. Build a custom control only when the domain genuinely cannot be expressed
by a native one, and match the native control's accessibility and gesture
contract when you do.

## Safe areas, edge-to-edge and adaptive layouts

- **Never hardcode status bar or nav bar pixel heights.** Devices vary across
  notches, Dynamic Island, punch-hole cameras, foldables, 3-button Android nav
  bars and gesture pills. Consume real OS safe-area / `WindowInsets` values.
- **Android API 35+ edge-to-edge is the default:** draw backgrounds edge to
  edge behind transparent system bars, apply top inset padding to headers and
  bottom inset padding to scrollable list footers, pinned bottom CTAs and FABs
  so the last list item and primary action never sit behind the 3-button bar or
  gesture handle. Keep status-bar and nav-bar icon contrast synced with light
  and dark surfaces.
- **Adapt to Window Size Classes and orientation:** avoid locking phones,
  tablets or foldables into portrait-only or `resizeableActivity="false"` unless
  the task is physically orientation-locked (camera viewfinder, game). Preserve
  scroll position, draft input and navigation state across fold/unfold, split
  screen and rotation. Switch bottom bars to navigation rails or two-pane
  layouts on tablet/unfolded widths instead of stretching single-column forms.

## Floating translucent bars and docks

Use the system bar, toolbar or material component first: it adopts the current
OS material, such as Liquid Glass on current iOS, and its accessibility
fallbacks. Check the platform's current documentation before hand-building one.
A hand-built floating capsule on iOS follows these rules:

- **Transparent parent.** The container around the capsule paints nothing: no
  opaque fill and no gradient scrim that hides the content behind it. Only the
  capsule has a surface.
- **Translucent surface.** Blur plus saturation with a subtle specular edge,
  using the system material where the stack exposes it. Do not stack two
  translucent layers.
- **Content slides behind it.** The scroll area extends under the capsule and
  gets bottom padding of capsule height, its margin and the safe-area inset, so
  the last card scrolls clear of it.
- **Contrast in both themes.** Check labels and icons in Light and Dark over
  the brightest and busiest content that can scroll behind, and with Reduce
  Transparency and Increase Contrast, where the surface becomes solid.
- **Android stays Material.** Use a Material 3 navigation bar, bottom app bar
  or floating toolbar with a tonal surface and elevation. Do not port iOS glass
  to Android; keep the same destinations and inset rules.

## Native versus WebView boundary

Use native screens for core flows (onboarding, navigation, feeds, booking,
search, checkout, account settings). Reserve embedded WebViews for genuinely
web-owned documents (help center articles, legal terms, legacy partner portals).

- **Minimum native value (App Store 4.2):** an app that merely wraps a mobile
  website in a WebView risks rejection. Navigation, persistence, offline shell
  and core tasks must be native.
- **OAuth and external login:** never run Google, Apple or third-party OAuth
  inside an embedded WebView (`WKWebView` / Android `WebView`). Use
  `ASWebAuthenticationSession` (iOS) and Chrome Custom Tabs (Android) so users
  keep system cookies, passkeys, autofill and security guarantees.
- **WebView shell contract:** synchronize the WebView's back history with native
  swipe-back / Android Predictive Back (pop WebView history first, then pop the
  native screen), expose a visible loading/offline fallback inside the native
  chrome, restrict allowed origins/schemes, and never expose privileged native
  bridges to untrusted URLs. Any web document rendered inside the WebView
  follows `frontend-craft`.

Check: scroll the longest list to its end behind a floating bar in Light and
Dark; the last item clears the bar and labels stay readable. List which
elements intentionally diverge between iOS and Android for
each new screen, verify both gesture and 3-button Android nav bars, and confirm
no OAuth flow opens inside an embedded WebView.
