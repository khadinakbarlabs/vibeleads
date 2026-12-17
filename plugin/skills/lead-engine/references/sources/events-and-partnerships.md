# Events and partnerships source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## eventbrite-events-scraper

`khadinakbar/eventbrite-events-scraper` · ID `LZgovndFTKPXD4yno` · build 0.4.5 · required: mode-specific (check live schema).
Scrape Eventbrite events by URL, free-text search, or filter combinations (city + category + date + format). Provide ONE of: searchQuery, location, or startUrls.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search query |
| `location` | string | Location |
| `category` | string (22 options) | Category |
| `dateFilter` | string (one of , today, tomorrow, this-weekend, this-week, next-week, this-month, next-month) | Date filter |
| `format` | string (21 options) | Event format |
| `priceFilter` | string (one of , free, paid) | Price filter |
| `onlineOnly` | boolean | Online events only |
| `startUrls` | array | Start URLs (advanced) |
| `maxResults` | integer (min 1; max 10000) | Max results |
| `includeDetails` | boolean | Include detail-page enrichment **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## 10times-events-scraper

`khadinakbar/10times-events-scraper` · ID `Cea5rGbzIjeMykfDU` · build 0.1.17 · required: mode-specific (check live schema).
Scrape trade shows, conferences, exhibitions, and workshops from 10times.com. Provide ONE input mode: startUrls (direct 10times URLs), searchQuery (free-text), or city (slug). Optional filters apply on top.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Start URLs |
| `searchQuery` | string | Search query |
| `city` | string | City slug |
| `country` | string (21 options) | Country |
| `eventType` | string (one of all, tradeshow, conference, workshop, festival) | Event type |
| `category` | string (17 options) | Industry category |
| `startDate` | string | Start date (YYYY-MM-DD) |
| `endDate` | string | End date (YYYY-MM-DD) |
| `onlineOnly` | boolean | Online events only |
| `maxItems` | integer (min 1; max 10000) | Max events |
| `includeDetails` | boolean | Include detail-page enrichment **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## meetup-events-scraper

`khadinakbar/meetup-events-scraper` · ID `hRgmkDqjzRl5SxjUB` · build 0.3.2 · required: mode-specific (check live schema).
Scrape public Meetup.com events three ways: keyword + location search, a group's full event list, or a single event URL/ID. Modes auto-detect from the inputs you fill.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search keywords |
| `city` | string | City |
| `state` | string | State / region |
| `country` | string | Country code |
| `zip` | string | ZIP / postal code |
| `lat` | number | Latitude |
| `lon` | number | Longitude |
| `radius` | number | Radius (miles) |
| `eventType` | string (one of ANY, PHYSICAL, ONLINE, HYBRID) | Event type filter |
| `startDate` | string | Start date (from) |
| `endDate` | string | Start date (to) |
| `minRsvpCount` | integer | Minimum RSVPs |
| `sortField` | string (one of RELEVANCE, DATETIME) | Sort search by |
| `groupUrls` | array | Group URLs |
| `groupEventStatus` | string (one of upcoming, past) | Group events: upcoming or past |
| `eventUrls` | array | Event URLs or IDs |
| `maxItems` | integer (min 1) | Max events |
| `proxyConfiguration` | object | Restricted access control **not used** |

## beehiiv-newsletter-scraper

`khadinakbar/beehiiv-newsletter-scraper` · ID `qK1jqOSUmQsIdvBit` · build 1.0.11 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `publicationUrls` | array | Publication URLs |
| `postUrls` | array | Post URLs |
| `scrapeMode` | string (one of metadata, metadata_posts, full) | Scrape Mode |
| `maxPostsPerPublication` | integer (min 1; max 500) | Max Posts Per Publication |
| `maxResults` | integer (min 1; max 5000) | Max Total Results |

## substack-posts-scraper

`khadinakbar/substack-posts-scraper` · ID `U2vs9AzwTDlMEbbWp` · build 0.2.2 · required: `startUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Substack publication or post URLs |
| `maxPosts` | integer (min 1; max 2000) | Max posts per publication |
| `includeBodyHtml` | boolean | Include full body HTML |
| `includeBodyText` | boolean | Include plain text body |
| `publishedAfter` | string | Published after (ISO date) |
| `publishedBefore` | string | Published before (ISO date) |
| `audience` | string (one of all, free, paid) | Audience filter |
| `proxyConfiguration` | object | Restricted access control **not used** |

## scrape-luma-events

ID `3JyCkOcgh4tjUanzW`. Live metadata/schema unavailable at inspection. Treat as a coverage gap until a fresh read verifies it; do not run from assumptions.
