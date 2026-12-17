# Suppliers and tenders source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## alibaba-listings-scraper

`khadinakbar/alibaba-listings-scraper` · ID `15WbTOWces7c1L664` · build 1.2.5 · required: mode-specific (check live schema).
Search Alibaba.com B2B listings by keyword (or paste search/category URLs) and export product cards with price range, MOQ, supplier name, country, years on Alibaba, verified / gold-supplier / trade-assurance flags, and r

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search keyword |
| `startUrls` | array | Start URLs (search/category pages) |
| `maxResults` | integer (min 1; max 10000) | Max products |
| `sortBy` | string (one of relevance, transactionDesc, responseRate, priceAsc, priceDesc, newest) | Sort results by |
| `minPrice` | integer (min 0) | Minimum unit price (USD) |
| `maxPrice` | integer (min 0) | Maximum unit price (USD) |
| `minMoq` | integer (min 1) | Minimum MOQ to allow (lower bound) |
| `maxMoq` | integer (min 1) | Maximum MOQ to allow (upper bound) |
| `verifiedOnly` | boolean | Verified / Gold Supplier only |
| `tradeAssuranceOnly` | boolean | Trade Assurance only |
| `minSupplierYears` | integer (min 0) | Minimum supplier years on Alibaba |
| `supplierCountries` | array | Supplier country codes (ISO-2) |
| `minRating` | integer (min 0; max 5) | Minimum supplier rating |
| `minOrders` | integer (min 0) | Minimum orders / transactions |
| `site` | string (one of www.alibaba.com) | Alibaba domain |
| `proxyConfiguration` | object | Restricted access control **not used** |

## thomasnet-suppliers-scraper

`khadinakbar/thomasnet-suppliers-scraper` · ID `ZAoqDpC01eOCZ8KdQ` · build 1.1.12 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search keywords |
| `startUrls` | array | ThomasNet nsearch or profile URLs |
| `maxResults` | integer (min 1; max 5000) | Max suppliers |
| `maxPagesPerQuery` | integer (min 1; max 50) | Max pages per query |
| `enrichDetails` | boolean | Scrape full supplier profiles **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## importyeti-scraper

`khadinakbar/importyeti-scraper` · ID `LdxFVnIbSOX7MCEP3` · build 0.2.9 · required: mode-specific (check live schema).
Search ImportYeti for US importers and foreign suppliers using ImportYeti's stable search API. Provide either searchQueries (company names or product keywords) or startUrls (direct ImportYeti profile URLs). Each unique m

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search queries |
| `startUrls` | array | ImportYeti profile URLs |
| `maxResultsPerQuery` | integer (min 1; max 500) | Max profiles per search query |
| `countryCode` | string | Country code filter (optional) |
| `typeFilter` | string (one of both, company, supplier) | Importer / supplier filter |
| `minShipments` | integer (min 0) | Minimum total shipments filter |
| `proxyConfiguration` | object | Restricted access control **not used** |

## sam-gov-scraper

`khadinakbar/sam-gov-scraper` · ID `SZC3tSm0Rhoc9KRzO` · build 1.0.10 · required: `query`.
Use this actor to search published U.S. federal contract opportunities through the official SAM.gov Opportunities API. It does not submit, edit, or publish notices.

| Field | Type | Meaning |
| --- | --- | --- |
| `query` | string | Opportunity title keywords |
| `noticeTypes` | array (9 options) | Notice types |
| `naicsCode` | string | NAICS code |
| `setAsideCode` | string | Set-aside code |
| `state` | string | Place-of-performance state |
| `agency` | string | Agency or organization |
| `postedFrom` | string | Posted from |
| `postedTo` | string | Posted to |
| `responseDueFrom` | string | Response deadline from |
| `responseDueTo` | string | Response deadline to |
| `maxResults` | integer (min 1; max 10000) | Maximum opportunities |

## scrape-public-tenders

`khadinakbar/scrape-public-tenders` · ID `ByVZasVU6zOzCqXG5` · build 0.1.3 · required: mode-specific (check live schema).
Search published public procurement notices from EU TED, UK Contracts Finder, and UK Find a Tender. Pass a keyword plus optional CPV, country, and date filters. US federal opportunities belong on sam-gov-scraper.

| Field | Type | Meaning |
| --- | --- | --- |
| `keyword` | string | Keyword |
| `sources` | array (one of ted, uk-contracts-finder, uk-find-a-tender) | Sources |
| `countries` | array | Buyer countries (TED) |
| `cpvCodes` | array | CPV codes |
| `statusFilter` | string (one of open, awarded, all) | Notice status |
| `datePreset` | string (one of last_24_hours, last_7_days, last_30_days, custom) | Date range |
| `publishedFrom` | string | Custom from date |
| `publishedTo` | string | Custom to date |
| `expertQuery` | string | TED expert query (override) |
| `maxResults` | integer (min 1; max 250) | Max results |
| `language` | string | TED language |
