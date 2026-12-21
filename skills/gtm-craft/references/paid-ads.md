# Paid acquisition audits and account operations

Read for auditing paid search or paid social accounts, running weekly operating
reviews, diagnosing spend/conversion shifts or aligning ad traffic with landing
pages. Use [GTM measurement](gtm-measurement.md) for conversion tracking,
click-ID diagnostics, attribution and incrementality; [experimentation](experimentation.md)
for controlled landing-page and holdout tests; [creative testing](creative-testing.md)
for hook matrices, pre-validation and retention curves;
[commercial strategy](commercial-strategy.md#strategic-landing-page-congruence-and-conversion-rubric)
for ad-to-landing congruence (hand page layout/HTML edits to `frontend-craft`'s
`landing-pages.md`); [pricing economics](pricing-economics.md) for payback and
contribution limits.

## Separate audit health from evidence coverage

Score every audit check using four explicit states: `Pass`, `Fail`, `Unknown` or
`N/A`. Keep account health strictly separate from evidence coverage:

- `Unknown` reduces **evidence coverage**, never **health**. Unchecked settings
  are missing visibility, not proven defects.
- Gate overall grading on coverage: `>=80%` of applicable checks verified
  supports a graded assessment, `60–79%` is provisional only, and `<60%`
  requires declining to score—report verified findings and missing inputs
  instead of manufacturing a grade.
- Exclude inaccessible, disconnected or broken ad platforms from cross-channel
  rollups; never record an unreachable platform as `0`.

Report health and coverage side by side so thin visibility cannot masquerade as
either clean execution or catastrophic failure.

## Hard stops and reversible-change protocol

Enforce these stop conditions before recommending cuts, shifts or conclusions:

- **No cross-window summing:** never sum conversions across mismatched
  attribution windows (for example, 7-day click + 1-day view alongside 30-day
  click). Report each platform side by side with its declared window and
  conversion definition.
- **No invented negatives:** never propose negative keywords without inspecting
  an actual search-terms report. Run an overblocking check against converting
  and target queries (including match-type inheritance across broad, phrase and
  exact) before adding any negative.
- **No mechanical CPA pause rules:** never apply a fixed-CPA "pause all" rule
  without checking sample size, conversion lag and whether the campaign or ad
  set is still in learning.
- **Mandatory diagnostic footer:** close every audit or diagnosis with three
  explicit blocks: `Facts`, `Hypotheses` and `Missing data`. Label unavailable
  inputs `MISSING`; never estimate or backfill them with `0`.
- **Reversible change plans:** draft live-account edits as
  `current → change → expected effect → rollback`. Prefer pausing over deleting
  so historical data and recovery stay intact, and cap routine budget changes at
  `<=20%` per step to avoid destabilizing delivery models. A written plan never
  authorizes live account mutations without explicit approval.

Rank comparative evidence on an explicit benchmark ladder (strongest first):

1. Same account over a prior comparable period
2. Own controlled experiment or holdout
3. CRM-joined downstream cohort
4. Peer cohort matching motion, stage and metric definition
5. Industry benchmark (directional context only; always state source, date and
   definition)

## Read search and paid data without false conclusions

Ad platforms hide material context by default. Verify data completeness and
structure before interpreting CPA, ROAS or wasted spend:

- **Withheld search terms:** platforms suppress a substantial share of search
  queries. Always compute and report `disclosed clicks / total clicks` before
  drawing keyword conclusions. Pull unfiltered search-term reports first before
  applying cost or click filters. Joining GCLIDs to CRM records recovers
  post-click behavior and revenue, not the withheld query text.
- **Conversion column inflation:** distinguish `conversions` (primary bidding
  goals) from `all_conversions` and always segment by conversion action. Blending
  micro-events with qualified leads or purchases corrupts reported CPA.
- **Click-date attribution lag:** platforms commonly attribute conversions back
  to the click date, making the most recent days look artificially weak until
  the conversion window closes. Flag or exclude immature lag windows.
- **Hidden structural confounders:** check for multiple final URLs lingering
  inside one ad group, expired experiment arms still set to `ENABLED`, and
  mid-window configuration changes (bidding model, goal, geo or landing-page
  swaps). Never pool metrics across a mid-window change.
- **Change-history ceilings:** platform change logs have finite retention and
  visibility gaps (for example, shorter detailed event windows around 30 days
  versus longer status windows around 90 days, with some editor, API or
  external-tool edits incomplete). An empty log does not prove stability.
- **Unreadable learning states:** campaigns or ad sets in `LEARNING` (or
  delivery-limited learning) do not represent steady-state efficiency; avoid
  judging long-run CPA until learning stabilizes or spend crosses a pre-set
  guardrail.

Check small-sample bounds before calling zero-conversion spend "wasted." With
zero conversions observed in `N` clicks, the approximate 95% upper confidence
bound on true conversion rate is `~3 / N` (Rule of 3):

| Clicks with 0 conversions | Upper 95% CI on true CVR | What it proves |
| --- | --- | --- |
| 5 | ~60% | Almost nothing |
| 10 | ~30% | Only rules out extreme CVR |
| 30 | ~10% | Still compatible with healthy paid traffic |
| 50 | ~6% | Unreadable if break-even CVR is lower |
| 100 | ~3% | Readable only when break-even CVR exceeds ~3% |

Compute `break-even CVR = CPC / target CPA` first, then estimate clicks needed
for a readable zero-conversion signal (`~3 / break-even CVR`) and the calendar
days required at current click velocity (`required clicks / daily clicks`). Do
not label spend wasted before reaching a readable sample unless a hard defect
(broken page, wrong geo, irrelevant query) is directly observed.

Tag every claim or metric in an audit with its provenance:

- `Verified`: reconciled from a live, dated platform or CRM pull.
- `Inferred`: derived indirectly from partial evidence; state the reasoning.
- `Stale`: taken from an earlier dated pull that may no longer match live state.

## Weekly operating check and 4-call decision protocol

Run recurring account checks strictly upstream to downstream, cross-checking
every anomaly against change history and conversion lag before acting:

`Spend → Traffic → Conversions → Creative fatigue → Landing page → Tracking`

Evaluate performance against a **trailing 6–8 period variance band** rather than
single 1-vs-1 period deltas. Period-over-period swings that remain inside the
trailing band are routine noise and default to `HOLD`. Act only when a metric
exits the trailing variance band, forms a 3-period directional run, hits a hard
break (disapproved ads, zero spend, broken tracking) or crosses an explicit
pre-agreed stop threshold.

Close every review with one explicit operational call:

| Call | When to issue it |
| --- | --- |
| `HOLD` | Movement sits inside the trailing variance band, sample is immature or learning is still stabilizing. |
| `FIX` | A confirmed structural, targeting, landing-page or budget defect is identified with clear rollback steps. |
| `TEST` | Baseline is stable and the next gain requires a controlled creative, audience, bid or landing-page test. |
| `INVESTIGATE` | Tracking integrity, conversion counts, attribution settings or data freshness are in doubt. |

**`INVESTIGATE` overrides every performance call.** Never pause campaigns,
change bids or rotate creative based on suspect conversion data; repair
measurement first using [GTM measurement](gtm-measurement.md#conversion-tracking-audit-click-id-chain-and-discrepancy-triage).

## Channel mechanics and paid-to-landing alignment

Match account structure and creative operations to how each channel delivers:

- **Brand vs non-brand separation:** report blended CPA/CAC for top-line health,
  but isolate brand from non-brand campaigns and optimize acquisition bids on
  non-brand only. Cheap brand search CPA largely captures existing demand; never
  claim it as incremental acquisition without a holdout or incrementality test
  ([GTM measurement](gtm-measurement.md#measurement-paradigms-and-first-party-identity-stitching)).
- **Creative-as-targeting vs explicit filters:** on algorithmic feeds, broad
  targeting paired with explicit audience identifiers inside the creative lets
  delivery models locate buyers. On intent and firmographic channels (Search,
  LinkedIn), query match and audience filters carry primary targeting weight.
- **Concept distinctness (~60% rule):** organize creative production across
  `Concept × Angle × Awareness`. Ensure each test variant is meaningfully
  distinct (roughly ~60% visual or structural change) so minor copy or color
  tweaks do not collapse into one concept competing in the same auction.
- **Visual-creative safe zones and low text coverage:** keep the core message,
  brand mark and focal subject inside the **central 70–80% safe zone** so
  variable platform aspect ratios, crops and UI overlays (handles, captions, CTA
  chrome) do not clip them. Maintain **low text area coverage** on paid visual
  creatives—dense on-image copy degrades mobile-feed legibility and risks
  ad-network delivery throttling.
- **Budget-to-ad-count ceiling and 80/20 protection:** avoid starving delivery
  across too many concurrent ads; use `(daily budget × 14) / (2 × target CPL)`
  as an operational ceiling on active variants that can accumulate signal over
  14 days. Protect core delivery with an 80/20 Scaling vs Testing budget split
  so creative experiments do not destabilize winning campaigns.
- **Graduation, kill gates and exhaustion:** inspect delivery by Day 7 to verify
  whether a new variant is earning impressions at all. Pair a `>=3× target CPL`
  spend gate with downstream CRM qualified-rate checks before scaling or
  cutting. **Never edit a winning ad in place**—editing resets delivery learning;
  duplicate it into a new ad instead. Monitor **rolling month-over-month reach**
  as an early indicator of audience exhaustion before CPM and frequency spike.
- **Native lead-form "social amnesia" fix:** instant native forms auto-fill
  personal details, causing prospects to forget they inquired. Counter this with
  Higher Intent / review steps, work-email fields that block consumer auto-fill,
  1–3 multiple-choice qualifying questions and a confirmation screen stating
  explicitly who will contact them, through which channel and when.
- **In-app browser QA and message match:** test paid landing pages inside
  **Instagram and other in-app browsers** (WebViews), not only desktop Safari or
  Chrome—verify viewport height, sticky bars, autofill, cookie persistence and
  form submission under real ad clicks. Mirroring ad headlines and promises on
  the landing page produces strong test candidates, not proof of lift; confirm
  impact with a randomized landing-page test ([experimentation](experimentation.md#choose-validation-appropriate-to-the-evidence)).

## Ad-platform MCP safety and mandatory read-back verification

When operating an ad account through an official MCP server or API (such as
Meta Ads MCP), treat every write as fallible until read back from live state:

- **Draft-first spend gate:** create every new campaign, ad set and ad in
  `PAUSED` / `DRAFT` state by default. Never activate live spend, raise budget
  ceilings or publish ads without explicit human approval (or a written,
  capped rule explicitly pre-approved by the account owner). Never accept or
  store OAuth tokens or secrets in chat; if a user pastes one, instruct them to
  revoke it immediately.
- **Next-day `00:00` scheduling:** schedule newly approved campaigns to start
  at `00:00` the following day in the ad account's canonical timezone rather
  than launching mid-day, which compresses daily pacing and skews initial CPM.
- **Mandatory post-write read-back table:** real MCP writes fail silently (for
  example, reporting `StartTrial` optimization while saving `Installs`,
  omitting the app/pixel/Instagram account, failing to attach the intended
  media, dropping existing-customer exclusions, or leaving literal markdown
  asterisks `*` inside ad copy). Immediately after **any** create or edit
  write, read the object back from the platform and present a verification
  table before asking for activation:

| Field verified on read-back | Intended value | Live platform value | Status (`MATCH` / `MISMATCH`) |
| --- | --- | --- | --- |
| Campaign status & start time | `PAUSED` / `DRAFT`, next day `00:00` | *(read back)* | |
| Objective & optimization event | e.g., `Sales` -> `StartTrial` or `Purchase` | *(read back)* | |
| Pixel / dataset / app ID & IG/page identity | Explicit verified IDs | *(read back)* | |
| Targeting, geo, language & exclusions | Broad / ICP geo; existing users excluded | *(read back)* | |
| Creative asset & primary copy | Correct media attached; zero stray markdown `*` | *(read back)* | |
| Daily budget & billing cap | Within approved guardrail | *(read back)* | |

Any `MISMATCH` blocks activation until corrected and re-verified on a fresh
read-back.

## Clean 2-CBO structure, diagnostic columns and net SaaS max CPT

- **Keep 2-CBO (80% Scaling / 20% Testing) and reject destructive scaling
  myths:** consolidate delivery so ad sets can reach learning volume (~50
  optimization events/week where feasible). Explicitly reject:
  - **`1-1-1` fragmentation** (one campaign per creative), which starves
    learning and inflates auction costs in B2B or modest-budget accounts.
  - **`+50%/day` budget jumps**, which reset delivery learning and trigger CPA
    spikes; keep routine increases to `<= 20%` every 3–5 days.
  - **Premature intraday pausing** (such as automatic late-night cuts on a
    single day's spend), which ignores 72-hour attribution lag, day-of-week
    effects and minimum sample thresholds (`>= 3×` target CPL/CPT).
- **Funnel-ordered diagnostic column preset:** configure platform reporting in
  strict funnel order so creative and post-click bottlenecks separate cleanly:
  `Delivery · Budget · Spend · CPM · Hook Rate (3s plays / impressions) · Hold Rate (ThruPlays or 15s / 3s plays) · Link CTR · Unique Link Clicks · Link CPC · Landing-Page Views · Optimization Event (e.g., StartTrial / Lead / Purchase) · Cost per Optimization Event`.
  Define the exact Hold Rate numerator explicitly before comparing periods.
- **Net SaaS max CPT math (front-end breakeven before spending):** when a
  free trial creates a conversion delay (>7 days) that starves purchase
  optimization, optimize on `StartTrial` (or a qualified activation proxy) and
  bound acquisition cost using **net** first-period contribution, never gross
  headline price:

```text
net_first_payment = gross_first_charge * (1 - coupon_or_discount_rate) - gateway_or_store_fees - direct_taxes
net_trial_to_paid = settled_first_bill_payers / eligible_trials    # net of trial cancellations & failed charges
max_net_CPT       = net_first_payment * net_trial_to_paid          # front-end breakeven ceiling
target_CPT        = max_net_CPT * (1 - target_front_margin)        # operating target with cushion
```

Require front-end profitability (`CPT <= target_CPT`) unless reliable cohort
retention and cash reserves explicitly support a modeled payback horizon (see
[pricing economics](pricing-economics.md#evaluate-free-access-as-an-acquisition-investment)).

- **Direct-purchase / low-ticket / e-commerce net max CPA & breakeven ROAS:**
  when the offer sells directly without a long trial delay (low-ticket digital
  products, infoproducts, e-commerce or paid front-end funnels), optimize on
  settled `Purchase` events (reconciled via billing/gateway webhooks + CAPI)
  and bound acquisition spend on **net front-end unit margin**:

```text
# Assumes discount_rate applies to the front-end cart (adjust if coupons exclude bumps/upsells).
net_front_aov     = (front_price + bump_attach * bump_price + upsell_take * upsell_price) * (1 - discount_rate)
settled_front_aov = net_front_aov * (1 - refund_or_chargeback_rate)
net_unit_margin   = settled_front_aov - gateway_and_platform_fees - direct_taxes - cogs_and_shipping
max_net_CPA       = net_unit_margin                         # front-end breakeven ceiling (unviable/undefined if <= 0)
target_CPA        = max_net_CPA * (1 - target_front_margin) # operating target with cushion
breakeven_ROAS    = settled_front_aov / max_net_CPA         # minimum settled ROAS on front-end (only when max_net_CPA > 0)
```

  If `max_net_CPA <= 0`, front-end paid acquisition is unviable (`breakeven_ROAS`
  is undefined); fix unit economics, refund rate or AOV before spending. Never
  judge low-ticket or e-commerce scaling on platform-reported gross ROAS before
  deducting refunds, chargebacks, gateway fees, COGS and shipping.

## Sequential funnel diagnostic tree

Never rewrite product features or redesign a landing page before isolating
where the funnel breaks. Walk this tree in strict order and **stop at the
first confirmed failure**:

1. **Tracking (`INVESTIGATE`):** Are server-side/CAPI events (`StartTrial`,
   `Subscribe`, `Purchase`), `event_id` deduplication, currency and timezone
   verified against billing/CRM? If not, stop and fix measurement first
   ([GTM measurement](gtm-measurement.md)).
2. **Creative (`Hook / Hold / CTR`):** Is Hook Rate weak (e.g., `< 40%` on
   vertical feeds) or Hold Rate dropping in `3–9s`? Fix the hook, pacing or
   0–3s ICP qualification before touching downstream pages
   ([creative testing](creative-testing.md)).
3. **Landing-page congruence (`Clicks -> LP views -> Starts / InitiateCheckout`):**
   Strong clicks with weak trial starts or checkout initiations? Audit
   ad-to-landing promise alignment, proof, *Reason-Why Pricing* (for low
   ticket) and in-app browser load speed using
   [commercial strategy](commercial-strategy.md#strategic-landing-page-congruence-and-conversion-rubric)
   (hand page layout/UI repairs to `frontend-craft`'s `landing-pages.md`).
   **When a sales video (VSL) carries the page**, split this step before
   rewriting anything:
   `LP views -> video plays (play rate) -> viewers reaching the offer/price reveal -> CTA clicks`.
   - **Few plays on a page that loads fast:** the headline and poster frame
     above the player, or a broken ad-to-page promise, own the fix. Leave the
     script alone.
   - **Plays are healthy but viewers leave in the opening:** replace the video
     opening only (3-Hook Kit over the same body, see
     [creative testing](creative-testing.md#3-hook-kit-rules)).
   - **Viewers reach the offer reveal but do not click:** audit offer, price
     framing and guarantee, not the story.
   - **Guards:** state the play-rate numerator and denominator before comparing
     periods (`unique plays / landing-page views`, never `/ link clicks`). No
     fixed threshold applies: call a stage weak against the same page's prior
     period or a sibling page, and name the stage with the largest relative
     loss. On
     autoplay players play rate is meaningless; read retention at a fixed early
     mark instead. With no player analytics, or too few views to separate the
     branches, record `INVESTIGATE` and request the data instead of guessing
     which branch failed.
4. **Onboarding / ICP fit (SaaS) OR Checkout completion (direct purchase):**
   For SaaS (`Starts -> Activation / Trial`), inspect whether broad delivery is
   pulling non-ICP clicks or onboarding misses the first useful result
   ([activation](activation.md)). For low-ticket/e-commerce
   (`InitiateCheckout -> Settled Purchase`), inspect hidden fees, payment
   method fit (e.g., Pix/wallets), last-meter trust/guarantee clarity and
   mobile form errors (`frontend-craft`'s `checkout.md`). Split the step as
   `InitiateCheckout -> payment attempts -> approved payments` and compute the
   approval rate per method (`approved / attempted`), because the two halves
   fail for different reasons:
   - **Few attempts:** the form, total or trust is the blocker (list above).
   - **Many attempts, low approval:** a processing problem (issuer declines,
     anti-fraud rules, authentication challenges, installment limits, or
     Pix/boleto codes generated and never paid). New copy, discounts or urgency
     do not fix it. Take the decline reasons to the payment provider and the
     failure recovery to `frontend-craft`'s `checkout.md`, which reconciles
     payment status before any new charge attempt.
   - **Guards:** define an attempt per method and count each order once,
     whatever the number of retries (card: an authorization was requested;
     Pix/boleto: a code was generated, and "approved" means it was paid). Never
     report one blended checkout conversion when methods differ; a
     generated-but-unpaid Pix code is not a card decline. Without gateway
     attempt and decline data, or with too few attempts per method to compare,
     record `INVESTIGATE`; do not infer approval rate from pixel `Purchase`
     events.
5. **Offer, billing & product (`Trials -> Settled Paid` OR `Purchase -> Net Retained`):**
   High trial volume with poor trial-to-paid conversion—or strong direct sales
   eroded by high refunds/chargebacks? Audit payment failures, unmet ad
   promises, pricing/terms surprise and post-purchase fulfillment before
   touching ad bids ([monetization](monetization.md), [retention](retention.md)).
