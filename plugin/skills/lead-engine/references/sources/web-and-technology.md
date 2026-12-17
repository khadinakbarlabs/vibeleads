# Web and technology source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## scrape-google-serp

`khadinakbar/scrape-google-serp` · ID `z0r97dqhtUQk2AXd8` · build 1.0.21 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Search Queries |
| `startUrls` | array | Direct Google Search URLs |
| `maxResultsPages` | integer (min 1; max 50) | Max Result Pages Per Query |
| `resultsPerPage` | integer (min 10; max 100) | Results Per Page |
| `countryCode` | string | Country Code (gl) |
| `languageCode` | string | Language Code (hl) |
| `includeAds` | boolean | Extract Ad Results |
| `includeFeaturedSnippet` | boolean | Extract Featured Snippet |
| `includePeopleAlsoAsk` | boolean | Extract People Also Ask |
| `includeRelatedSearches` | boolean | Extract Related Searches |
| `includeKnowledgeGraph` | boolean | Extract Knowledge Graph |
| `maxConcurrency` | integer (min 1; max 20) | Max Concurrent Requests |

## bing-search-scraper

`khadinakbar/bing-search-scraper` · ID `Vwq0iHM2LAMo5Vvq6` · build 0.3.3 · required: `queries`.
Configure Bing SERP scraping. Provide queries or direct Bing URLs; pick country/language/market for localized results.

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Search queries or Bing URLs |
| `country` | string (33 options) | Country code |
| `language` | string (22 options) | Language code |
| `safeSearch` | string (one of off, moderate, strict) | SafeSearch filter |
| `maxResultsPerQuery` | integer (min 1; max 200) | Max results per query |
| `includeAds` | boolean | Include sponsored ads |
| `includeCopilotAnswer` | boolean | Include Microsoft Copilot AI answer |
| `includeRelatedSearches` | boolean | Include related searches & PAA |
| `fallbackMode` | string (one of auto, always, never) | Restricted access control **not used** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## website-tech-stack-detector

`khadinakbar/website-tech-stack-detector` · ID `CSan7jscwV91lGDM9` · build 0.1.5 · required: mode-specific (check live schema).
Each successfully analyzed URL is billed as tech-stack-detected. Use only permitted direct/public or licensed API access verified against the actual build. Stop on access denial or rate limits; see the source access gate

| Field | Type | Meaning |
| --- | --- | --- |
| `websiteUrls` | array | Website URLs |
| `startUrls` | array | Start URLs (alias) |
| `maxUrls` | integer (min 1; max 50) | Max URLs per run |
| `includeEvidence` | boolean | Include evidence excerpts |
| `requestTimeoutSecs` | integer (min 5; max 60) | Per-URL request timeout (seconds) |
| `proxyConfiguration` | object | Restricted access control **not used** |

## website-stack-evidence-audit

`khadinakbar/website-stack-evidence-audit` · ID `XFAdEZmNTVz0ZnZ9M` · build 0.1.15 · required: `startUrls`.
Configure a current public website technology audit with this focused BuiltWith alternative. It returns source-evidenced point-in-time results rather than historical or reverse technology data.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Start URLs |
| `dataMode` | string (one of live_only, hybrid_premium) | Technology coverage |
| `pathsToInspect` | array | Same-site paths to inspect |
| `maxPagesPerDomain` | integer (min 1; max 4) | Maximum pages per domain |
| `maxDomains` | integer (min 1; max 50) | Maximum domains |
| `useApifyProxy` | boolean | Restricted access control **not used** |
| `responseFormat` | string (one of detailed, concise) | Response format |

## wappalyzer-alternative

`khadinakbar/wappalyzer-alternative` · ID `d2R7wTDKZYk1ekBfh` · build 1.0.13 · required: `startUrls`.
Analyze known public website URLs with a managed technology catalog and current HTML/HTTP-header evidence. Every accepted URL produces at most one report with source and freshness fields. The Actor does not use login ses
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Website URLs |
| `maxUrls` | integer (min 1; max 25) | Maximum URLs to process |
| `requestTimeoutSecs` | integer (min 5; max 60) | Request timeout in seconds |
| `useProviderCatalog` | boolean | Use managed technology catalog |
| `useApifyProxyFallback` | boolean | Restricted access control **not used** |

## website-seo-spider

`khadinakbar/website-seo-spider` · ID `f0PPU2rWRKUBwAfeZ` · build 0.2.5 · required: `startUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Start URLs |
| `crawlScope` | string (one of same-hostname, same-domain, page-only) | Crawl scope |
| `maxPages` | integer (min 1; max 2000) | Max pages |
| `maxDepth` | integer (min 0; max 20) | Max crawl depth |
| `seedFromSitemap` | boolean | Seed from sitemap |
| `respectRobotsTxt` | boolean | Respect robots.txt |
| `ignoreUrlParameters` | boolean | Ignore URL parameters |
| `maxConcurrency` | integer (min 1; max 20) | Max concurrency |
| `fetchMode` | string (one of direct, residential) | Fetch mode |
| `proxyConfiguration` | object | Restricted access control **not used** |

## website-backlink-checker

`khadinakbar/website-backlink-checker` · ID `rCohK9eJbjiovPN6s` · build 0.1.2 · required: `targets`.
Check inbound backlinks for a domain or page URL. Returns referring pages, anchors, referring domains, or a one-row summary.

| Field | Type | Meaning |
| --- | --- | --- |
| `targets` | array | Targets |
| `mode` | string (one of backlinks, referring_domains, anchors, summary) | Mode |
| `maxResults` | integer (min 1; max 100) | Max results |
| `dofollowOnly` | boolean | Dofollow only |
| `excludeLost` | boolean | Exclude lost links |
| `includeSubdomains` | boolean | Include subdomains |
| `excludeInternalBacklinks` | boolean | Exclude internal backlinks |

## backlink-opportunity-finder

`khadinakbar/backlink-opportunity-finder` · ID `n1uR8aWhzOBYhxLJl` · build 1.0.14 · required: `keywords`.
Find public, contextually relevant link prospects through live Google organic-search footprints.

| Field | Type | Meaning |
| --- | --- | --- |
| `keywords` | array | Keywords or topics |
| `targetDomain` | string | Your domain to exclude |
| `opportunityTypes` | array (one of resource_page, guest_post, listicle, directory, podcast, expert_roundup) | Prospect types |
| `excludeDomains` | array | Domains to exclude |
| `countryCode` | string | Search country |
| `languageCode` | string | Search language |
| `maxResultsPerKeyword` | integer (min 1; max 100) | Maximum prospects per keyword |
| `maxPagesPerQuery` | integer (min 1; max 5) | Maximum Google pages per footprint |
| `minimumRelevanceScore` | integer (min 0; max 100) | Minimum relevance score |
