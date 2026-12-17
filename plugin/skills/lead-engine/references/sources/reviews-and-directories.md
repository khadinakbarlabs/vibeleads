# Reviews and directories source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## clutch-scraper

`khadinakbar/clutch-scraper` · ID `QHYkMFubWuHnbLnyR` · build 1.2.2 · required: mode-specific (check live schema).
Scrape Clutch.co category and directory listing pages into structured company lead records.

| Field | Type | Meaning |
| --- | --- | --- |
| `categoryUrl` | string | Single Clutch category URL |
| `searchUrls` | array | Multiple Clutch listing URLs |
| `startUrls` | array | Advanced start URLs |
| `location` | string | Clutch geolocation filter |
| `minRating` | number (min 0; max 5) | Minimum star rating |
| `minReviews` | integer (min 0) | Minimum review count |
| `verifiedOnly` | boolean | Verified companies only |
| `excludeSponsored` | boolean | Exclude sponsored listings |
| `serviceKeyword` | string | Service keyword |
| `locationKeyword` | string | Location keyword |
| `maxResults` | integer (min 1; max 5000) | Max companies |
| `maxPages` | integer (min 1; max 500) | Max pages per URL |
| `maxConcurrency` | integer (min 1; max 5) | Max concurrency |

## clutch-listings-scraper

`khadinakbar/clutch-listings-scraper` · ID `qGeA0rcK8hiWhot9T` · build 1.1.3 · required: mode-specific (check live schema).
Choose one or more public Clutch.co agency directory pages, then optionally narrow the returned listing cards with rating, review, service, location, verification, and sponsorship filters.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchUrls` | array | Agency directory URLs |
| `categoryUrl` | string | One agency directory URL |
| `location` | string | Clutch geolocation |
| `maxResults` | integer (min 1; max 5000) | Maximum agencies |
| `maxPages` | integer (min 1; max 100) | Maximum pages per URL |
| `minRating` | number (min 0; max 5) | Minimum agency rating |
| `minReviews` | integer (min 0) | Minimum agency reviews |
| `verifiedOnly` | boolean | Require verified badge |
| `excludeSponsored` | boolean | Remove sponsored agencies |
| `serviceKeyword` | string | Required service keyword |
| `locationKeyword` | string | Required location keyword |
| `maxConcurrency` | integer (min 1; max 5) | Parallel directory requests |

## clutch-reviews-scraper

`khadinakbar/clutch-reviews-scraper` · ID `8z0phzG4wUZAHGn2T` · build 1.1.2 · required: `profileUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `profileUrls` | array | Clutch profile URLs or slugs **contact stage** |
| `maxReviews` | integer (min 1; max 5000) | Max reviews per run |
| `maxConcurrency` | integer (min 1; max 5) | Max concurrency |

## g2-product-reviews-scraper

`khadinakbar/g2-product-reviews-scraper` · ID `FwIxRhXDEbykgdeqc` · build 1.2.2 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | G2 product URLs |
| `searchQuery` | string | Search query |
| `maxReviewsPerProduct` | integer (min 1; max 5000) | Max reviews per product |
| `maxProductsPerSearch` | integer (min 1; max 100) | Max products per search |
| `includeReviews` | boolean | Scrape reviews in search mode |
| `sortReviewsBy` | string (one of newest, helpful) | Sort reviews by |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `debug` | boolean | Debug mode |

## capterra-reviews-scraper

`khadinakbar/capterra-reviews-scraper` · ID `vPxFQ4unR0IzHFm9H` · build 1.1.9 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Capterra product URLs |
| `searchQuery` | string | Search query |
| `maxReviewsPerProduct` | integer (min 1; max 5000) | Max reviews per product |
| `maxProductsPerSearch` | integer (min 1; max 100) | Max products per search |
| `includeReviews` | boolean | Scrape reviews in search mode |
| `sortReviewsBy` | string (one of newest, helpful) | Sort reviews by |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `debug` | boolean | Debug mode |

## trustradius-reviews-scraper

`khadinakbar/trustradius-reviews-scraper` · ID `lFAe0OfsgZUuP83kR` · build 0.1.7 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | TrustRadius product URLs |
| `productSlugs` | array | Product slugs |
| `searchQuery` | string | Search query |
| `maxReviewsPerProduct` | integer (min 1; max 5000) | Max reviews per product |
| `maxProductsPerSearch` | integer (min 1; max 100) | Max products per search |
| `includeReviews` | boolean | Scrape reviews in search mode |
| `includeProductSummary` | boolean | Include product summary row (URL mode) |
| `sortReviewsBy` | string (one of newest, helpful) | Sort reviews by |
| `starRating` | array (one of 1, 2, 3, 4, 5) | Star rating filter (1-5) |
| `companySize` | array (one of small, medium, large) | Company size filter |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `debug` | boolean | Debug mode |

## gartner-peer-insights-scraper

`khadinakbar/gartner-peer-insights-scraper` · ID `bZkCe9FVekifmOMXD` · build 0.1.9 · required: mode-specific (check live schema).
Scrape public Gartner Peer Insights product profiles, ratings, market listings, and review samples. Provide product URLs/slugs and/or market URLs. Use only permitted direct/public or licensed API access verified against 

| Field | Type | Meaning |
| --- | --- | --- |
| `productUrls` | array | Product / reviews URLs |
| `marketUrls` | array | Market category URLs |
| `productSlugs` | array | Product SEO slugs |
| `searchTerms` | array | Product name hints |
| `startUrls` | array | Start URLs (legacy) |
| `maxReviewsPerProduct` | integer (min 1; max 500) | Max reviews per product |
| `maxProducts` | integer (min 1; max 200) | Max products per market |
| `includeProductSummary` | boolean | Include product summary row |
| `includeReviewHighlights` | boolean | Include likes/dislikes highlights |
| `sort` | string (one of helpful, newest) | Review sort (authenticated mode) |
| `sessionCookie` | string | Leave empty; VibeLeads never supplies keys **not used** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## software-reviews-all-in-one-scraper

