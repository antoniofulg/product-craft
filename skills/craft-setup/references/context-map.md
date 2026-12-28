# Context map

Use during the check to decide which areas matter, where each one lives and
which work suffers without it. The paths are defaults for projects with no
owner yet. An existing file with the same job always wins.

## Core: check for every product

| Area | Defined when it states | Usual owner | Who relies on it |
| --- | --- | --- | --- |
| Product truth | What ships today, what is manual, what is only planned, platform and hard limits | `PRODUCT.md` | Everyone. Without it, copy promises unshipped features |
| Positioning | Alternatives, unique capabilities with proof, value, best and bad fit, market context | `docs/POSITIONING.md`, summarized in `PRODUCT.md` | Pages, campaigns, content, sales and roadmap. Without it, each agent invents a different buyer |
| Voice and claims | How the brand speaks, words it uses and avoids, what it refuses to promise, whether the founder is visible | Brand section of `PRODUCT.md` or an existing brand file | Interface copy, content, video and ads |

## Conditional: check only when the work exists or the user asks

| Area | Applies when | Defined when it states | Usual owner |
| --- | --- | --- | --- |
| Offer and proof | Something is sold or about to be | Package, price, unit, cycle, limits, guarantee, objections, proof cleared for public use, `light` or `aggressive` persuasion | Existing offer brief or commercial guideline |
| Acquisition and measurement | Paid, outbound, partner or tracked acquisition exists | Channels, tracking source of truth, currency, timezone, spend ceiling, who approves sends and spend | `docs/GTM-GUIDELINE.md`; `gtm-craft` ships its template |
| Editorial | The brand publishes on a schedule | Pillars, channels, cadence, evidence standard, autonomy level, approver | Existing editorial guideline; `content-ops` owns the method |
| Video | The brand records or generates video | Formats, on-screen people and consent, voice, caption and brand rules | Existing video guideline; `video-craft` owns the method |
| Visual direction | There is an interface or public page | Approved identity, tokens and design rules | `DESIGN.md`, owned by the project's design tool |
| Native and stores | An iOS or Android app ships | Platforms, store listing owner, billing route, regions | Existing mobile guideline; `mobile-craft` owns the method |
| Regulated subjects | Health, money, legal, children or personal data | Claims that need a qualified reviewer, applicable rules, who signs off | Existing compliance or product file |

Do not create a file per row. A small product can hold every core area in
`PRODUCT.md`, with positioning as a section. Split positioning into its own
file when it needs evidence tables or when several documents would repeat it.

## Report the check

Show only the rows that matter to this product:

| Area | State | Evidence | Effect today |
| --- | --- | --- | --- |
| Positioning | Partial | `PRODUCT.md` lists three features, no alternative or bad fit | The home page and the pitch address different buyers |

Report an effect only if you saw it. Otherwise write “no effect observed”.

## Common traps

- **Duplicate truth.** A price or audience copied into three files drifts.
  Record it once and link.
- **Stale truth.** A document can predate a change of audience. Compare its
  date and claims with the current product before trusting it.
- **Orphan document.** A complete file no agent instruction mentions counts as
  partial, because later agents will not open it.
- **Instruction overload.** Agent instructions get a routing line, never the
  positioning text itself.
