# Advertising and competitors source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## meta-ad-library-scraper

`khadinakbar/meta-ad-library-scraper` · ID `B4RRM07yZQi5eczJG` · build 1.3.4 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search keyword or phrase |
| `searchQueries` | array | Multiple keywords (batch search) |
| `metaAccessToken` | string | Leave empty; VibeLeads never supplies keys **not used** |
| `countries` | array | Countries |
| `adStatus` | string (one of ALL, ACTIVE, INACTIVE) | Ad status |
| `adType` | string (one of ALL, POLITICAL_AND_ISSUE_ADS, HOUSING_ADS, EMPLOYMENT_ADS, CREDIT_ADS) | Ad type |
| `mediaType` | string (one of ALL, IMAGE, VIDEO, MEME, NONE) | Media type |
| `startDate` | string | Start date (from) |
| `endDate` | string | End date (to) |
| `maxResults` | integer (min 1; max 50000) | Max ads to return |
| `sortBy` | string (one of impressions_desc, most_recent) | Sort results by |
| `enrichAds` | boolean | Enrich with auto-analysis **contact stage** |
| `providerFallbackEnabled` | boolean | Restricted access control **not used** |
| `onlyCount` | boolean | Count only (no ad data) |
| `advertiserPageIds` | array | Advertiser Page IDs |
| `startUrls` | array | Ad Library URLs |
| `adId` | string | Single Ad ID |
| `contentLanguages` | array | Content languages |
| `publisherPlatforms` | array | Publisher platforms |
| `searchType` | string (one of KEYWORD_UNORDERED, KEYWORD_EXACT_PHRASE) | Keyword match type |
| `metaAccessTokens` | array | Leave empty; VibeLeads never supplies keys **not used** |
| `proxyUrls` | array | Restricted access control **not used** |

## facebook-ads-library-scraper

`khadinakbar/facebook-ads-library-scraper` · ID `2yvvGyBDQXi41nPrW` · build 1.0.8 · required: mode-specific (check live schema).
Scrape public Meta/Facebook Ad Library ads by keyword, advertiser, or ad ID.

| Field | Type | Meaning |
| --- | --- | --- |
| `mode` | string (one of auto, search, companyAds, adDetails) | Scrape mode |
| `searchTerms` | array | Search terms |
| `companyPageIds` | array | Company page IDs |
| `companyNames` | array | Company names |
| `adIds` | array | Ad IDs |
| `adUrls` | array | Ad URLs |
| `country` | string | Country |
| `status` | string (one of ACTIVE, INACTIVE, ALL) | Ad status |
| `mediaType` | string (one of ALL, IMAGE, VIDEO, MEME, IMAGE_AND_MEME, NONE) | Media type |
| `adType` | string (one of all, political_and_issue_ads) | Ad type |
| `searchType` | string (one of keyword_unordered, keyword_exact_phrase) | Keyword match |
| `sortBy` | string (one of total_impressions, relevancy_monthly_grouped) | Sort by |
| `language` | string | Language |
| `startDate` | string | Start date |
| `endDate` | string | End date |
| `maxResults` | integer (min 1; max 5000) | Max ads |
| `maxPagesPerSearch` | integer (min 1; max 100) | Max pages per target |
| `enrichDetails` | boolean | Fetch ad details **contact stage** |
| `includeRawData` | boolean | Include raw data |
| `requestTimeoutSecs` | integer (min 5; max 120) | Request timeout |

## google-ads-transparency-scraper

`khadinakbar/google-ads-transparency-scraper` · ID `dCA5Hpf4BCQX094ZD` · build 1.5.7 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Advertiser Domain or Name |
| `searchType` | string (one of domain, advertiserName) | Search By |
| `countryCode` | string | Country / Region |
| `adFormat` | string (one of ALL, TEXT, IMAGE, VIDEO) | Ad Format Filter |
| `maxResults` | integer (min 1; max 1000) | Max Ads to Scrape |
| `startUrls` | array | Direct Advertiser URLs (Optional) |
| `enrichDetails` | boolean | Enrich with detail-page fields **contact stage** |

## linkedin-ad-library-search-scraper

`khadinakbar/linkedin-ad-library-search-scraper` · ID `fdwr0hBXBdg5ya6tc` · build 1.1.3 · required: mode-specific (check live schema).
Use only permitted direct/public or licensed API access verified against the actual build. Stop on access denial or rate limits; see the source access gate.

| Field | Type | Meaning |
| --- | --- | --- |
| `advertisers` | array | Advertiser names |
| `keywords` | array | Creative keywords |
| `countries` | array | Countries |
| `startDate` | string | Start date |
| `endDate` | string | End date |
| `maxResults` | integer | Maximum ad records |
| `maxPagesPerSearch` | integer | Maximum pages per search |
| `fetchAdDetails` | boolean | Fetch optional details |
| `responseFormat` | string (one of concise, detailed) | Response format |

## tiktok-ads-library-scraper

`khadinakbar/tiktok-ads-library-scraper` · ID `x5x84HE8Hq7EJ9VmS` · build 1.1.6 · required: mode-specific (check live schema).
Use this Actor to search TikTok's public Ads Library for EEA, Swiss, and U.K. transparency research. It returns paid-ad records and optional public detail data; it does not scrape TikTok profiles, organic posts, Creative

| Field | Type | Meaning |
| --- | --- | --- |
| `libraryUrl` | string | TikTok Ads Library URL |
| `country` | string (32 options) | Ad target country |
| `searchQuery` | string | Advertiser or keyword |
| `searchType` | string (one of keyword, advertiser) | Search interpretation |
| `advertiserBusinessId` | string | Advertiser business ID |
| `dateFrom` | string | First shown from |
| `dateTo` | string | Last shown through |
| `maxResults` | integer (min 1; max 200) | Maximum ads |
| `includeDetails` | boolean | Fetch public ad details **contact stage** |
| `requestTimeoutSecs` | integer (min 20; max 120) | Request timeout seconds |

## pinterest-ads-library-scraper

`khadinakbar/pinterest-ads-library-scraper` · ID `oKsJ4mO6RAVbvcrnz` · build 1.0.3 · required: mode-specific (check live schema).
Search the public Pinterest Ads Repository for a bounded date range and supported market. The repository is an ad-transparency source; it does not access an advertiser's private Pinterest Ads Manager account.

| Field | Type | Meaning |
| --- | --- | --- |
| `country` | string (30 options) | Ad target market |
| `startDate` | string | First repository date |
| `endDate` | string | Last repository date |
| `advertiserName` | string | Advertiser name |
| `category` | string (26 options) | Ad category |
| `gender` | string (one of ALL, FEMALE, MALE, UNSPECIFIED) | Disclosed gender filter |
| `age` | string (one of ALL, AGE_18_24, AGE_25_34, AGE_35_44, AGE_45_49, AGE_50_54, AGE_55_64, AGE_65_PLUS) | Disclosed age filter |
| `maxResults` | integer (min 1; max 24) | Maximum ads |
| `requestTimeoutSecs` | integer (min 20; max 120) | Request timeout seconds |
