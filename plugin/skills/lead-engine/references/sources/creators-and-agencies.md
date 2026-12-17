# Creators and agencies source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## instagram-niche-influencer-finder

`khadinakbar/instagram-niche-influencer-finder` · ID `LHCEKswaihgmShn5p` · build 1.0.6 · required: `topics`.

| Field | Type | Meaning |
| --- | --- | --- |
| `topics` | array | Niche topics |
| `maxInfluencers` | integer (min 1; max 500) | Maximum influencers |
| `minFollowers` | integer (min 0) | Minimum followers |
| `maxFollowers` | integer (min 1) | Maximum followers |
| `minEngagementRatePct` | number (min 0; max 100) | Minimum engagement rate (percent) |
| `requireEmail` | boolean | Only influencers with a public email **contact stage** |
| `requireVerified` | boolean | Only verified influencers |
| `sortBy` | string (one of engagement-rate, followers, niche-score) | Rank shortlist by |
| `postsPerInfluencer` | integer (min 6; max 24) | Recent posts analyzed per influencer |
| `maxSearchPagesPerTopic` | integer (min 1; max 10) | Maximum search pages per topic |
| `outputMode` | string (one of full, compact) | Output mode |

## instagram-user-search-scraper

`khadinakbar/instagram-user-search-scraper` · ID `oUoYvWUxieBb8HVE1` · build 1.1.4 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search keywords |
| `maxResultsPerQuery` | integer (min 1; max 100) | Maximum results per keyword |
| `maxResults` | integer (min 1; max 1000) | Maximum total results |
| `minimumFollowers` | integer (min 0) | Minimum followers |
| `maximumFollowers` | integer (min 0) | Maximum followers |
| `verifiedOnly` | boolean | Verified accounts only |
| `accountType` | string (one of any, personal, business, professional) | Account type |
| `includePrivateProfiles` | boolean | Include private profiles **contact stage** |
| `parseContacts` | boolean | Parse email and phone from bios **contact stage** |

## instagram-profile-stats-scraper

`khadinakbar/instagram-profile-stats-scraper` · ID `N3rc0uhS4SJcNE9fb` · build 0.0.3 · required: `usernames`.

| Field | Type | Meaning |
| --- | --- | --- |
| `usernames` | array | Instagram usernames or profile URLs |
| `deduplicate` | boolean | Deduplicate usernames |
| `maxItems` | integer (min 1) | Max input items |
| `maxRequestRetries` | integer (min 0; max 10) | Max request retries |
| `requestTimeoutSecs` | integer (min 10; max 120) | Request timeout (seconds) |

## instagram-contact-scraper

`khadinakbar/instagram-contact-scraper` · ID `TtmjIptjSXepkD0fP` · build 0.1.6 · required: `usernames`.

| Field | Type | Meaning |
| --- | --- | --- |
| `usernames` | array | Instagram usernames or profile URLs |
| `onlyWithContact` | boolean | Only save profiles with contact info **contact stage** |
| `maxItems` | integer (min 1) | Max profiles to process |

## tiktok-user-search-scraper

`khadinakbar/tiktok-user-search-scraper` · ID `HrqooIYLDycsbyGEP` · build 0.1.4 · required: `searchQueries`.
Search TikTok users and creators by public keyword search. Returns normalized creator profile rows.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search Queries |
| `maxProfilesPerQuery` | integer (min 1; max 10000) | Max Profiles Per Query **contact stage** |
| `maxPagesPerQuery` | integer (min 1; max 500) | Max Pages Per Query |
| `maxTotalProfiles` | integer (min 1; max 50000) | Max Total Profiles **contact stage** |
| `minFollowerCount` | integer (min 0) | Minimum Follower Count |
| `verifiedOnly` | boolean | Verified Only |
| `excludePrivateAccounts` | boolean | Exclude Private Accounts |
| `trim` | boolean | Trim Provider Response |
| `includeRawData` | boolean | Include raw response Data |

## tiktok-shop-creators-scraper

`khadinakbar/tiktok-shop-creators-scraper` · ID `HN6feG9AqX0gYuhy2` · build 0.1.4 · required: `searchQueries`.
Find public TikTok creators by keyword and verify whether they expose TikTok Shop showcase products.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search Queries |
| `maxProfilesPerQuery` | integer (min 1; max 10000) | Max Profiles Per Query **contact stage** |
| `maxPagesPerQuery` | integer (min 1; max 500) | Max Pages Per Query |
| `maxProfilesScanned` | integer (min 1; max 50000) | Max Profiles Scanned **contact stage** |
| `maxTotalCreators` | integer (min 1; max 50000) | Max Total Creators |
| `requireShowcaseProducts` | boolean | Require Showcase Products |
| `minFollowerCount` | integer (min 0) | Minimum Follower Count |
| `verifiedOnly` | boolean | Verified Only |
| `excludePrivateAccounts` | boolean | Exclude Private Accounts |
| `maxShowcaseProductsPerCreator` | integer (min 1; max 50) | Max Showcase Products Per Creator |
| `maxShowcasePagesPerCreator` | integer (min 1; max 5) | Max Showcase Pages Per Creator |
| `showcaseRegion` | string (16 options) | Showcase Region |
| `trim` | boolean | Trim Provider Response |
| `includeRawData` | boolean | Include raw response Data |