`khadinakbar/software-reviews-all-in-one-scraper` · ID `Z0dljKpv1KUYcpL5C` · build 1.0.32 · required: mode-specific (check live schema).
Scrape B2B software reviews across G2, Capterra, TrustRadius, SoftwareAdvice, GetApp. Provide startUrls (paste any product/reviews URL — platform auto-detected) OR searchQuery (find products across platforms by name).

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Product/reviews URLs |
| `searchQuery` | string | Product name to search |
| `platforms` | array (one of g2, capterra, trustradius, softwareadvice, getapp) | Platforms to search |
| `maxReviewsPerProduct` | integer (min 1; max 5000) | Max reviews per product |
| `maxProductsPerSearch` | integer (min 1; max 100) | Max products per search query |
| `includeReviews` | boolean | Scrape reviews |
| `sortReviewsBy` | string (one of newest, helpful) | Sort reviews by |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `debug` | boolean | Debug dump (developer only) |

## trustpilot-company-scraper

`khadinakbar/trustpilot-company-scraper` · ID `dwzGa9UOUzw2nggC4` · build 1.0.4 · required: `queries`.

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Company targets |
| `mode` | string (one of auto, profile, search, category) | Mode |
| `country` | string | Country (for search & category) |
| `maxResultsPerQuery` | integer (min 1; max 1000) | Max results per query |
| `proxyConfiguration` | object | Restricted access control **not used** |

## trustpilot-reviews-scraper

`khadinakbar/trustpilot-reviews-scraper` · ID `AdXgrEqrRSjvp9q6u` · build 1.0.22 · required: mode-specific (check live schema).
Extract Trustpilot reviews for any company. Enter domains (e.g. apple.com), full Trustpilot URLs, or company names.

| Field | Type | Meaning |
| --- | --- | --- |
| `companyIdentifiers` | array | Companies to Scrape |
| `maxReviewsPerCompany` | integer (min 0) | Max Reviews Per Company |
| `filterStars` | array (one of 1, 2, 3, 4, 5) | Filter by Star Rating |
| `filterLanguage` | string | Filter by Language |
| `filterDateRange` | string (one of , last30days, last3months, last6months, last12months) | Filter by Date Range |
| `sortBy` | string (one of recency, relevance) | Sort Reviews By |
| `onlyVerified` | boolean | Verified Reviews Only |
| `onlyWithReplies` | boolean | Reviews With Company Reply Only |
| `includeCompanyInfo` | boolean | Include Company Profile Data |

## google-maps-reviews-scraper

`khadinakbar/google-maps-reviews-scraper` · ID `AktHAcFexdMKzxCux` · build 0.4.10 · required: mode-specific (check live schema).
Extract reviews from any Google Maps place. Provide Google Maps URLs, Place IDs, CIDs, or a business name plus location. Use this tool for reputation monitoring, sentiment analysis, and competitive review research. Do NO

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | 🔗 Google Maps URLs |
| `placeIds` | array | 🗂 Place IDs |
| `dataIds` | array | Google Maps data IDs / CIDs |
| `searchQuery` | string | 🔍 Search Query (alternative to URLs) |
| `location` | string | 📍 Location (with searchQuery) |
| `maxReviews` | integer (min 1; max 5000) | ⭐ Max reviews per place |
| `reviewsSort` | string (one of newest, mostRelevant, highestRanking, lowestRanking) | 📅 Sort reviews by |
| `reviewSearchQuery` | string | Review keyword filter |
| `language` | string (25 options) | 🌍 Language |
| `countryCode` | string | Country hint |
| `includePersonalData` | boolean | 🔒 Include reviewer personal data (GDPR) **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## yelp-reviews-scraper

`khadinakbar/yelp-reviews-scraper` · ID `vpR3p6zMAMTvOtBZp` · build 0.1.28 · required: mode-specific (check live schema).
Scrape business reviews from Yelp. Provide one or more business URLs or slugs.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Yelp business URLs |
| `businessSlugs` | array | Yelp business slugs (alternative input) |
| `maxReviewsPerBusiness` | integer (min 1; max 5000) | Max reviews per business |
| `sortBy` | string (one of relevance_desc, date_desc, date_asc, rating_asc, rating_desc, elites_desc) | Sort reviews by |
| `language` | string (15 options) | Review language filter |
| `dateFrom` | string | Date from (YYYY-MM-DD) |
| `dateTo` | string | Date to (YYYY-MM-DD) |
| `includeBusinessSummary` | boolean | Push a business summary record |
| `proxyConfiguration` | object | Restricted access control **not used** |

## glassdoor-reviews-scraper

`khadinakbar/glassdoor-reviews-scraper` · ID `3X4kIn91FXgsrRiKw` · build 1.1.2 · required: mode-specific (check live schema).
Scrape public Glassdoor company review pages into structured employee review rows.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Glassdoor Review URLs |
| `companyNames` | array | Company Names |
| `maxReviewsPerCompany` | integer (min 1; max 1000) | Max Reviews Per Company |
| `maxResults` | integer (min 1; max 5000) | Max Total Reviews |
| `sortBy` | string (one of recent, popular, default) | Review Sort Order |
| `includeSubRatings` | boolean | Include Sub-Ratings |
| `includeEmployerResponses` | boolean | Include Employer Responses |
| `responseFormat` | string (one of detailed, concise) | Response Format |
| `debug` | boolean | Save Debug Snapshots |
| `proxyConfiguration` | object | Restricted access control **not used** |
