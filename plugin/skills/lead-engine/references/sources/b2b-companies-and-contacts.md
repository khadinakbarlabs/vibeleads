# B2B companies and contacts source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## b2b-lead-finder-enrichment

`khadinakbar/b2b-lead-finder-enrichment` · ID `hUKhKQ3mQGtYSfct3` · build 1.0.28 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Batch search queries (agency / multi-city mode) |
| `searchQuery` | string | Business type / industry |
| `location` | string | Location (city, state, or country) |
| `maxResults` | integer (min 1; max 1000) | Maximum number of leads to return |
| `enableEnrichment` | boolean | Enable email enrichment (crawl business websites) **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## universal-lead-finder

`khadinakbar/universal-lead-finder` · ID `qTbWrJckpXQaUe83d` · build 1.0.24 · required: mode-specific (check live schema).
Find B2B leads with emails, phones, and social profiles. Use only permitted direct/public or licensed API access verified against the actual build. Stop on access denial or rate limits; see the source access gate.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search Query |
| `location` | string | Location (optional) |
| `startUrls` | array | Website URLs (direct mode) |
| `maxResults` | integer (min 1; max 1000) | Max Results |
| `crawlWebsites` | boolean | Enrich with website data (emails & social) |
| `includeSubpages` | boolean | Crawl contact/about subpages |
| `proxyConfiguration` | object | Restricted access control **not used** |

## lead-finder-pro

`khadinakbar/lead-finder-pro` · ID `YXDqLHgkNFKNxyYpo` · build 1.1.4 · required: `searchQueries`.
Find public business websites for one or more B2B searches, then optionally collect contact routes displayed on their homepages.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Business search terms |
| `location` | string | Location |
| `maxResults` | integer (min 1; max 100) | Maximum unique business leads |
| `enrichContacts` | boolean | Collect homepage contact routes **contact stage** |
| `includeDirectories` | boolean | Include directory and social results |
| `excludeDomains` | array | Domains to exclude |

## linkedin-company-search-scraper

`khadinakbar/linkedin-company-search-scraper` · ID `EmXJMBaKn5SccxM9x` · build 0.2.2 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `keywords` | string | Keywords |
| `industry` | string | Industry |
| `location` | string | Location |
| `country` | string | Country |
| `maxResults` | integer (min 1; max 500) | Max companies |
| `enrich` | boolean | Deep enrich each company **contact stage** |

## linkedin-company-profile-scraper

`khadinakbar/linkedin-company-profile-scraper` · ID `gn2BKbv4n9GIexJKQ` · build 0.1.4 · required: `companyUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `companyUrls` | array | LinkedIn companies |
| `maxCompanies` | integer (min 1; max 1000) | Maximum companies |
| `includeSimilarCompanies` | boolean | Include similar companies |
| `includeEmployeesSample` | boolean | Include sample employees **contact stage** |
| `maxEmployeesSample` | integer (min 1; max 100) | Max sample employees **contact stage** |
| `includeRawData` | boolean | Include raw response data |

## linkedin-company-details-scraper

`khadinakbar/linkedin-company-details-scraper` · ID `VhnNYP5gZkMlC9n35` · build 0.1.9 · required: `companyUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `companyUrls` | array | LinkedIn company URLs or slugs |
| `includePosts` | boolean | Include recent company posts |
| `maxCompanies` | integer (min 1; max 1000) | Max companies |

## linkedin-company-by-domain-scraper

`khadinakbar/linkedin-company-by-domain-scraper` · ID `rIx5BxFR9Pxvbe4wX` · build 0.1.9 · required: `domains`.
Paste company domains or homepage URLs to resolve each one to its public LinkedIn company page.

| Field | Type | Meaning |
| --- | --- | --- |
| `domains` | array | Company domains or URLs |
| `maxResultsPerDomain` | integer (min 1; max 5) | Max LinkedIn matches per domain |
| `includeSerpEvidence` | boolean | Include SERP evidence |
| `minConfidence` | number (min 0; max 1) | Minimum confidence threshold |

## linkedin-company-finder-from-website

`khadinakbar/linkedin-company-finder-from-website` · ID `rs9pkKCfDcdihqtWS` · build 0.1.3 · required: `websites`.
Paste company website URLs or domains to resolve each one to its public LinkedIn company page. One row per website: found with URL/slug/name/confidence, or a free CLEAR row when there is no public match.

