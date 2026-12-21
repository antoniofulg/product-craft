# Checkout and form completion

Read when creating or reviewing checkout, purchase confirmation, lead forms or
signup completion. Apply objective, audience and source terms from the
[offer brief](offer-brief.md) (or `gtm-craft`'s commercial strategy when
installed); use [interaction and accessibility](interaction-accessibility.md)
for control, validation and recovery contracts. Route pricing, payment-option
or trial-term changes to `gtm-craft`'s monetization reference.

## Locate the loss before shortening the form

Trace entry → required information → review/commitment → confirmation in the
requested scope. Identify abandonment, validation failures and payment errors
where evidence exists; aggregate abandonment benchmarks do not diagnose this
flow. Preserve necessary fulfillment, qualification and verification data.
For each field, name why it is needed now and whether it can be collected later,
inferred safely or prefilled for user review.

Assess perceived effort as well as field count: dense explanations, hidden
choices, warnings and repeated entry can make a short form feel expensive.
Group related fields and compare one-page versus staged completion against the
actual task. Show remaining necessary effort accurately. A shorter form that
produces unusable leads or failed deliveries can worsen the commercial outcome.

Choose controls from the values and device: visible choices for a small
comparable set, searchable selection for a large set, and appropriate input
modes/autocomplete for structured data. Avoid replacing established accessible
controls solely to follow a numerical option-count rule. Permit paste and
password managers, support password visibility, preserve valid input on errors,
and make the next corrective action clear.

Explain sensitive requests at the point of collection: why this phone number,
identity document or other detail is needed, and what happens next. Add specific
fraud-prevention copy at an evidenced risk moment, such as when a delivery code
could be shared too early. Verify the warning matches the actual service;
generic friction everywhere is not an effective substitute.

## Make the commitment understandable

Where the product permits, let buyers complete as guests and offer account
creation after purchase. If an account is necessary for delivery or access,
explain its purpose rather than silently forcing a registration detour.

Before commitment, display the product/plan, quantity, relevant image or preview,
billing period, total and known additional charges. Surface delivery timing,
refund/return conditions and recurring obligations while the buyer can still
choose. When tax or shipping depends on missing input, state that fact and update
the total before submission. Transparent itemized fees can be appropriate;
concealing them or changing approved prices to absorb them is not a layout fix.

Show genuine available discounts with their eligibility and updated total.
Use verifiable merchant identity, applicable registration details, support
availability and relevant proof where they resolve actual doubt. A decorative
padlock is not evidence of payment security; guarantees and certifications must
match the real offer. Keep reassurance readable without crowding the order
summary or covering it with an upsell.

### Neutralize last-meter objections and govern honest order bumps

Checkout is not the place for long storytelling, category debates or aggressive
upsell walls—they distract ready buyers and raise abandonment. Address only the
five last-meter objections directly beside commitment:

| Last-meter objection | Required checkout element (`light` & `aggressive`) | What to exclude |
| --- | --- | --- |
| **#1 Price / payment friction** | Itemized subtotal, taxes/shipping, billing cadence (one-time vs recurring), renewal date, transparent installments and local fast methods (e.g., Pix/wallets) before Pay | Hidden fees revealed after card entry; surprise recurring charges |
| **#4 Merchant / payment distrust** | Verifiable legal/merchant identity, recognized processor cues, billing descriptor when known and a real support channel (email/chat/hours) | Decorative fake security padlocks, invented ratings or anonymous checkout headers |
| **#9 Risk / lock-in fear** | One-line literal refund, return or self-serve cancellation condition directly beside the Pay button (matching honored policy) | Policy buried only in a tiny footer link, or promises not honored |
| **#10 Fulfillment opacity** | Explicit post-payment timeline in the order summary (*"Access emailed within 2 min"* or real shipping window) | Ambiguous *"Buy now"* with no delivery clarity |
| **#8 Shared approval / billing** *(when relevant)* | Invoice/tax-ID field, downloadable quote/summary or corporate payment method for finance/approvers | Personal-only flows on B2B/reimbursed purchases |

- **Honest order bumps (`aggressive` / e-commerce only):** when offering a
  complementary add-on at checkout (such as ready templates or a matching
  accessory), keep the checkbox **unchecked by default**, cap at 1–2 genuinely
  relevant bumps, state the exact incremental price and recalculate the order
  total immediately on toggle. Never pre-check add-ons or silently bundle them.
  In `aggressive` mode, 1–2 brief attributable micro-testimonials may sit outside the
  input flow only if they never compress the order summary or push the total
  off-screen.

### Phone, SMS and WhatsApp opt-in contract

When collecting a phone number for SMS or WhatsApp messaging during checkout,
signup or lead capture, keep consent explicit, adjacent and auditable:

