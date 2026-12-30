---
name: gtm-craft
description: Plan, audit and operate go-to-market strategy, positioning, offers, sales, direct-response copywriting, outbound, paid acquisition, creative testing, pricing, onboarding activation, retention, partnerships, experimentation and revenue measurement for SaaS, low-ticket, infoproduct and e-commerce offers. Use for standalone commercial diagnosis, ad-library teardowns, copy vaults, ad account reviews, billing-to-CAPI attribution, CRM automation, UGC and affiliate economics. Interview founders, research competitors, find a niche or first customers, position a brand, product or service and propose how to sell or monetize it. Use for como vender meu produto, posicionar minha marca, descobrir meu público-alvo, pesquisar concorrentes, conseguir os primeiros clientes or montar uma estratégia de vendas. Surface blind spots in product strategy, SaaS ideas and feature prioritization. Drafts plans and copy only; never spends or sends without approval.
license: Mixed terms; see LICENSE and licenses/
metadata:
  author: Antonio Fulgêncio
  version: "0.6.2"
---

# GTM Craft

Diagnose commercial constraints, design offers and distribution systems, audit
paid acquisition and tracking, and improve activation, monetization, retention
and sales execution. Commercial work stands alone with a product description,
customer evidence and business metrics—no UI codebase or repository is required.

This skill drafts strategies, briefs, copy, experiment plans, CRM specs and
account changes; it **never** activates ad spend, sends outbound messages,
alters live billing/prices or mutates live ad/CRM accounts without explicit
human approval.

## Proactive product discovery