| Field | Type | Meaning |
| --- | --- | --- |
| `websites` | array | Company websites or domains |
| `maxItems` | integer (min 1; max 100) | Max found companies |
| `minConfidence` | integer (min 40; max 95) | Minimum match confidence |
| `enrichCompany` | boolean | Enrich matched companies **contact stage** |
| `maxConcurrency` | integer (min 1; max 5) | Max concurrency |

## linkedin-people-search-scraper

`khadinakbar/linkedin-people-search-scraper` · ID `S6dSWuZpECzcBhWIc` · build 0.1.13 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `jobTitle` | string | Job title |
| `location` | string | Location |
| `currentCompany` | string | Company |
| `school` | string | School / university |
| `keywords` | string | Free-text keywords |
| `profileUrls` | array | Direct profile URLs (skip search) **contact stage** |
| `enrichProfiles` | boolean | Deep profile enrichment **contact stage** |
| `maxResults` | integer (min 1; max 500) | Max results |
| `resultsRegion` | string | Google region |

## linkedin-profile-details-scraper

`khadinakbar/linkedin-profile-details-scraper` · ID `96FrUYrH0Zm6SU9K5` · build 0.1.4 · required: `profileUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `profileUrls` | array | LinkedIn profile URLs or handles **contact stage** |
| `maxProfiles` | integer (min 1; max 1000) | Max profiles **contact stage** |
| `outputMode` | string (one of full, compact) | Output detail level |
| `includeRawData` | boolean | Include raw response payload |

## linkedin-company-employee-scraper

`khadinakbar/linkedin-company-employee-scraper` · ID `10OSHG9C9mP30WFrN` · build 0.3.8 · required: `companyUrls`.
Scrape visible LinkedIn company employees from company URLs. Use this actor for account mapping, recruiting research, lead sourcing, and profile-URL seed lists. Do not use it for private LinkedIn data, guaranteed complet

| Field | Type | Meaning |
| --- | --- | --- |
| `companyUrls` | array | LinkedIn company URLs |
| `maxEmployees` | integer (min 1; max 2500) | Max employees **contact stage** |
| `maxEmployeesPerCompany` | integer (min 1; max 1000) | Max employees per company **contact stage** |
| `mode` | string (one of auto, publicSearch, linkedinPeopleTab) | Scrape mode |
| `searchQuery` | string | Search query |
| `jobTitles` | array | Job title filters |
| `locations` | array | Location filters |
| `includeProfileDetails` | boolean | Visit profile detail pages **not used** |
| `maxConcurrency` | integer (min 1; max 5) | Max concurrency |
| `proxyConfiguration` | object | Restricted access control **not used** |

## linkedin-sales-navigator-scraper

`khadinakbar/linkedin-sales-navigator-scraper` · ID `VsSYUBBqsszsxMntS` · build 0.1.8 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `salesNavigatorUrl` | string | Sales Navigator search URL |
| `jobTitle` | string | Job title |
| `location` | string | Location |
| `currentCompany` | string | Company |
| `school` | string | School / university |
| `keywords` | string | Free-text keywords |
| `profileUrls` | array | Direct profile URLs (enrich a lead list) **contact stage** |
| `enrichProfiles` | boolean | Deep profile enrichment **contact stage** |
| `maxResults` | integer (min 1; max 500) | Max leads |
| `resultsRegion` | string | Google region |
| `preferProvider` | string (one of scrapecreators, sociavault) | Primary data provider |

## linkedin-sales-account-scraper

`khadinakbar/linkedin-sales-account-scraper` · ID `52YUfbphiN2IesXUi` · build 0.1.3 · required: mode-specific (check live schema).
Turn a LinkedIn Sales Navigator account (company) search into public LinkedIn company records. Paste an SN account-search URL, public company URLs, or industry/location filters. Returns name, LinkedIn URL, industry, size

| Field | Type | Meaning |
| --- | --- | --- |
| `salesNavigatorUrl` | string | Sales Navigator account search URL |
| `industry` | string | Industry |
| `location` | string | Headquarters / location |
| `companyName` | string | Company name |
| `keywords` | string | Free-text keywords |
| `companyUrls` | array | Direct company URLs |
| `enrichAccounts` | boolean | Deep company enrichment **contact stage** |
| `maxResults` | integer (min 1; max 250) | Max accounts |
| `resultsRegion` | string | Google region |

## dnb-companies-scraper

`khadinakbar/dnb-companies-scraper` · ID `QYoGBoZGWKtsoTJCB` · build 0.2.4 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | D&B directory URLs |
| `industryPath` | string | Industry path (search mode) |
| `countryIsoCode` | string | Country (2-letter ISO) |
| `regionName` | string | Region / state (search mode) |
| `maxResults` | integer (min 1; max 1000) | Max companies |
| `enrichDetails` | boolean | Enrich with full company profile **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## companies-house-uk-scraper

`khadinakbar/companies-house-uk-scraper` · ID `IRRvAn8X2ll9zTIgh` · build 0.2.4 · required: mode-specific (check live schema).
Look up UK Companies House companies, directors (officers), and persons with significant control (PSCs) through the official Public Data API. Pass company numbers, company names, officer names, or Companies House URLs. N

| Field | Type | Meaning |
| --- | --- | --- |
| `companyNumbers` | array | Company numbers |
| `companyNames` | array | Company names / search queries |
| `searchQueries` | array | Alias: search queries |
| `officerNames` | array | Officer / director names |
| `companyUrls` | array | Companies House URLs |
| `includeOfficers` | boolean | Include directors / officers |
| `includePscs` | boolean | Include PSCs |
| `includeResignedOfficers` | boolean | Include resigned officers |
| `includeCeasedPscs` | boolean | Include ceased PSCs |
| `emitOfficerLeadRows` | boolean | Emit flat officer lead rows |
| `maxResults` | integer (min 1; max 100) | Max company results |
| `maxSearchResultsPerQuery` | integer (min 1; max 20) | Max search hits per query |
| `maxConcurrency` | integer (min 1; max 5) | Max concurrency |
| `companiesHouseApiKey` | string | Leave empty; VibeLeads never supplies keys **not used** |

## apollo-alternative

`khadinakbar/apollo-alternative` · ID `7chyRbD6rRl5uSvid` · build 0.1.9 · required: mode-specific (check live schema).
Find public LinkedIn profiles through a bounded web-search workflow. VibeLeads scope: qualify companies first. Optional contact extraction stays disabled in discovery; enable only a reviewed, relevant contact stage for n
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `jobTitles` | array | Job titles |
| `keywords` | array | Role or expertise keywords |
| `companyNames` | array | Companies |
| `industry` | string | Industry keyword |
| `location` | string | Location keyword |
| `country` | string | Search country |
| `maxResults` | integer (min 1; max 100) | Maximum prospects |

## zoominfo-alternative

`khadinakbar/zoominfo-alternative` · ID `Y6fgJKtKB3iDq1wbO` · build 0.1.12 · required: `companies`.
Enrich a caller-supplied list of company domains from each company’s public website. VibeLeads scope: qualify companies first. Optional contact extraction stays disabled in discovery; enable only a reviewed, relevant con
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `companies` | array | Companies to enrich |
| `maxCompanies` | integer (min 1; max 100) | Maximum companies to process |
| `maxPagesPerCompany` | integer (min 1; max 3) | Maximum public pages per company |
| `includePublishedContacts` | boolean | Include website-published contacts **contact stage** |
| `includeTechnologySignals` | boolean | Include technology signals |
| `requestTimeoutSecs` | integer (min 5; max 60) | Request timeout in seconds |
| `useApifyUnblockerFallback` | boolean | Restricted access control **not used** |
| `preferApifyUnblocker` | boolean | Restricted access control **not used** |

## rocketreach-alternative

`khadinakbar/rocketreach-alternative` · ID `kFR5TDChnXFhWBRu0` · build 0.2.8 · required: mode-specific (check live schema).
Find or validate work email for known B2B contacts, or search public professional profiles by an explicit professional query. Work-email routes use EmailListVerify; public-profile search uses HarvestAPI and returns only 
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `operation` | string (one of work_email_enrichment, public_profile_search) | Operation |
| `contacts` | array | Known B2B contacts **contact stage** |
| `publicProfileSearch` | object | Public professional-profile search **contact stage** |
| `maxProfiles` | integer (min 1; max 25) | Maximum public profiles **contact stage** |
| `enrichmentMode` | string (one of find_and_verify, verify_supplied_email, candidate_only) | Enrichment mode **contact stage** |
| `fallbackPolicy` | string (one of strict, dns_candidate) | Restricted access control **not used** |
| `maxResults` | integer (min 1; max 200) | Maximum contact enrichments |
| `maxCandidatesPerContact` | integer (min 1; max 5) | Maximum candidates per contact **not used** |
| `includeMxValidatedCandidates` | boolean | Include MX-valid email candidates **not used** |

## clearbit-alternative

`khadinakbar/clearbit-alternative` · ID `SDthf1Y3UTZJYbtfr` · build 1.0.6 · required: `companies`.
Enrich a caller-supplied domain list from each company’s public website. VibeLeads scope: qualify companies first. Optional contact extraction stays disabled in discovery; enable only a reviewed, relevant contact stage f
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `companies` | array | Companies to enrich |
| `maxCompanies` | integer (min 1; max 100) | Maximum companies to process |
| `maxPagesPerCompany` | integer (min 1; max 4) | Maximum public pages per company |
| `includePublishedContacts` | boolean | Include website-published business contacts **contact stage** |
| `includeTechnologySignals` | boolean | Include observed technology signals |
| `useProxyFallback` | boolean | Restricted access control **not used** |
| `requestTimeoutSecs` | integer (min 5; max 40) | Per-page request timeout seconds |

## lusha-alternative

`khadinakbar/lusha-alternative` · ID `n7oPOKjLe1OLcfC5Q` · build 0.1.5 · required: `contacts`.
Check a caller-supplied list of known B2B people against public pages owned by their supplied employer domain. The Actor returns only reviewable public-page evidence and never searches a proprietary people database, gues
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `contacts` | array | Known B2B contacts **contact stage** |
| `maxContacts` | integer (min 1; max 25) | Maximum contacts to process **contact stage** |
| `maxPagesPerContact` | integer (min 1; max 3) | Maximum public pages per contact **contact stage** |
| `requestTimeoutSecs` | integer (min 5; max 20) | Request timeout in seconds |
| `responseFormat` | string (one of detailed, concise) | Response detail |
| `useApifyUnblockerFallback` | boolean | Restricted access control **not used** |

## cognism-alternative

`khadinakbar/cognism-alternative` · ID `3vN9tAAV1lCR8vorN` · build 0.8.3 · required: `accounts`.
Research caller-supplied company domains through a small set of public company-owned pages. Returns public account context, visibly published business emails, source URLs, and explicit collection outcomes; it does not ac
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `accounts` | array | Known B2B accounts |
| `maxAccounts` | integer (min 1; max 20) | Maximum accounts to process |
| `maxPagesPerAccount` | integer (min 1; max 5) | Maximum public pages per account |
| `requestTimeoutSecs` | integer (min 5; max 30) | Per-page request timeout |
| `useApifyUnblockerFallback` | boolean | Restricted access control **not used** |
| `preferApifyUnblocker` | boolean | Restricted access control **not used** |

## seamless-ai-alternative

`khadinakbar/seamless-ai-alternative` · ID `wptNZi3zSlTeqJTfx` · build 0.1.7 · required: `contacts`.
Provide people you already know and their company domains. The Actor only reads public company pages; it does not search private contact databases or infer email addresses.
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `contacts` | array | Known contacts and company domains **contact stage** |
| `maxContacts` | integer (min 1; max 25) | Maximum contacts to process **contact stage** |
| `maxPagesPerContact` | integer (min 1; max 4) | Maximum public pages per contact **contact stage** |
| `requestTimeoutSecs` | integer (min 5; max 45) | Per-page request timeout (seconds) |
| `useApifyUnblockerFallback` | boolean | Restricted access control **not used** |
| `preferApifyUnblocker` | boolean | Restricted access control **not used** |

## snov-io-alternative

`khadinakbar/snov-io-alternative` · ID `8WS1icazgH7IGOhK7` · build 0.1.7 · required: `targets`.
Research company domains you are authorized to contact. The Actor returns only visibly published business emails with source URLs and never guesses addresses or checks private databases.
Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.

| Field | Type | Meaning |
| --- | --- | --- |
| `targets` | array | Company domains to research |
| `maxTargets` | integer (min 1; max 25) | Maximum domains to process |
| `maxPagesPerTarget` | integer (min 1; max 5) | Maximum same-site pages per domain |
| `requestTimeoutSecs` | integer (min 5; max 45) | Per-page request timeout in seconds |
| `useApifyUnblockerFallback` | boolean | Restricted access control **not used** |
| `preferApifyUnblocker` | boolean | Restricted access control **not used** |