- **Unchecked by default:** present an unchecked opt-in checkbox rather than a
  pre-selected box or silent bundling into general terms.
- **Adjacent full disclosure:** place the full messaging disclosure directly next
  to the phone input—never buried in a footer or collapsed link—stating the
  sender, message purpose, expected frequency, applicable message/data-rate
  notice and opt-out instructions.
- **Separate transactional and marketing opt-ins:** separate consent for
  transactional/utility alerts (order, delivery, appointment or security updates)
  from marketing or promotional messages so declining marketing neither blocks
  checkout nor suppresses essential fulfillment notices.
- **Auditable consent log:** persist a consent record at submission containing
  the timestamp, IP address (or verified channel source), page URL and the exact
  disclosure wording or version shown. Jurisdictional telecom and privacy
  requirements need the owner's legal review.

## Recover the payment outcome

Distinguish a known failure, processing or unknown outcome, and confirmed success.
A timeout does not establish that an order is unpaid or that no charge occurred.
Where the existing contract distinguishes order acceptance, payment authorization/
capture, cancellation and refund completion, preserve those meanings. An accepted
refund request is not a completed refund.
For a known input rejection, identify the correction; offer another payment
method only when appropriate to the confirmed problem. For processing or an
uncertain outcome, check authoritative payment/order status and reconcile before
another charge attempt, including a changed payment method, through the existing
[idempotency and async contract](components.md#async-state-and-recovery).
Do not invent retry headers, workers or payment infrastructure.

Preserve valid non-sensitive inputs through the existing payment contract, never
by storing CVV or card data. State charges, success and refund status only when
confirmed; keep a successful payment from returning to a charge action.
For unresolved exceptions, offer a verified existing support channel with only
approved non-secret reference IDs, known status and necessary context. Exclude
card details, credentials, payment tokens and raw sensitive payloads; do not
invent support response times or collect diagnostic data indiscriminately.
Approved identifiers or diagnostic URLs can still be sensitive; share them only
through the authorized channel under the existing privacy contract.
Explain the current outcome and next action using
[interaction feedback](interaction-accessibility.md#trace-a-complete-interaction).

## Verify completion, not merely clicks

Exercise the supported mobile flow, review totals after changes, field errors,
back navigation, payment failure/retry and confirmation through approved test
mechanisms. Verify confirmed success stays successful after reload, Back and
return from authentication; check repeated submission for duplicate orders/charges.
Never place a live purchase solely to verify a design. Confirmation should state
what succeeded, fulfillment/access timing and the next useful action.

### Reinforce post-choice confidence, ethical OTOs and objection-led recovery

The moment after payment is peak buyer's-remorse risk. Design confirmation to
validate the purchase with facts and start immediate momentum:

- **Confirm first, unambiguously:** show confirmed order status, reference ID,
  itemized amount charged, exact delivery/access instructions (plus a `<2 min`
  first quick-win step), receipt channel and real support contact. Never imply
  a completed order is incomplete.
- **Mode split:** in `light` (SaaS) mode, route straight from confirmation into
  first activation (`gtm-craft`'s `activation.md`) and reserve upgrades for
  in-product usage moments.
- **Ethical post-purchase upsells / OTOs (`aggressive` mode only):** if presenting an
  optional post-purchase offer, enforce four hard guardrails: (1) confirmed
  primary order displayed clearly at top, (2) logical next-step complement only
  (never withhold a piece needed for the main item to work), (3) clear,
  respectful decline control (*"No thanks, take me to my order"*—never
  *confirmshaming* or hidden links), and (4) explicit added price, 1-click
  charge disclosure and zero fake countdown timers.
- **Deadline banner and countdown (`aggressive` mode only):** show a timer or
  deadline banner only for a deadline stated in the offer terms and enforced by
  the server. The end time comes from the server, is the same for every
  visitor and survives reload; when it passes, the page shows the new price or
  removed bonus. Show a struck-through price only when that price was actually
  charged before. No such deadline or price: render neither element.
- **Objection-led abandonment recovery (no reflexive discount spam):** when
  designing checkout recovery flows (commercial policy owned by `gtm-craft`),
  address last-meter blockers first—payment glitch/method, delivery clarity
  (#10), refund/risk terms (#9) and fit/effort doubts (#2/#5)—instead of firing
  an automatic coupon on first abandonment.

Report the affected step, observed friction or risk, proposed change and how to
validate it using [commercial findings](review.md#commercial-findings). Measure
completed valid orders or qualified leads with relevant refunds, errors and
support costs. Use `gtm-craft`'s experimentation guidance when comparing variants;
input-type folklore and another store's abandonment percentages are hypotheses,
not forecasts for this audience.
