# Local businesses source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## google-maps-leads-scraper

`khadinakbar/google-maps-leads-scraper` · ID `9XVfT1vIqqL4fiS4q` · build 1.8.3 · required: mode-specific (check live schema).
Find local business prospects from Google Maps, enrich public contact details from their websites, and return qualified CRM-ready leads.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Business category or keyword |
| `location` | string | Location |
| `startUrls` | array | Google Maps URLs (optional) |
| `maxResults` | integer (min 1; max 5000) | Maximum qualified leads |
| `enrichEmails` | boolean | Find public emails and social profiles **contact stage** |
| `requireEmail` | boolean | Return only leads with a public email **contact stage** |
| `requireWebsite` | boolean | Return only leads with a website |
| `minLeadScore` | integer (min 0; max 100) | Minimum lead score |
| `maxReviews` | integer (min 0; max 100) | Reviews per business |
| `language` | string (15 options) | Google Maps result language |
| `minRating` | number (min 0; max 5) | Minimum Google rating |

## google-maps-extractor

`khadinakbar/google-maps-extractor` · ID `c77y9zjyEMnlRbaZH` · build 1.0.5 · required: mode-specific (check live schema).
Extract structured Google Maps place data from a keyword plus location, or from direct Google Maps search and place URLs. Built for sales research, local SEO, market mapping, and AI-agent workflows.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search query |
| `location` | string | Location |
| `startUrls` | array | Google Maps URLs |
| `maxResults` | integer (min 1; max 2000) | Max places |
| `minRating` | number (min 0; max 5) | Minimum rating |
| `skipClosedPlaces` | boolean | Skip permanently closed places |
| `includeWebsiteContacts` | boolean | Scan business websites for contact links **contact stage** |
| `language` | string (15 options) | Language |
| `countryCode` | string | Proxy country |

## google-maps-email-extractor

`khadinakbar/google-maps-email-extractor` · ID `Kl05x3ga1ptGJ8IX8` · build 1.1.14 · required: mode-specific (check live schema).
Enter a business keyword and city to extract verified email addresses from Google Maps. Email enrichment is ON by default — each business website is checked for a public email. Optionally filter out places without email 

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | 🔍 Search keyword |
| `location` | string | 📍 City / region |
| `maxResults` | integer (min 1; max 2000) | 💯 Max businesses to extract |
| `skipWithoutEmail` | boolean | 📧 Only return businesses with an email **contact stage** |
| `minRating` | number (min 0; max 5) | ⭐ Minimum Google rating |
| `skipClosedPlaces` | boolean | ⏩ Skip permanently closed businesses |
| `language` | string (15 options) | 🌍 Language |
| `startUrls` | array | 🔗 Google Maps URLs (optional — alternative to keyword search) |

## yelp-scraper-all-in-one

`khadinakbar/yelp-scraper-all-in-one` · ID `LqTt06VgB01NP5ZOa` · build 1.9.7 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search Query |
| `location` | string | Location |
| `startUrls` | array | Start URLs |
| `maxResults` | integer (min 1; max 1000) | Max Results |
| `includeReviews` | boolean | Include Reviews |
| `maxReviewsPerBusiness` | integer (min 1; max 20) | Max Reviews Per Business |
| `proxyType` | string (one of datacenter, residential, none) | Restricted access control **not used** |

## yellow-pages-us-scraper

