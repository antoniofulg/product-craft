# Commercial strategy and product context

Read for product/business strategy, sales and growth decisions, as well as
commercial interface creation or review. This reference owns the commercial
brief and decision rules; specialties apply them to the requested business
decision or journey. Strategy does not require a UI, repository or redesign.

This commercial guidance adapts ideas from Richard ([@richardrx](https://x.com/richardrx)),
as curated in [Revenue-Centric Design](https://github.com/heliocosta-dev/revenue-centric-design).
The [upstream terms](../licenses/revenue-centric-design.txt) apply to this file
and the commercial guidance derived from it. Do not apply that material to
betting, casino, gambling or other excluded real-money games-of-chance projects,
including the loot-box mechanics named in those terms. Decline that application
and explain the source restriction. Attribution and adaptation details are in
[sources](../SOURCES.md).

## Establish the outcome

Recover context before prescribing changes. Read applicable project instructions
(`AGENTS.md` or equivalent), then the relevant product brief (`PRODUCT.md`,
README, positioning/research documents or their actual equivalents). For an
interface request, inspect the page and its implemented destination. For a
business request, inspect the offer, buying process and delivered customer result.
Use available analytics, support themes, sales
objections and user research when pertinent; file names are examples, not required
artifacts. Read only the documents needed for this decision.

Separate intended positioning from shipped capability and observed behavior.
When sources disagree, name the discrepancy and its consequence: an old brief
cannot substantiate a feature the product does not deliver, and current copy alone
cannot prove which audience is buying. Follow applicable instructions for scope;
use dated, relevant evidence for factual claims. Ask when an unresolved fact would
change the recommendation materially; otherwise state the assumption and proceed.

Recover the following facts. Keep them in the existing brief or response; a
separate strategy document is unnecessary for a page review.

- **Outcome:** purchase, qualified opportunity, activation, retained revenue,
  contribution or expansion. Name the customer/business action that contributes
  to it, the relevant cohort and the decision horizon.
- **Audience:** user, buyer and approver where different; purchase trigger,
  current alternative, desired result, constraints and material objections.
  The [offer brief](offer-brief.md) holds the field-by-field form, including how
  account fit, persona and trigger stay separate.
- **Decision stage:** discovering a problem, comparing approaches, evaluating
  this product or ready to transact. Match the argument and next action to it.
- **Offer and proof:** actual capabilities, price/terms, credible demonstration
  and supplied evidence. The [claim inventory](copywriting.md#commercial-brief-and-claim-inventory)
  owns claim verification; reuse it when writing commercial copy.
- **Offer motion and persuasion register (`light` vs. `aggressive`):** classify the
  commercial motion—B2B/B2C SaaS, professional/local service, or low-ticket /
  infoproduct / impulse e-commerce—and declare the register. Default to
  **`light` (consultative)**; activate **`aggressive` (direct-response)** via
  [direct-response persuasion](direct-response.md) automatically for
  low-ticket/infoproduct/VSL/direct-sales campaigns or explicit requests (and
  automatically run its 4-Role Offer Review Squad on complete commercial builds
  or full-funnel audits). Keep all three hard floors intact in both modes: no
  fabricated proof or fake scarcity/timers, no ToS-violating scrapers, and no
  scaling on broken tracking.
- **Baseline:** what is known about entry, abandonment, payment and subsequent
  use; distinguish observed behavior from assumptions. Ask only for facts whose
  absence blocks the task. Missing analytics still permits a useful review.
- **Economics and capacity:** for business-level decisions, recover price, delivery
  and acquisition costs, sales effort, available budget/runway and delivery capacity
  where known. Label missing inputs rather than inventing a healthy business model.

For example, a demo page may need more qualified opportunities per visitor,
while a self-serve product may need more visitors reaching a paid, useful result.
A higher form completion rate alone does not establish either outcome.

## Diagnose before selecting a tactic

Before prescribing more reach, ask a buyer to restate the offer and what it
replaces. Wrong expectations suggest a framing test; correct understanding
without a reason to switch calls for a comparison with the current method.
If qualified buyers cannot be reached, test access. If they pay but cannot
reproduce the promised result, inspect delivery before rewriting the pitch.
Use [discovery](strategic-discovery.md) when the buyer or position is unknown.

Trace audience/channel → promise/offer → buying decision → commitment → first
value → repeated value → renewal/expansion. For assisted sales, include qualification,
evaluation, proposal and procurement; for a page, inspect what its CTA produces.
Identify where effort, uncertainty, missing proof or an offer mismatch could
prevent the desired action. For a journey audit, capture the relevant screen/state,
user task and consequence at each failure. Prioritize blockers and misleading
information ahead of cosmetic preferences; use the existing review severity scale.
Inspect sequence and value delivery before assuming a new visual style will help. Use drop-off data to locate a problem; use observed
behavior, interviews or a suitable experiment to investigate its cause.

For “sell more” or a broad product audit, use [growth and sales](growth-sales.md)
to locate the constraint and choose business actions before prescribing a UI change.
For a particular journey, choose the relevant branch:
[landing-page congruence](#strategic-landing-page-congruence-and-conversion-rubric),
[activation](activation.md), [monetization](monetization.md) or
[retention](retention.md) (handing page layout, visual hierarchy and HTML/CSS
implementation to `frontend-craft`). Load [experimentation](experimentation.md) when choosing
metrics or a validation method. Interface observations alone establish neither
commercial uplift nor the cause of churn.

## Strategic landing-page congruence and conversion rubric

Use this rubric when auditing ad-to-landing congruence, visitor-decision
clarity or conversion friction without requiring `frontend-craft`:

- **Pre-click to post-click congruence:** compare the ad, outbound message or
  referral promise against the landing page's opening message, visible proof
  and next commitment step. Confirm the destination loads cleanly inside real
  mobile and in-app browsers (Instagram, LinkedIn, Facebook WebViews).
- **Buyer-stage comprehension:** distinguish brand familiarity, category
  knowledge and workflow experience. Verify whether a first-time visitor can
  state what the offer does, who it serves, why it matters and what clicking
  the primary CTA commits them to—separate cold traffic from followers,
  referrals and returning visitors before inferring a page regression.
- **Qualification over raw lead count:** qualify buyers through specific use
  cases, honest fit/limits, visible pricing where appropriate and necessary
  qualifying questions. Judge changes by qualified opportunities, closed deals
  and retained value—not raw clicks or unverified leads.
- **Decision-point reassurance and verifiable proof:** place terms, effort,
  refund/trial conditions and attributable proof (named customers/roles,
  verifiable scope, real product output) beside the primary commitment. Omit
  unsupported proof rather than inventing ratings, testimonials or fake
  scarcity ([claim inventory](copywriting.md#commercial-brief-and-claim-inventory)).
- **Handoff boundary:** once the commercial diagnosis identifies layout, visual
  hierarchy, form ergonomics or HTML/CSS defects, hand page implementation to
  `frontend-craft` (`landing-pages.md`, `commercial-visuals.md`, `checkout.md`).

### Funnel-stage micro-decisions and objection allocation

Every funnel surface sells **one micro-decision** and neutralizes a specific
subset of the [10 universal objections](offer-brief.md#map-the-10-universal-objections-and-smoke-screens).
When diagnosing drop-off or planning a full funnel, confirm each surface does
its own job instead of dumping every objection onto a footer FAQ or checkout:

| Funnel surface | Micro-decision sold | Priority objections neutralized | Strategy check (`light` vs. `aggressive`) |
| --- | --- | --- | --- |
| **Paid / organic ad (0–3 s -> CTA)** | Earn a qualified click with aligned expectation | Timing (#6), past-sameness (#7), fit (#5), initial trust (#4), visual clarity (#10) | `light`: explicit 0–3 s ICP callout + real workflow leak. `aggressive`: sharper curiosity/*open loop* + *pain recall*, respecting platform ad policies and matching Fold 1. |
| **Landing / sales page (or VSL)** | Build emotional conviction + rational shield to commit | Clarity (#10), timing/inertia (#6/#3), past failures (#7), fit & trust (#5/#4), price/value (#1), shared approval (#8), risk (#9) | `light`: modular blocks matched to awareness + transparent plans. `aggressive`: full 8-block arc (Hero/VSL -> Pain/Cost of Inaction -> Mechanism & Story -> Similarity Proof -> Value Stack -> Anchoring & ***Reason-Why Pricing*** -> 10-Objection FAQ -> Risk Reversal & real urgency). |
| **Checkout & payment** | Complete payment with zero surprise or panic | Trust (#4), risk (#9), delivery/billing clarity (#10), payment friction (#1) | `light`: transparent cadence, trial timeline, cancel path, explicit opt-ins. `aggressive`: fast local payment (Pix/installments), adjacent guarantee/support, optional 1–2 **unchecked-by-default** complementary order bumps. |
| **Post-purchase (Thank-you / OTO)** | Lock *post-choice confidence*, reduce refunds, start first win | Delivery clarity (#10), buyer's remorse (#9), effort to start (#2) | `light`: confirmed summary -> immediate onboarding (`activation.md`). `aggressive`: confirm primary order first + `<2 min` quick-win + optional ethical OTO (respectful decline, no *confirmshaming*, zero fake timers). |

On **low-ticket offers (e.g., $7–$97 / R$ 19–97)**, audit explicitly for the
**price–quality association trap**: an unexplained cheap price signals low
quality or hidden catch. Require an honest ***Reason-Why Pricing*** rationale
beside the price before testing further price cuts.

## Resolve commercial and implementation choices

The commercial objective guides what to change and why: audience, offer, channel,
sales process, product scope, pricing, service or interface. Strategy proposals
stand on customer and business evidence; implementation precedents become relevant
when the chosen intervention changes an interface. Existing components,
page families and Impeccable's direction guide how to express the change.
When an established pattern obstructs the objective, propose a bounded exception
with its evidence, expected mechanism and validation method. A familiar layout
is not sufficient reason to retain an ineffective decision path.

Implement that exception when the requested scope authorizes the change; reviews
return a proposal. Preserve accessibility, truthful information, functional
contracts and explicit project requirements. Where a proposal changes an
approved visual direction or commercial term outside scope, describe the needed
decision instead of silently changing it. Ordinary repairs still reuse the
existing family without an unrelated conversion workshop.

## Match investment to the product's constraint

Use product stage as a diagnostic prompt, then confirm the actual bottleneck:

| Situation | First investigation | Useful commercial or product investment |
| --- | --- | --- |
| New idea or MVP | Does this audience need the result and commit to paying for it? | Customer discovery, a credible offer and validating pilot; defer speculative breadth |
| Survival or weak activation | Is the constraint demand, buying commitment, first value or cash? | Focus distribution/sales or repair the highest-consequence value failure; check runway |
| Traction | Is qualified demand arriving but failing to buy or activate? | Align channel, offer, sales process and first use; resolve buying objections |
| Established fit and expansion | Do customers repeatedly succeed and need more? | Deeper use, relevant discovery, collaboration and contextual upgrades |
| Scale | Does fragmented execution slow teams or confuse customers? | Shared patterns, reliable states and a design system serving proven journeys |

Stage does not prove the cause or make aesthetics irrelevant. Distinctive,
audience-appropriate visuals, clear language and humane recovery can improve
trust; operational design can reduce support and delivery costs. Connect the
proposed investment to an evidenced problem and its expected economic mechanism.
Avoid assuming a struggling product needs either a complete redesign or no design.

Before changing a heavily used interaction, identify learned locations, gestures,
shortcuts and workflow dependencies. Compare the intended benefit with relearning,
error and support costs; consider a smaller change, preview, migration help or a
reversible pilot. Familiarity does not excuse a broken or inaccessible interaction.

Load [behavioral design](behavioral-design.md) when selecting defaults, persuasive
mechanisms, commitment feedback, research methods for novice confusion, or a
migration/change-adoption approach. Load [experimentation](experimentation.md)
for commercial metrics, economic interpretation, waitlist validation or gamification.
For feature prioritization, adoption or differentiation, use
[product strategy](product-strategy.md); for audience selection, sales motion,
channels or referrals, use [positioning and distribution](positioning-distribution.md).
These branches are optional; a page review need not load the entire toolkit.

## Reconcile promises before ranking fixes

For combined UX and commercial audits or conflicting product claims, compare
the promise with the delivered result for the **same actor, channel and live
version**. Record the source, applicable plan or rollout and observable end
state. Separate what the customer submits from what staff or a system must
do later. An old page still reaching buyers is current exposure, even when
the feature it describes has been retired.

Triage within the single report below:

- **Confirm** a mismatch when the applicable promise and actual behavior are
  established. Identify which side needs correction against the agreed terms.
- **Investigate** when applicability, behavior or cause is unclear. Name the
  missing observation and how to obtain it. Do not infer a defect from an
  uninspected channel.
- **Dismiss** a non-applicable lead with a reason, such as an inaccessible
  archive that no longer governs any customer's terms. Do not rank it as work.

Merge confirmed occurrences only when the cause **and** corrective action
match. Cite every affected surface and verify each after correction. Keep
different causes separate even if the symptoms look identical. Do not count
the same affected customers twice. Use the existing reporting or tracking
process; an audit alone does not authorize opening tickets.

Example: two screens reuse a message that calls a time request a confirmed
booking. Only staff can confirm it. Report one shared status correction with
both locations, not a task per screen or another for a retired archive.
Keep funnel labels reflecting that same status mistake under this decision;
split out tracking only for a distinct fault such as dropped events.
Validate pending, accepted and declined states. Measure requests submitted
and bookings confirmed as separate events; a request alone is not a booking.

## Commercial findings format

Structure every commercial audit, funnel diagnosis or conversion review as one
prioritized report. For combined audits, assign **one numbered finding per
distinct cause and fix**, not per surface or discipline. Title it with the
decision, list affected locations underneath, and put related measurement
changes in its validation field. Before delivery, merge duplicate decisions
and split findings that require independent fixes. Each actionable finding
contains five elements:

- **Location and evidence:** the segment, offer, channel, sales stage, screen
  or funnel step, observed problem and source; label source-only, inferred or
  uninspected behavior explicitly.
- **Commercial consequence:** how the barrier could affect qualified demand,
  activation, purchase or retained revenue; distinguish inference from measured
  loss.
- **Concrete change:** a specific offer, channel, sales, pricing or journey
  correction and why it addresses this audience's barrier, respecting actual
  claims, terms and approval boundaries.
- **Priority and effort:** affected volume when known, consequence, evidence
  strength and effort; explain ordering without invented lift percentages or
  unsupported numeric scores.
- **Validation:** a downstream success metric and suitable observation,
  research or experiment (plus functional checks when UI or tracking changes).

Surface conversion blockers and misleading promises first; separate observed
defects from hypotheses to test. Missing analytics limits certainty but does
not block a useful review. When a combined UI and commercial audit runs
alongside `frontend-craft`, merge all findings into one prioritized report with
`frontend-craft`'s `review.md` rather than issuing two competing verdicts.

## Deliver the decision

For a plan, state the outcome, barrier, proposed change, supporting evidence and
validation. A strategy plan can deliver a segment choice, differentiated offer,
channel experiment, sales play, pricing scenario or roadmap decision. Use
[growth and sales](growth-sales.md#deliver-actions-that-can-be-used) for strategic
deliverables; no component inventory or rendered check is required for them.
For a review, use the [commercial findings format](#commercial-findings-format)
above; do not produce a second report. For an
implementation, report the shipped change and functional checks separately from
commercial measurement that remains pending.
