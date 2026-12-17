# Startups and software source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## producthunt-scraper-pro

`khadinakbar/producthunt-scraper-pro` · ID `DTljt4BJQ9K6xJp14` · build 1.4.18 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `mode` | string (one of leaderboard, search, topic, urls) | Scraping Mode |
| `leaderboardPeriod` | string (one of daily, weekly, monthly, yearly) | Leaderboard Period |
| `searchQuery` | string | Search Query |
| `topic` | string | Topic Slug |
| `startUrls` | array | Start URLs |
| `maxResults` | integer (min 1; max 20000) | Max Results |
| `excludeProductHuntUrls` | array | Exclude Product Hunt Launch URLs |
| `productHuntResumeCursor` | string | Product Hunt Resume Cursor |
| `includeAllProducts` | boolean | Include All Published Products |
| `maxConcurrency` | integer (min 1; max 5) | Max Concurrency |
| `enrichEmails` | boolean | Find Email Addresses **contact stage** |
| `resolveWebsites` | boolean | Resolve Product Websites |
| `maxWebsitePages` | integer (min 1; max 5) | Maximum Website Pages per Product |
| `maxEmailsPerProduct` | integer (min 1; max 3) | Maximum Public Emails per Product **contact stage** |
| `verifyEmails` | boolean | Verify Emails with EmailListVerify **contact stage** |
| `findContacts` | boolean | Fill Missing Contacts **contact stage** |
| `websiteUrlOverrides` | array | Approved External Website Overrides |
| `startDate` | string | Start Date (YYYY-MM-DD) |
| `endDate` | string | End Date (YYYY-MM-DD) |
| `lookbackDays` | integer (min 1; max 365) | Lookback Days |
| `outputMode` | string (one of full, lean, leads) | Output Mode |

## ycombinator-scraper

`khadinakbar/ycombinator-scraper` · ID `it8FpWzwrVxQlmofi` · build 0.3.2 · required: mode-specific (check live schema).
Scrape the Y Combinator ecosystem — companies (5,700+), founders (8,000+), open jobs (3,000+), news mentions and YC Launch posts. Three ways to use it, pick any one:

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | 🔗 Start URLs (paste any YC URL — auto-routed) |
| `mode` | string (one of companies, jobs) | 🎯 Mode (used when Start URLs is empty) |
| `query` | string | 🔎 Free-text query |
| `batches` | array (48 options) | 🏢 Companies · YC Batches |
| `industries` | array (9 options) | 🏢 Companies · Industries |
| `regions` | array (17 options) | 🏢 Companies · HQ Regions |
| `topCompany` | boolean | 🏢 Companies · Top Companies Only |
| `isHiring` | boolean | 🏢 Companies · Hiring Companies Only |
| `nonprofit` | boolean | 🏢 Companies · Nonprofits Only |
| `minTeamSize` | integer (min 0; max 100000) | 🏢 Companies · Minimum Team Size |
| `maxTeamSize` | integer (min 0; max 100000) | 🏢 Companies · Maximum Team Size |
| `jobRole` | string (10 options) | 💼 Jobs · Role |
| `jobLocation` | string | 💼 Jobs · Location |
| `scrapeFounders` | boolean | 👥 Enrich · Scrape Founders |
| `scrapeOpenJobs` | boolean | 💼 Enrich · Scrape Open Jobs per Company |
| `scrapeJobDescriptions` | boolean | 📝 Enrich · Scrape Full Job Descriptions |
| `scrapeNewsAndLaunches` | boolean | 📰 Enrich · Scrape News Mentions & YC Launch Posts |
| `maxResults` | integer (min 0; max 100000) | 🔢 Maximum Results |
| `startPage` | integer (min 0; max 9999) | 📄 Pagination · Start Page (0-based Algolia offset) |
| `pageLimit` | integer (min 0; max 1000) | 📄 Pagination · Page Limit (max Algolia pages to crawl) |
| `monitoringMode` | boolean | 🛰️ Monitoring Mode (incremental scheduled runs) |
| `proxyConfiguration` | object | Restricted access control **not used** |

## shopify-app-store-scraper

`khadinakbar/shopify-app-store-scraper` · ID `nvdkTgPT0l2uOTwgl` · build 0.1.6 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Search queries |
| `startUrls` | array | Start URLs |
| `mode` | string (one of auto, search, category, app_detail, reviews) | Mode |
| `scrapeReviews` | boolean | Also scrape reviews for each app |
| `enrichDetails` | boolean | Enrich search/category results with full detail **contact stage** |
| `maxApps` | integer (min 1; max 5000) | Max apps per query/category |
| `maxReviews` | integer (min 1; max 20000) | Max reviews per app |
| `reviewSort` | string (one of most_recent, highest_rating, lowest_rating, most_helpful) | Review sort order |
| `reviewRating` | integer (min 0; max 5) | Filter reviews by star rating |
| `country` | string | Proxy country |
| `maxConcurrency` | integer (min 1; max 50) | Max concurrency |
| `proxyConfiguration` | object | Restricted access control **not used** |

## salesforce-appexchange-scraper

`khadinakbar/salesforce-appexchange-scraper` · ID `wHmSH8gBGgMFVKYMU` · build 1.1.2 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `listingUrls` | array | Listing URLs or IDs |
| `listingType` | string (one of App, Consulting) | Listing type (browse mode) |
| `keyword` | string | Keyword filter (browse mode) |
| `maxResults` | integer (min 1; max 5000) | Max results |
| `maxScan` | integer (min 1; max 5000) | Max listings to scan (keyword mode) |
| `proxyConfiguration` | object | Restricted access control **not used** |

## apify-store-scraper

`khadinakbar/apify-store-scraper` · ID `LfwBeMS8ej3n1p8QK` · build 1.1.9 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `categoryNames` | array | Category Names |
| `sortBy` | string (one of popularity, newest, lastUpdate, totalUsers, relevance) | Sort By |
| `pricingModels` | string (one of All, FREE, PAID) | Pricing Models |
| `maintainedBy` | string (one of All Developers, apify) | Maintained By |
| `maxItems` | integer (min 0) | Max Items |
| `enrichDetails` | boolean | Enrich with Detail Data **contact stage** |
| `detailConcurrency` | integer (min 1; max 20) | Detail Fetch Concurrency |

## startup-investors-scraper

`khadinakbar/startup-investors-scraper` · ID `KNOFDhdwSdfQQi9uj` · build 0.1.7 · required: `lists`.

| Field | Type | Meaning |
| --- | --- | --- |
| `lists` | array | Investor lists |
| `investorTypes` | array | Investor type filter |
| `stages` | array | Funding stage filter |
| `geographies` | array | Geography filter |
| `checkSizeContains` | array | Check size contains |
| `leadOnly` | boolean | Lead investors only |
| `maxInvestors` | integer (min 1; max 5000) | Max investors |
| `proxyConfiguration` | object | Restricted access control **not used** |

## pitchbook-scraper

`khadinakbar/pitchbook-scraper` · ID `AUNBd9g5ZZk4E4YzN` · build 0.2.8 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `profileUrls` | array | Public PitchBook URLs **contact stage** |
| `maxItems` | integer (min 1; max 25) | Maximum records |
| `useApifyProxy` | boolean | Restricted access control **not used** |
| `useGoogleSearchFallback` | boolean | Restricted access control **not used** |

## acquire-com-scraper

ID `IzMeaEaveAmTFhndd`. Live metadata/schema unavailable at inspection. Treat as a coverage gap until a fresh read verifies it; do not run from assumptions.