`khadinakbar/yellow-pages-us-scraper` · ID `LKAk6HaLHNFVSk6eo` · build 0.1.12 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchTerms` | string | Search terms |
| `location` | string | Location |
| `startUrls` | array | Start URLs (optional) |
| `maxResults` | integer (min 1; max 5000) | Max results |
| `maxPagesPerSearch` | integer (min 1; max 40) | Max pages per search |
| `enrichDetails` | boolean | Enrich with detail pages **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## yellow-pages-uae-scraper

`khadinakbar/yellow-pages-uae-scraper` · ID `ZhcyPyawv0MsNJmht` · build 0.1.5 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `categories` | array | Categories |
| `city` | string (10 options) | Emirate / City filter |
| `startUrls` | array | Start URLs |
| `maxResults` | integer (min 1) | Max results |
| `enrichDetails` | boolean | Enrich from detail pages **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## apple-maps-business-scraper

`khadinakbar/apple-maps-business-scraper` · ID `cvmZbYW6v9NUYbzsz` · build 0.1.7 · required: mode-specific (check live schema).
Scrape public Apple Maps businesses by keyword and location, Apple Maps URLs, or place links. Returns name, phone, website, address, and coordinates from MapKit search. Optional website email enrich. Charged $0.004 per p

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search query |
| `searchQueries` | array | Search queries |
| `location` | string | Location |
| `latitude` | number | Latitude |
| `longitude` | number | Longitude |
| `placeUrls` | array | Apple Maps place URLs |
| `searchUrls` | array | Apple Maps search URLs |
| `maxResults` | integer (min 1; max 500) | Max results |
| `enrichEmails` | boolean | Enrich emails from websites **contact stage** |
| `requireWebsite` | boolean | Require website |
| `requirePhone` | boolean | Require phone **contact stage** |
| `adaptiveGrid` | boolean | Adaptive grid search |
| `language` | string | Language |
| `countryCode` | string | Country code |
| `proxyConfiguration` | object | Restricted access control **not used** |

## yandex-maps-scraper

`khadinakbar/yandex-maps-scraper` · ID `nvSVDwQpjExZEGdUn` · build 0.1.12 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search query |
| `category` | string | Category / business type |
| `city` | string | City / location |
| `startUrls` | array | Start URLs |
| `maxPlaces` | integer (min 1; max 1000) | Max places |
| `includeReviews` | boolean | Include reviews |
| `maxReviewsPerPlace` | integer (min 0; max 200) | Max reviews per place |
| `language` | string (one of ru_RU, en_US, tr_TR) | Language / region |
| `proxyConfiguration` | object | Restricted access control **not used** |

## naver-map-scraper

`khadinakbar/naver-map-scraper` · ID `fAkwN2B29fxeiIf7I` · build 0.1.23 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search queries |
| `placeType` | string (one of restaurant, beauty) | Place type / category route |
| `location` | string | Location (for Category + Location mode) |
| `category` | string | Category keyword (optional, pairs with Location) |
| `startUrls` | array | Place URLs or IDs |
| `enrichDetails` | boolean | Enrich with menus & details **contact stage** |
| `maxPlaces` | integer (min 1; max 2000) | Max places |
| `proxyConfiguration` | object | Restricted access control **not used** |

## gelbe-seiten-scraper

`khadinakbar/gelbe-seiten-scraper` · ID `Mm0GVaQ4tzorXYpIO` · build 1.0.5 · required: mode-specific (check live schema).
Extract public German business listings from Gelbe Seiten by business type and location, or from existing Gelbe Seiten search and business URLs.

| Field | Type | Meaning |
| --- | --- | --- |
| `searches` | array | Business searches |
| `startUrls` | array | Gelbe Seiten URLs |
| `maxResults` | integer (min 1; max 500) | Maximum businesses |
| `enrichDetails` | boolean | Enrich business details **contact stage** |

## bbb-scraper

`khadinakbar/bbb-scraper` · ID `Ieo7Fq8mBluwRqGGA` · build 0.1.6 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchKeyword` | string | Search keyword |
| `location` | string | Location (City, State) |
| `country` | string (one of US, CA) | Country |
| `startUrls` | array | BBB profile URLs |
| `maxResults` | integer (min 1; max 5000) | Max results |
| `enrichDetails` | boolean | Enrich with profile details **contact stage** |
| `minRating` | string (one of Any, A+, A, B, C, D, F) | Minimum BBB rating |
| `accreditedOnly` | boolean | BBB-accredited businesses only |
| `storeRawSample` | boolean | Store raw page sample (debug) |
| `proxyConfiguration` | object | Restricted access control **not used** |

