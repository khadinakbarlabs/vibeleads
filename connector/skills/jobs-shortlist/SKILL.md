---
name: jobs-shortlist
description: Build a short list of open roles from one employer's Greenhouse job board, with direct apply links. Use for "find remote designer roles at this company", "shortlist jobs from this careers page", "what engineering jobs does this employer have open", or when the user pastes a boards.greenhouse.io or job-boards.greenhouse.io link.
---

# Jobs shortlist

Follow [vibeleads-core](../vibeleads-core/SKILL.md) first.

This reads one employer's public Greenhouse job board, filters the open roles and returns up to 10 of them with direct apply links and the date each was seen. It does not search across many employers or other job sites.

## Steps

1. Ask for the employer's Greenhouse board link, for example `https://job-boards.greenhouse.io/example`, plus the role, location or department the user wants. Only `boards.greenhouse.io` and `job-boards.greenhouse.io` homepages work.
2. Show the plan:

```json
{ "tool": "greenhouse_jobs", "arguments": { "tool": "plan", "arguments": { "board": "https://job-boards.greenhouse.io/example", "role": "designer", "location": "Remote", "limit": 5 } } }
```

   If `greenhouse_jobs` is not listed, send the same inner request as `{ "tool": "start", "arguments": { "greenhouseJobs": { "tool": "plan", "arguments": { ... } } } }`. Optional filters: `department`, `maxAgeDays` (1-90), `limit` (1-10, default 2), `maxEventSpendUsd` (default 0.15).
3. Ask the user to confirm two things: the filters, and that they may read this board and export its job facts. Do not confirm permission for them.
4. After a yes, ask for a `quote` with the same arguments plus `"boardAuthorized": true`.
5. Tell the user the most it can cost (`maxEventChargeUsd`, which includes the board search and one $0.01 delivery), that Apify platform usage is billed on top, and that the search can cost money even when no role matches. The quote expires after 15 minutes. Ask for a yes.
6. After a yes, `approve` with `quoteId`, `"approved": true` and `"acceptAdditionalPlatformUsage": true`. If the answer says `SOURCE_STARTED`, call `approve` again with the same quote. Use `status` to check a quote and `export` to get the CSV again.

## Show the result

List each role with title, location, department, the date it was seen and its apply link. Offer the CSV. Say how many roles matched.

## Honest limits

- One employer board per request, Greenhouse only.
- Up to 10 roles per shortlist.
- If the quote fails with `QUOTE_EXPIRED` or `QUOTE_CHANGED`, ask for a fresh quote. If it fails with `BOARD_AUTHORIZATION_REQUIRED`, go back to step 3.
- The user applies themselves. Never submit applications or contact the employer.
