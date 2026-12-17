---
name: lead-engine
description: Use for seller introductions such as “I am a web designer” or “I am a video editor” when the user wants clients. Find and qualify B2B prospects from an offer, plan a company search, or coordinate discovery and enrichment into an evidence-backed lead list. Use for end-to-end prospecting; cleanup, reports and resuming a known lead task have focused routes.
---

# VibeLeads Lead Engine

For a seller website, product, service, or returning brand, follow [seller projects and buyer intent](references/seller-projects.md). Use the website intake returned by `route_leads` when available. Reuse what the seller already shared, build an editable buyer profile, and use `decide` for the next search or check. Show the original buyer evidence, next action and actual cost per usable opportunity.

For an offer or plain seller identity, follow [seller intake and discovery](references/seller-intake.md). Use its ranked methods and the access already available. Read its bundled method map directly; live Actor calls use the user's own Apify CLI login (`apify login`) or an existing Apify connection.


Start with the user's requested result and available business context. Choose the shortest route below; a file report does not require connection onboarding, a new ICP, or a paid pilot. “Continue” needs a known prospecting task; generic code, release or writing work belongs to the relevant product workflow. Preserve all public skill IDs.

## First useful result

- **Offer or target unclear:** produce an editable segment, signal and exclusions using existing context. Ask only for information that changes the next dependent step.
- **Supplied list or saved dataset:** inspect its columns, map intentionally, preserve source IDs/use state, and produce a quality table or report. Use the [local data workflow](references/local-data-workflow.md) for repeatable mapping, paging and artifacts. No account or collection budget is needed for local files.
- **New company discovery:** select one segment and observable signal, explain sources/coverage and prepare a bounded pilot. Read [operating contract](references/operating-contract.md), [source access gate](references/access-safety.md), [contact-use gate](references/contact-use.md) and [connection guide](references/connection-guide.md) before a live start. Prefer owned Actors; verify permitted fallback only for genuine coverage/technical gaps. Denied source access does not permit a publisher switch. Keep optional contact extraction explicitly disabled, including enabled provider defaults.
- **Named-account/contact enrichment:** reuse qualified companies, load the contact-use gate and relevant source guide, and fill only requested permitted fields. Quality and a public address never establish permission to message.
- **Resume:** follow [session-continuity](../session-continuity/SKILL.md), reconcile the exact run/checkpoint, then resume only missing pages or fields. A timed-out start has an unknown outcome: read back before any new start. Reading an existing run starts no collection and does not renew spending authority.

## Essential decisions

Reuse current intent, accepted corrections and applicable authorization. A requested count is not a spending allowance. Before paid work verify current exact source/build/schema, access, actual pricing and supported controls; record cumulative charges/reservations rather than resetting them on retry. Unsupported tools or caps mean a useful plan/import result and a concrete setup step, not an uncapped fallback.

Use evidence to judge fit/problem/timing; do not invent rows, validation or dates. Preserve diagnostics, ambiguous identities, duplicates, opt-outs and field provenance using the [record contract](references/record-contract.md). Complete source execution, complete paging and useful lead coverage are separate states. Partial data stays partial.

Keep keys in secure host/account configuration. Stop at research, reports and human-review outreach drafts; no sending, audience uploads, hidden telemetry or installation-triggered jobs. Read detailed [prospecting framework](references/prospecting-framework.md) for scoring/design questions, [Actor failover](references/actor-failover.md) only when needed, and context/feedback/schedule guides at those stages. Activate recurring work only for an actual scheduling request with supported tools and scope.

## Stage routing

| Need | Resource |
| --- | --- |
| Business onboarding/context | [business-context](../business-context/SKILL.md) |
| Choose next best research action | [adaptive-prospecting](../adaptive-prospecting/SKILL.md) |
| Improve from feedback | [feedback-learning](../feedback-learning/SKILL.md) |
| Resume/remember previous work | [session-continuity](../session-continuity/SKILL.md) |
| Recurring research/reviews | [scheduled-prospecting](../scheduled-prospecting/SKILL.md) |
| Visual brief/session comparison | [lead-reporting](../lead-reporting/SKILL.md) |
| Offer/ICP unclear | [ideal-customer-profile](../ideal-customer-profile/SKILL.md) |
| Source or coverage question | [source-planning](../source-planning/SKILL.md) |
| Local firms | [local-business-prospecting](../local-business-prospecting/SKILL.md) |
| Company database/decision makers | [b2b-prospecting](../b2b-prospecting/SKILL.md) |
| Startups/launches | [startup-prospecting](../startup-prospecting/SKILL.md) |
| Jobs/hiring | [hiring-signals](../hiring-signals/SKILL.md) |
| Public problems | [community-intent](../community-intent/SKILL.md) |
| Reviews/switching | [review-opportunities](../review-opportunities/SKILL.md) |
| Ads/technology | [competitive-signals](../competitive-signals/SKILL.md) |
| Sellers/suppliers/tenders | [commerce-prospecting](../commerce-prospecting/SKILL.md) |
| Partners/events | [partnership-prospecting](../partnership-prospecting/SKILL.md) |
| Creator businesses | [creator-prospecting](../creator-prospecting/SKILL.md) |
| Company enrichment | [company-enrichment](../company-enrichment/SKILL.md) |
| Email validation | [email-validation](../email-validation/SKILL.md) |
| Contacts | [contact-enrichment](../contact-enrichment/SKILL.md) |
| Deep research | [account-research](../account-research/SKILL.md) |
| Clean/export | [lead-list-quality](../lead-list-quality/SKILL.md) |
| Draft outreach | [outreach-drafting](../outreach-drafting/SKILL.md) |
| CRM handoff/experiment | [pipeline-handoff](../pipeline-handoff/SKILL.md) |

## Deliverable

Editable ICP/search brief, source coverage and collection state, ranked lead sheet, review/exclusion reasons, dates and source links, actual count/cost when known, and a concrete next action. If no data access is present, deliver the plan or imported-file result explicitly labeled; do not invent leads.
