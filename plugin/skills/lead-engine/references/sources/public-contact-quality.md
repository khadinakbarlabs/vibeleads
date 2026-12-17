# Public contact quality source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## contact-details-scraper

`khadinakbar/contact-details-scraper` · ID `xUTDfDQougiuhikSc` · build 1.2.9 · required: mode-specific (check live schema).
Extract emails, phones, WhatsApp, addresses & 14 social platforms from any website. Supports direct URLs AND search queries.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Start URLs |
| `searchQueries` | array | Search Queries |
| `maxPagesPerDomain` | integer (min 1; max 50) | Max Pages per Domain |
| `maxDepth` | integer (min 0; max 5) | Max Link Depth |
| `maxResults` | integer (min 1; max 500) | Max Domains (Results) |
| `proxyConfig` | object | Restricted access control **not used** |

## bulk-website-contact-extractor

`khadinakbar/bulk-website-contact-extractor` · ID `TwNeQtj5TfaKDkcCK` · build 1.2.3 · required: `startUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Website URLs to process |
| `maxPagesPerDomain` | integer (min 1; max 20) | Max pages to crawl per URL |
| `maxResults` | integer (min 0) | Max URLs to process |
| `followContactPages` | boolean | Follow contact & about pages **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## linkedin-email-finder

`khadinakbar/linkedin-email-finder` · ID `QPGUyrwcV7CPITZdI` · build 0.1.12 · required: mode-specific (check live schema).
Unavailable for VibeLeads execution because the documented route generates and probes candidate addresses. Use public source-backed company contacts or lawful existing-list validation instead.

| Field | Type | Meaning |
| --- | --- | --- |
| `linkedinUrls` | array | LinkedIn profile URLs |
| `directLeads` | array | Direct leads (name + company domain) |
| `includeUnverified` | boolean | Return best-guess when SMTP can't confirm |
| `maxResults` | integer (min 1; max 10000) | Max leads |
| `maxCandidatesPerLead` | integer (min 1; max 15) | Max email patterns to test per lead |

## email-address-validator

`khadinakbar/email-address-validator` · ID `Gvo4zJ8A4otiyCclv` · build 1.3.6 · required: `emails`.
Validate one or many email addresses. Returns syntax check, MX record lookup, SMTP RCPT TO result, disposable/role/free flags, typo suggestion, optional catch-all detection, and a 0–100 deliverability score per address.

| Field | Type | Meaning |
| --- | --- | --- |
| `emails` | array | Email addresses **contact stage** |
| `checkSmtp` | boolean | Run live SMTP probe (experimental) |
| `checkCatchAll` | boolean | Detect catch-all domains |
| `concurrency` | integer (min 1; max 50) | Concurrent validations |
| `timeoutMs` | integer (min 1000; max 30000) | SMTP timeout (milliseconds) |

## neverbounce-alternative

`khadinakbar/neverbounce-alternative` · ID `rsNtTSJtoFuaUJF9M` · build 0.2.6 · required: `emails`.
Validate one or many email addresses. Returns syntax check, MX record lookup, SMTP RCPT TO result, disposable/role/free flags, typo suggestion, optional catch-all detection, and a 0–100 deliverability score per address.
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `emails` | array | Email addresses **contact stage** |
| `maxEmails` | integer (min 1; max 1000) | Maximum emails to validate **contact stage** |
| `verificationTier` | string (one of standard, premium) | Verification tier |
| `checkSmtp` | boolean | Run live SMTP probe (experimental) |
| `checkCatchAll` | boolean | Detect catch-all domains |
| `concurrency` | integer (min 1; max 50) | Concurrent validations |
| `timeoutMs` | integer (min 1000; max 30000) | SMTP timeout (milliseconds) |

## zerobounce-alternative

`khadinakbar/zerobounce-alternative` · ID `kyarba8cynnNfvtBc` · build 0.1.3 · required: `emails`.
Validate up to 1,000 full email addresses for list hygiene. Each run returns syntax and DNS MX signals, disposable, role and free-provider flags, typo suggestions, an optional SMTP probe, and a 0–100 score per address. T
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `emails` | array | Email addresses **contact stage** |
| `checkSmtp` | boolean | Run live SMTP probe (experimental) |
| `checkCatchAll` | boolean | Detect catch-all domains |
| `verificationTier` | string (one of standard, premium) | Verification tier |
| `maxEmails` | integer (min 1; max 1000) | Maximum emails to process **contact stage** |
| `concurrency` | integer (min 1; max 50) | Concurrent validations |
| `timeoutMs` | integer (min 1000; max 30000) | SMTP timeout (milliseconds) |
