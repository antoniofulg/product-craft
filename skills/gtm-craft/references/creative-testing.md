# Creative testing and distribution system

Read when planning paid or organic creative testing, structuring hook variants,
diagnosing short-form video retention drop-offs, choosing organic-to-paid
validation order, building a transferable Copy & Pattern Vault, or writing
creative briefs for B2B SaaS, B2C, low-ticket, infoproduct or e-commerce
acquisition. Pair with [offer brief](offer-brief.md) for ICP/segment and
verified proof, [copywriting](copywriting.md) for claim hygiene,
[direct-response persuasion](direct-response.md) when operating in `aggressive` mode
(and for its automated 4-Role Offer Review Squad on complete campaigns),
[attention triggers](attention-triggers.md) for curiosity/hook angles,
[positioning and distribution](positioning-distribution.md#ethical-ad-library-reverse-engineering)
for official ad-library teardowns, and [paid ads](paid-ads.md) for ad-account
delivery and spend gates. Hand actual video production, editing and render QA
to `video-craft`.

## Post-MVP 80/20 distribution discipline

Once the core product reliably solves its primary job, building more features
rarely fixes stalled acquisition. Shift operating focus toward **~80%
distribution and creative testing** (and ~20% core product refinement informed
by live objections) until repeatable qualified acquisition is proven.

Never burn paid media budget on an untested hook or unvalidated pain angle:

1. **Cheapest angle validation first (`0-credit` static 4:5):** test core pain
   framing, ICP callout and proof headlines in static 4:5 creatives (or low-cost
   text/carousel posts) before paying for video production or paid video tests.
2. **Organic non-follower pre-test (Trial Reels / non-follower reach):** test
   candidate hooks against non-followers (such as Instagram Trial Reels or
   comparable cold-audience organic tests) to check early retention before
   putting media spend behind a video.
3. **Promote only gate-passing angles to paid ads:** graduate creatives into
   paid testing only after the angle clears organic comprehension and early
   retention checks (for example, strong 0–3s hook hold and qualified comments
   or profile visits) rather than boosting every asset blindly.

**Opt-in generated-video test tier.** When the user has opted in to generative
video and approved a budget cap, a generated ad may run as a paid test creative
in step 3 before any filmed production. Its value is a lower cost per tested
angle, not a finished commercial.

- Generate one ad per **distinct angle**: a different pain, objection or buyer
  segment that already passed step 1 or 2. Changing only the setting or the
  wording is a near-duplicate and falls under the refused pattern below.
- Read each one on the same Hook/Hold/CTR and post-click columns as any other
  creative and record `cost per tested angle` beside the result. Stop the tier
  when the next angle would exceed the cap.
- Re-produce a winner at higher quality (filmed, or generated again with every
  planned moment reviewed) only after it meets the `validated_winner` criteria
  of the Copy & Pattern Vault below.
- Hand production, continuity checks and AI labels to `video-craft`'s
  `ai-video.md`; a generated person is never presented as a customer.

Keep two reusable grounding folders outside ad-hoc drafts so creative quality
compounds over time (zero customer PII, zero credentials, zero copied rival
assets):

- **Product demos (`demos/`):** clean, real recordings of core workflows or
  unboxed/live products (no faked UI), recorded once per release and reused
  across angles.
- **Copy & Pattern Vault (`copy-vault/` or `validated-ads/`):** stores **only**
  your own proven winners across surfaces (paid video/static ads, VSLs, landing
  pages, checkout bumps, carousels, emails) as structured **Pattern Cards**
  (`PV-YYYY-NNN`) plus a cross-niche `transfers/` log and `retired/` archive.

### Copy & Pattern Vault (`PV-YYYY-NNN`) and Skin-in-the-Game promotion loop

Feed every new `H × B × C` batch from three ranked sources: (1) promoted
`Pattern Cards` from the Vault, (2) verbatim buyer language from
[offer brief](offer-brief.md), and (3) abstract skeletons distilled via
[ethical ad-library reverse engineering](positioning-distribution.md#ethical-ad-library-reverse-engineering)
(after passing the originality leak check).

Each `Pattern Card` (`copy-vault/patterns/PV-YYYY-NNN.md`) separates the
**reusable structure** from niche-specific expression:

- **Metadata:** `pattern_id`, `status` (`hypothesis | testing | validated_winner
  | cross_niche_proven | fatigued | retired`), `persuasion_mode` (`light | aggressive`),
  `surface`, `origin_model` (`saas_b2b | low_ticket_infoproduct |
  ecommerce_physical | consumer_app | service`), `awareness_level` (`1–5`),
  `original_asset`, `ledger_refs`, `approved_by_human`.
- **Psychological signature:** dominant motivator, curiosity/hook mechanic,
  triggers/biases used, and which of the 10 universal objections it kills.
- **Niche-agnostic `structural_skeleton`:** `H_slot -> Bridge -> Mechanism ->
  Proof_slot -> Objection_kills -> CTA_slot` with zero rival or niche phrasing.
- **Verified downstream evidence (mandatory before promotion):**
  `tracking_verified = true` (no open `INVESTIGATE` flag — Hard Floor #3),
  closed attribution window (`>= 72 h` lag), sample size, hook/hold/CTR, and
  **settled net economics** (`net_CPA <= target_CPA` or `net_CPT <= target_CPT`,
  refund/early-churn rate, net ROAS/payback).

**Skin-in-the-Game lifecycle & cross-niche transfer rules:**
1. Promote to `validated_winner` only after verified tracking, closed window,
   settled downstream target pass and explicit human approval (linking organic
   winners from `content-ops`'s `T+24h/T+7d` learning ledger).
2. When transferring a `PV-*` skeleton across models (SaaS <-> low ticket <->
   infoproduct <-> e-commerce), port **only** the beat architecture and
   psychological dynamics: re-anchor 100% of vocabulary, mechanism, proofs,
   unit economics (`max_net_CPT` vs `max_net_CPA`) and platform-policy checks
   from the new `offer-brief.md`, logging the attempt in `transfers/` as
   `hypothesis` until proven on its own settled data (`>= 2` independent offers
   earns `cross_niche_proven`).
3. Move fatigued or high-refund winners to `retired/` with date and
   counter-evidence rather than deleting history.

## The 3-Hook Kit and modular `H × B × C` matrix

Avoid producing one monolithic creative at a time. Decouple every video concept
into three swappable modules:

- **Hook (`H`, 0–3s):** stops the scroll and qualifies the audience.
- **Body (`B`, 3–20s+):** makes the pain visible and demonstrates the real
  product solving it.
- **CTA / Close (`C`):** gives one clear, low-friction next step.

### 3-Hook Kit rules

When launching a creative concept, produce **3 distinct hooks on 1 shared body**:

- **Three distinct psychological families:** each hook must come from a
  different angle family (for example: `H1` silent operational pain, `H2`
  concrete contrast or before/after scene, `H3` direct second-person question
  or counter-intuitive observation)—never three cosmetic word swaps of the same
  line.
- **Identical locked hook duration (`<= 4s`):** keep all three hooks to the
  exact same duration (typically 2.5–4.0 seconds) so every hook splices cleanly
  into beat 1 of the shared body without re-editing audio or pacing.
- **No fake testimonials or impersonation:** hooks and presenters may
  **demonstrate** a workflow or speak in second person, but must never
  fabricate first-person customer testimonials, invented usage claims ("I
  tested this for 30 days"), fake founder/buyer personas or synthetic customer
  reviews.
- **Optional captioned vs clean export split (6 files for 3 hooks):** when
  testing burned-in captions against platform-native captions, request both
  captioned and clean (no burned-in captions) exports per hook when handing off
  to `video-craft`.

### Modular `H × B × C` matrix (12 variants from 7 recordings)

Recording **3 hooks (`H1–H3`) + 2 bodies (`B1–B2`) + 2 CTAs (`C1–C2`)**
produces up to **12 testable creatives from 7 modular recordings**. Test
systematically in **3 rounds** instead of launching all 12 at once and
fragmenting budget:

1. **Round 1 — Isolate the hook:** run `H1/H2/H3` with fixed `B1 + C1` to find
   the winning scroll-stopper and ICP qualifier.
2. **Round 2 — Isolate the body:** lock the winning hook (`H*`) and test
   `B1` vs `B2` with fixed `C1` to optimize mid-video hold and comprehension.
3. **Round 3 — Isolate the CTA:** lock `H* + B*` and test `C1` vs `C2` to
   optimize qualified click-through and downstream conversion.

Discard any `H + B + C` combination that breaks semantic continuity between the
opening promise and the body demonstration. Once a winning `H* + B* + C*`
combination is confirmed, repurpose its proven argument into static cards,
carousels and landing-page headlines.

## Second-by-second retention curve diagnosis

Read the retention curve together with click-through and downstream conversion
before re-shooting an entire video:

| Drop-off window | Primary failure | Surgical fix |
| --- | --- | --- |
| **0–3s cliff** (weak Hook Rate, e.g. `< 40%` on vertical feeds) | Weak visual stop, slow intro/context before the hook, or unclear relevance | Replace **Hook (`H`)** only; inspect Frame 0 contrast and opening promise |
| **3–9s drop** (decent Hook Rate, weak Hold Rate) | Slow pacing, delayed product reveal or disconnect between hook and body | Replace **Body (`B`)**; show the real product/outcome earlier and tighten visual changes |
| **Strong hold, weak clicks / trials / leads** | Unclear next step, weak offer framing or mismatch with landing page | Replace **CTA (`C`)** first; if CTR is strong and post-click conversion fails, audit ad-to-landing-page congruence and offer |

## Validated high-signal formats and retention mechanics

Choose formats that match the buyer's context and brand bar; avoid generic
high-volume AI-video spam (publishing 20–50 near-identical synthetic videos per
day triggers algorithmic similarity penalties and burns finite B2B markets):

- **Hidden Urgency:** surface a concrete recurring cost, risk or lost-revenue
  leak the buyer already experiences daily but has never quantified (for
  example, missed inquiries outside business hours, manual scheduling errors or
  unbilled work)—always grounded in verifiable workflows, never invented fear.
- **Skit-to-Demo:** open with a crisp 3–5 second recognizable operational
  friction moment (short realistic dialogue or relatable scene), then hard-cut
  directly into the **real product screen** resolving that exact friction.
- **Explicit 0–3s qualification (B2B vs. low-ticket / e-commerce):** on broad
  algorithmic feeds for **B2B paid media**, name the exact buyer role and
  operational context within the first 3 seconds so non-buyers scroll past
  immediately. For **low-ticket, infoproduct or e-commerce (`aggressive` mode)**,
  qualify in 0–3 s through an observable lived pain scene + visual *information
  gap* (respecting Meta/Google personal-attribute rules; see
  [direct-response persuasion](direct-response.md#paid-ad-policy-radar))
  so qualified impulse buyers stop without pulling irrelevant clicks.
- **Segment-specific motivator splits:** when one product serves two or more
  distinct buyer segments (for example, founders seeking predictability vs.
  operators seeking relief from manual chores), split creative hooks and tests
  by each segment's dominant motivator rather than running one generic angle
  across all audiences.
- **Frame 0 with zero fade-from-black:** start frame 0 immediately on live
  motion, high contrast and readable focal text inside the safe zone so the
  video doubles as an effective feed/Explore cover.
- **Mid-video soft CTA (`35–45%` mark in videos >30s):** most viewers exit
  before the final frame; insert a brief contextual product mention or natural
  bridge phrase around 35–45% into longer clips without breaking narrative flow.
- **Short binary closing question (organic engagement):** end organic short-form
  clips with an easy two-option question grounded in the topic to earn genuine
  comments from real buyers—never use fake/secondary accounts to plant
  astroturf comments.
- **Feed-native execution with intact disclosure:** shoot and pace the ad like
  the content its placement normally carries (direct to camera, handheld,
  platform captions, useful point before the pitch) instead of a banner-style
  commercial that viewers skip on sight. The platform's sponsored label and any
  paid-partnership or affiliate disclosure stay visible; the format lowers
  resistance, it never hides who is selling. Judge it on Hook/Hold **and**
  post-click conversion: a native look that lifts CTR while landing-page
  conversion falls is buying curiosity clicks, so fix the promise match first.
  In `aggressive` mode brand and offer may wait until the CTA
  ([late-reveal native ad](direct-response.md#aggressive-mode-escalations-for-direct-traffic-funnels)).
- **Original vertical scripting:** write 9:16 short-form videos as native
  vertical scripts from the ground up; lazy crops or mechanical chops from
  long-form horizontal videos consistently underperform on early retention.

## Prepare for post-video branded search

Even with direct links, many viewers close a social feed after watching a
compelling clip and search the product name in Google, an AI answer engine or
an app store. Before scaling creative distribution, apply
[search and AI discovery](search-and-ai-discovery.md#post-video-branded-search-capture)
to align branded search (`SEO + AEO + ASO`) with the video's exact promise and
spelling (hand technical HTML/structured data to `frontend-craft` and store
metadata to `mobile-craft`).

## Anti-patterns to refuse

- **20–50 near-duplicate AI videos per day:** trips feed similarity clustering,
  degrades brand authority and exhausts finite audiences.
- **Astroturf comments / account farming:** commenting on your own posts from
  secondary accounts violates platform policies and destroys buyer trust.
- **Impersonated UGC testimonials:** hiring creators or synthetic avatars to
  pose as real paying customers when they are not.
- **Disguised ads:** imitating a news or editorial page, system UI, a fake
  player or notification, or an unaffiliated customer so the viewer cannot tell
  it is an ad. Native style is allowed; concealed commercial intent is not.
- **Re-uploading another advertiser's running creative:** it fails the
  originality leak check, and practitioners also report worse auction cost for
  the later, smaller-budget copy. No platform documents that cost effect, so
  treat it as a hypothesis, not a measured rule. Study the ad through
  [ethical reverse engineering](direct-response.md#ethical-reverse-engineering-and-copy-vault)
  and fill the skeleton from your own brief.
- **Automated cold DM spam:** mass unsolicited DMs risk account restrictions;
  use consent-first reply flows only (see [outbound](outbound.md#sell-socially-only-on-consent)).