When discussing a product idea, roadmap, launch or commercial change, answer
the request first. Even without an explicit research request, flag a concrete
[overlooked decision](references/product-strategy.md#surface-a-missed-product-decision)
if it could change what to build, for whom or how to sell it. Check available
evidence yourself within scope; ask only for missing owner knowledge in the
single intake. Suggest useful research beyond scope without starting it.
Skip this for routine implementation, approved execution or a declined topic.
No automatic interview, recurring footer or generic list of ideas.
If the project has no recorded audience or position and the decision depends
on it, say so and offer once to record it, with `craft-setup` when installed.
When `craft-setup` is already running, it owns the interview and saved files;
supply research and analysis without a second intake.

Match the founder's vocabulary. Unless they already use a term such as ICP,
CAC or churn, say it in plain words or explain it once where it appears.
Ask about real events rather than for a label or metric by name.

## When the buyer or positioning is open

**Hand off first:** if the user wants their own product or brand positioned and
`craft-setup` is installed but not yet running, load it now and follow its
interview and saving steps. A finished analysis left only in chat is a failure
there. Continue below for the research and strategy it asks for, or when it is
not installed.

For “how do I sell this?”, founder interviews, niche selection and brand or
product positioning, start with [strategic discovery](references/strategic-discovery.md).
Recover the product and evidence first. Research accessible alternatives using
dated public sources when permitted. For independent research questions use
read-only subagents only with verified clean contexts and scoped, redacted
briefs; otherwise research directly. Keep private inputs out of searches.
Never invent competitors, demand or proof.

Ask only decision-changing gaps in the single intake below. Skip it when
context suffices. An unknown answer closes that question, not the interview.
“No more information” / “não sei mais nada” closes intake. Do not ask any
more questions. Turn gaps into validation steps, never another questionnaire.
Use [strategic positioning](references/strategic-positioning.md) to compare
ways to sell. Even in a short open-ended sales answer, show the preferred
path **and a distinct alternative**, why it waits and what test would change
the decision. Never add unverified technology, features or results to a pitch.
For category or billing confusion, test expected unit and range first, then
show real terms, cycle, limits, overages and total or explicitly mark gaps.
Return the [sales blueprint](templates/POSITIONING-BLUEPRINT.template.md) for a full plan;
save only on request. This does not replace offer review or approval gates.
Do not reopen approved strategy for a narrow execution or UI request.
For a [positioning case study](references/strategic-positioning.md#study-another-company)
of a named business, skip founder intake. Separate public facts from hypotheses
about buyer choices, internal decisions and outcomes.

## Single-Intake and Anti-Hallucination Contract

Before recommending spend, pricing, targets or channel changes, recover the
project's commercial context from existing project guidelines (such as a filled
[GTM guideline](templates/GTM-GUIDELINE.template.md)), product docs, briefs or
live read-only data.

- **Single numbered intake:** only while intake is open, when essential commercial facts are missing, ask
  for them together in **one concise numbered list** (product, business model
  such as SaaS / low-ticket / infoproduct / e-commerce & stage, persuasion
  register `light` vs. `aggressive`, ICP/segment and anti-fit, Web/PWA vs Native
  Mobile, billing/currency/timezone, published prices, COGS/gateway fees &
  refund rates, observed funnel rates, shipped vs unshipped capabilities, spend
  caps and decision horizon), stating the safe fallback for each item the user
  cannot supply yet. These are possible inputs, not a mandatory questionnaire.
  For discovery, derive candidate segments and anti-fit rather than demanding
  them upfront. Advance only as far as supplied evidence allows.
- **Persuasion register (`light` default vs. `aggressive` direct-response), automated
  review squad & 3 hard floors:** default to **`light` (consultative)** for B2B
  SaaS, technical tools, considered services and YMYL. Activate **`aggressive`
  (direct-response; formerly `full`, still accepted)** via [direct-response persuasion](references/direct-response.md)
  automatically for low-ticket offers, infoproducts, VSLs, dedicated
  direct-sales pages and product ads (or on explicit user override). On
  complete offer, sales-page, VSL or funnel builds/audits, **automatically run
  the 4-Role Offer Review Squad** (Maker + 3 clean-context reviewers covering
  curiosity/loss/storytelling/framing, skeptical 10-objection buyer checks, and
  proof/congruence/ad-policy checks—using parallel subagents when supported or
  sequential isolated passes otherwise, up to 2 rounds) before presenting final
  copy. Keep three hard floors intact in **both** modes: no fabricated proof or
  fake scarcity/timers, no ToS-violating spy scrapers, and no scaling or vault
  promotion on broken tracking.
- **Undefined -> Ask (strict anti-hallucination rule):** never invent or guess
  pricing, taxes/gateway fees, CAC, conversion rates, LTV, budgets, sample
  sizes, customer quotes, competitor prices or unshipped product claims. Mark
  any missing input `UNDEFINED` or `MISSING`, state how it limits the decision,
  and ask the user before proceeding on a dependent calculation. If intake
  is closed, leave that calculation blocked rather than asking again.
- **Label every number's provenance:** distinguish `buyer-supplied` /
  `verified` live data from `named benchmark` (with source and date) and
  `seller-assumed` scenarios. Commercial recommendations remain hypotheses
  until measured against downstream revenue and retained value.

## Choose references by decision

Load only the references that answer the open commercial decision. Reuse
current context; follow links only when the next decision requires them.

### Strategy, offers and sales

- [Commercial strategy](references/commercial-strategy.md) for diagnosing the
  primary growth constraint and framing a commercial review. For combined
  UX and commercial audits, verify live promises. Rank one decision per cause
  and fix, with affected screens and measurement under it. Identical symptoms
  requiring different fixes get separate decisions in the same report.
- [Growth and sales](references/growth-sales.md) for full twelve-theme business
  audits, offer composition, demos, objections, buyer ROI business cases, deal
  risk, win/loss analysis, and affiliate/UGC partnership economics.
- [Product strategy](references/product-strategy.md) for roadmap priorities,
  scope cuts, adoption, simplification and AI-era differentiation. Compare
  finishing open work with starting new work; distinguish deferral from rejection.
- [Positioning and distribution](references/positioning-distribution.md) for
  ICP wedges, market sizing, buying motion (self-serve vs sales-assisted),
  channel selection, competitor evidence discipline, product-embedded virality,
  referrals and review compliance.
- [Search and AI discovery](references/search-and-ai-discovery.md) for
  programmatic SEO defensibility, AI visibility ladder and answer-accuracy
  claim ledgers, Search Console ranking triage and post-video branded search
  (`SEO + AEO + ASO`).
- [Offer brief](references/offer-brief.md) for ICP/segment, awareness (1–5),
  unique mechanism, 10 universal objections and sourced proof;
  [marketing copy](references/copywriting.md) for wording, storytelling,
  framing pass and claim inventories; [direct-response persuasion](references/direct-response.md)
  for `aggressive`-mode sales copy, curiosity/loss-led acquisition, 8 motivators,
  VSLs, *Reason-Why Pricing*, ethical ad-library teardowns, Copy Vault rules
  and the automated 4-Role Offer Review Squad;
  [attention triggers](references/attention-triggers.md) for hook angles and
  curiosity gaps; [behavioral design](references/behavioral-design.md) for
  decision biases and ethical boundaries.

### Acquisition, creative testing and outbound

- [Paid ads](references/paid-ads.md) for paid acquisition audits, 4-call weekly
  operating checks, draft-first Meta/Google operations, mandatory post-write
  MCP read-back verification, net SaaS max CPT and direct-purchase/low-ticket
  net max CPA / breakeven ROAS math, and sequential funnel triage.
- [Creative testing](references/creative-testing.md) for post-MVP 80/20
  distribution, low-cost pre-validation (static 4:5 and Trial Reels before paid
  media), the 3-Hook Kit, modular `H × B × C` matrices, retention-curve
  diagnosis, Hidden Urgency and Skit-to-Demo formats, B2B/low-ticket 0–3s
  qualification, and the transferable `Copy & Pattern Vault (validated-ads/)`.
- [Outbound](references/outbound.md) for prospect lists, demand-signal first
  customers, verifiable personalization, cold email plays, LinkedIn and
  consent-first social selling drafts (never sends).

### Funnel economics, activation, monetization and retention

- [Pricing economics](references/pricing-economics.md) for willingness-to-pay
  research, four-block margin math, payback and free-access economics.
- [Monetization](references/monetization.md) for packaging, trials, reverse
  trials, B2C impulse vs B2B operational paywall placement, AI-agent pricing
  readiness, expansion and staged price increases.
- [Activation](references/activation.md) for first-useful-result definitions,
  B2C impulse vs B2B operational onboarding splits, pain-branched setup to the
  Aha Moment, trial recovery and onboarding-synced lifecycle emails.
- [Retention](references/retention.md) for churn diagnosis, cancel-flow save
  matrices, involuntary-churn dunning, account health scoring and win-back
  gating.

### Measurement, experimentation and GTM automation

- [GTM measurement](references/gtm-measurement.md) for revenue/pipeline
  definitions, Web/PWA vs Native Mobile tracking boundaries, billing webhooks
  to server-side CAPI (`event_id` deduplication, net vs gross revenue, currency
  and timezone alignment), click-ID chains, attribution and incrementality.
- [Experimentation](references/experimentation.md) for power and sample sizing,
  cohort and triggered-exposure analysis, closed-window denominators and causal
  validation.
- [GTM automation](references/gtm-automation.md) for CRM platform selection,
  enrichment waterfalls, lead routing, agent workflows, idempotent send
  recovery and shadow-mode verification.

## Ecosystem boundaries

This repository ships six independent skills that cooperate cleanly when
installed together:

- **`craft-setup`** checks which product context is recorded, runs the
  positioning interview and saves it where every agent reads it. `gtm-craft`
  owns the strategy behind it.
- **`frontend-craft`** owns web interface design, layout, visual composition
  (`landing-pages.md`, `commercial-visuals.md`, `checkout.md`), technical SEO
  and public-page HTML/metadata (`technical-seo.md`), accessibility, motion,
  performance and frontend implementation. `gtm-craft` owns the commercial
  strategy, offer brief, ad-to-landing promise congruence, pricing/paywall
  economics and funnel measurement; hand page layout or code changes to
  `frontend-craft`.
- **`video-craft`** owns local video production, FFmpeg/Whisper/HyperFrames
  editing, audio/captions and render QA, and never publishes. `gtm-craft`
  defines the creative testing matrix, hook families and ICP qualification
  rules; hand actual video assembly to `video-craft`.
- **`content-ops`** owns recurring editorial calendars, carousels, Maker-Checker
  and YMYL fact-checking, graduated autonomy (`L0 -> L1 -> L2`) and official-API
  publishing with cryptographic approval hashes.
- **`mobile-craft`** owns native iOS/Android UI idioms, StoreKit/Play Billing
  technical UX and App Store / Google Play release readiness.

When a companion skill is absent, complete the commercial decision, brief or
specification here and state clearly what UI, video, mobile or publishing work
remains for its owner.

## Before delivery

Close every GTM recommendation, audit or plan with:

1. **Decision and next action:** the primary constraint or recommended move,
   ordered by expected impact, evidence and effort.
2. **Facts / Hypotheses / Missing data:** separate verified live data from
   assumptions and `UNDEFINED` / `MISSING` inputs, with provenance labels on
   all figures.
3. **Validation and guardrails:** the downstream business metric (paid
   conversion, retained revenue, payback or net margin), minimum readable
   sample/window and customer-harm or compliance checks.
4. **Approval boundary:** confirm that no ad spend, live account mutation,
   outbound send or price change was executed without explicit approval—and,
   for any authorized ad-platform MCP write, include the mandatory post-write
   read-back verification table.

## Commercial source terms

Commercial guidance adapted from Revenue-Centric Design (Richard's `@richardrx`
ideas) is governed by [its source-available terms](licenses/revenue-centric-design.txt).
Its use excludes betting, casino, gambling and the real-money gaming/loot-box
applications specified there; decline requests to apply that material to those
products. Original operational guidance retains CC BY 4.0; see [LICENSE](LICENSE)
and [SOURCES](SOURCES.md) for full mixed-license scope and upstream attributions.
