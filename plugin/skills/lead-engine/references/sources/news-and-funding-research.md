# News and funding research source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## google-news-scraper

`khadinakbar/google-news-scraper` · ID `7vQKF8hrfRaAk7g50` · build 0.2.2 · required: mode-specific (check live schema).
Extract news articles from Google News by keyword, topic, or URL. Use only permitted direct/public or licensed API access verified against the actual build. Stop on access denial or rate limits; see the source access gat

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search Queries (Keywords) |
| `topics` | array (one of WORLD, NATION, BUSINESS, TECHNOLOGY, ENTERTAINMENT, SPORTS, SCIENCE, HEALTH) | Built-in Google News Topics |
| `topicUrls` | array | Custom Google News Section URLs |
| `startUrls` | array | Direct RSS Feed URLs |
| `maxResultsPerQuery` | integer (min 1; max 100) | Max Articles Per Query / Topic |
| `regionLanguage` | string (51 options) | Region & Language |
| `timeRange` | string (one of any, 1h, 1d, 7d, 30d, 1y) | Time Range (Published Within) |
| `extractFullText` | boolean | Extract Full Article Text |
| `decodeUrls` | boolean | Decode Real Article URLs |
| `deduplicateResults` | boolean | Deduplicate Results |

## reuters-news-scraper

`khadinakbar/reuters-news-scraper` · ID `OBza10QwXDnly48T3` · build 0.1.4 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `sections` | array (12 options) | Reuters sections |
| `searchKeywords` | array | Keyword filter |
| `searchQuery` | string | Keyword search (Bing News site:reuters.com) |
| `articleUrls` | array | Article URLs |
| `languages` | array (one of en, de, es, fr, pt, all) | Languages |
| `sinceHours` | integer (min 0) | Only articles newer than (hours) |
| `maxItems` | integer (min 1; max 500) | Max articles |
| `maxSitemapPages` | integer (min 1; max 8) | Max sitemap pages |
| `proxyConfiguration` | object | Restricted access control **not used** |

## financial-times-news-scraper

`khadinakbar/financial-times-news-scraper` · ID `3pqzg1Y6WzZM4ceLY` · build 0.1.3 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `sections` | array (17 options) | FT RSS sections |
| `searchKeywords` | array | Keyword filter |
| `searchQuery` | string | Keyword search (Bing News site:ft.com) |
| `articleUrls` | array | Article URLs |
| `sinceHours` | integer (min 0) | Only articles newer than (hours) |
| `maxItems` | integer (min 1; max 500) | Max articles |
| `proxyConfiguration` | object | Restricted access control **not used** |

## bloomberg-news-scraper

`khadinakbar/bloomberg-news-scraper` · ID `PdjMcLv1UDIkh4NEM` · build 0.1.10 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `sections` | array (13 options) | Bloomberg sections |
| `searchKeywords` | array | Keyword filter |
| `tickers` | array | Ticker filter |
| `sinceHours` | integer (min 0) | Only articles newer than (hours) |
| `maxItems` | integer (min 1; max 2000) | Max articles |
| `proxyConfiguration` | object | Restricted access control **not used** |

## sec-edgar-all-in-one-scraper

`khadinakbar/sec-edgar-all-in-one-scraper` · ID `2Jte3UqcYwduMjhid` · build 0.2.7 · required: `query`.
Pass ANY of: ticker (AAPL), CIK (0000320193), accession URL, accession number (0000320193-25-000123), or free-text keyword query. The actor auto-detects intent and routes to the correct SEC endpoint. Set `mode` to overri

| Field | Type | Meaning |
| --- | --- | --- |
| `query` | string | Query (ticker, CIK, URL, accession, or keyword) |
| `mode` | string (10 options) | Mode (auto-detect by default) |
| `formTypes` | array | Filter by form types |
| `dateFrom` | string | Filing date from (inclusive) |
| `dateTo` | string | Filing date to (inclusive) |
| `maxResults` | integer (min 1; max 10000) | Max results |
| `includeFullText` | boolean | Include full filing text |
| `enableAiSummary` | boolean | AI-summarize filings |
| `xbrlConcept` | string | XBRL concept (us-gaap or dei tag) |