## houzz-scraper

`khadinakbar/houzz-scraper` · ID `iEvCUyjKXa3tCUGe2` · build 0.1.15 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `category` | string | Professional category |
| `location` | string | Location |
| `startUrls` | array | Start URLs (advanced) |
| `enrichDetails` | boolean | Enrich from profile pages **contact stage** |
| `maxResults` | integer (min 1; max 2000) | Max results |
| `proxyCountry` | string | Restricted access control **not used** |
| `maxRequestRetries` | integer (min 1; max 15) | Max request retries |

## checkatrade-scraper

`khadinakbar/checkatrade-scraper` · ID `NDA7wKRcFeIfwfdjz` · build 1.4.2 · required: mode-specific (check live schema).
Find public Checkatrade tradesperson profiles by trade and UK location, or scrape copied Checkatrade search and profile URLs. Returns one validated business record per profile.

| Field | Type | Meaning |
| --- | --- | --- |
| `trade` | string | Trade or service |
| `location` | string | UK location or postcode |
| `searchUrls` | array | Checkatrade search URLs |
| `directUrls` | array | Checkatrade profile URLs |
| `maxResults` | integer (min 1; max 1000) | Maximum profiles |
| `scrapeDetails` | boolean | Scrape profile details **contact stage** |
| `extractReviews` | boolean | Include recent reviews |
| `requirePhone` | boolean | Only profiles with phone numbers **contact stage** |
| `minRating` | number (min 0; max 10) | Minimum rating |
| `minReviews` | integer (min 0; max 100000) | Minimum review count |
| `proxyConfiguration` | object | Restricted access control **not used** |

## angi-home-services-scraper

`khadinakbar/angi-home-services-scraper` · ID `Q8bDbhf70u3tFVEkz` · build 0.1.6 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `category` | string | Service category slug |
| `city` | string | City slug or name |
| `state` | string | US state code |
| `zipCodes` | array | ZIP codes |
| `startUrls` | array | Angi listing or profile URLs |
| `maxResults` | integer (min 1; max 2000) | Max providers |
| `enrichDetails` | boolean | Enrich profile details **contact stage** |
| `includeReviews` | boolean | Include review previews |
| `maxReviewsPerProvider` | integer (min 0; max 25) | Max reviews per provider |
| `minRating` | number (min 0; max 5) | Minimum star rating |
| `requirePhone` | boolean | Require public phone **contact stage** |
| `maxPagesPerListing` | integer (min 1; max 50) | Max listing pages |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `storeRawSample` | boolean | Store raw page sample (debug) |

## google-local-services-ads-scraper

`khadinakbar/google-local-services-ads-scraper` · ID `x5gKZkXwagh1WR6sK` · build 1.7.6 · required: `queries`, `locationName`, `dataCid`.
Get the public Google Local Services advertiser list for supported service categories in a United States city or district. VibeLeads scope: qualify companies first. Optional contact extraction stays disabled in discovery

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Local Services categories |
| `locationName` | string | City or district label |
| `dataCid` | string | Google city or district CID |
| `maxResults` | integer (min 1; max 20) | Maximum advertisers per category |
| `languageCode` | string | Google interface language |
| `countryCode` | string (one of us) | Country |
| `jobType` | string | Optional job type |

## google-local-pack-api

`khadinakbar/google-local-pack-api` · ID `YpwdWR0SnyI3jTWx6` · build 0.2.3 · required: `queries`, `locations`.

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Google search queries |
| `locations` | array | Search locations |
| `languageCode` | string | Search language |
| `device` | string (one of desktop, mobile) | Device |
| `seDomain` | string | Google domain |
| `maxLocalPackResults` | integer (min 1; max 20) | Maximum local-pack businesses per snapshot |

## 2gis-places-scraper

ID `s12YodiOzxwNenTJ6`. Live metadata/schema unavailable at inspection. Treat as a coverage gap until a fresh read verifies it; do not run from assumptions.