## youtube-channel-search-scraper

`khadinakbar/youtube-channel-search-scraper` · ID `vlAeQZCl9NzbiAwAU` · build 0.1.3 · required: `searchQueries`.
Search public YouTube channels by free-text keyword. Returns channel cards (name, handle, subscribers, video count, verified). Optional About-page enrich. Not a mixed video SERP and not a known-URL channel scrape.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search queries |
| `searchUrls` | array | YouTube results URLs |
| `maxResultsPerQuery` | integer (min 1; max 200) | Max channels per query |
| `maxResultsTotal` | integer (min 1; max 500) | Max channels per run |
| `minSubscribers` | integer (min 0; max 1000000000) | Minimum subscribers |
| `maxSubscribers` | integer (min 0; max 1000000000) | Maximum subscribers |
| `verifiedOnly` | boolean | Verified channels only |
| `country` | string | Country (gl) |
| `language` | string | Language (hl) |
| `enrichProfiles` | boolean | Enrich channel profiles **contact stage** |
| `fallbackMode` | string (one of auto, never, always) | Restricted access control **not used** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## youtube-channel-scraper

`khadinakbar/youtube-channel-scraper` · ID `BGuQRhPiGRWOZzqyr` · build 0.1.9 · required: `channelUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `channelUrls` | array | Channel URLs or handles |
| `maxVideosPerChannel` | integer (min 0; max 100) | Max videos per channel |
| `includeShorts` | boolean | Include Shorts |
| `maxShortsPerChannel` | integer (min 0; max 50) | Max Shorts per channel |
| `sortVideosBy` | string (one of latest, popular) | Video sort |
| `providerMode` | string (one of auto, direct, providerOnly) | Provider mode |
| `country` | string | Country |
| `language` | string | Language |

## youtube-channel-email-extractor

`khadinakbar/youtube-channel-email-extractor` · ID `IRx3DJZeQdk6DhAtn` · build 1.2.4 · required: mode-specific (check live schema).
Discover YouTube channels by URL or niche and return public contact records (emails, phones, websites, socials). Prefer the default public scrape. Use only permitted direct/public or licensed API access verified against 

| Field | Type | Meaning |
| --- | --- | --- |
| `channelUrls` | array | YouTube channel URLs |
| `searchQueries` | array | Search by niche or keyword (auto-discover channels) |
| `maxResults` | integer (min 1; max 10000) | Maximum channels to scrape |
| `scrapeWebsite` | boolean | Read public website contacts **contact stage** |
| `followLinkAggregators` | boolean | Follow Linktree, Beacons, Bio.link pages **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `unlockBusinessInquiryEmail` | boolean | Restricted access control **not used** |
| `youtubeSessionCookies` | string | Leave empty; VibeLeads never supplies keys **not used** |
| `maxInquiryUnlocksPerRun` | integer (min 1; max 50) | Restricted access control **not used** |

## social-media-influencer-scraper

`khadinakbar/social-media-influencer-scraper` · ID `qN3wwWqgKBCBEty0P` · build 0.6.3 · required: mode-specific (check live schema).
Use this actor to discover or enrich public influencer profiles across Instagram, TikTok, and YouTube. Use only permitted direct/public or licensed API access verified against the actual build. Stop on access denial or r

| Field | Type | Meaning |
| --- | --- | --- |
| `platforms` | array (one of instagram, tiktok, youtube) | Platforms |
| `searchQueries` | array | Creator search queries |
| `profileUrls` | array | Known profile URLs or handles **contact stage** |
| `maxProfilesPerQuery` | integer (min 1; max 50) | Max profiles per query and platform **contact stage** |
| `maxTotalProfiles` | integer (min 1; max 500) | Max profiles for the whole run **contact stage** |
| `minFollowerCount` | integer (min 0; max 2147483647) | Minimum audience size |
| `verifiedOnly` | boolean | Verified profiles only |
| `excludePrivateAccounts` | boolean | Exclude private accounts |
| `countryCode` | string | YouTube search country |
| `includeRawData` | boolean | Include provider raw data |
