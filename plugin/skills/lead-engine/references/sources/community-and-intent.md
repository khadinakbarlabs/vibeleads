# Community and intent source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## reddit-search-scraper

`khadinakbar/reddit-search-scraper` · ID `j1gQL2JlzmGKxrPzJ` · build 1.0.5 · required: `searchQuery`.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search query |
| `withinSubreddit` | string | Limit search to subreddit |
| `maxResults` | integer (min 1; max 10000) | Maximum search results |
| `sortBy` | string (one of relevance, new, top, comments) | Sort search results by |
| `timeFilter` | string (one of day, week, month, year, all) | Time filter |
| `postDateLimit` | string | Ignore posts older than date |
| `includeNsfw` | boolean | Include NSFW results |

## reddit-posts-search-scraper

`khadinakbar/reddit-posts-search-scraper` · ID `hvkaKLQvHrNYLqmgZ` · build 0.1.6 · required: `queries`.
Search Reddit posts globally or inside selected subreddits. Perfect for SEO, social listening, AI agents, MCP workflows, trend research, and market research.

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Search queries |
| `subreddits` | array | Limit to subreddits (optional) |
| `sort` | string (one of relevance, new, top, comments, hot) | Search sort |
| `timeRange` | string (one of hour, day, week, month, year, all) | Time range |
| `maxPosts` | integer (min 1; max 200000) | Max posts |
| `includeTopComments` | boolean | Include top comment previews |
| `maxTopCommentsPerPost` | integer (min 1; max 100) | Max top comments per post |
| `postDateLimit` | string | Ignore posts older than |
| `includeNsfw` | boolean | Include NSFW posts |
| `proxy` | object | Restricted access control **not used** |
| `redditClientId` | string | Reddit client ID (optional) |
| `redditClientSecret` | string | Leave empty; VibeLeads never supplies keys **not used** |

## reddit-comments-search-scraper

`khadinakbar/reddit-comments-search-scraper` · ID `LBOeAB0frqbihEMl0` · build 1.0.5 · required: mode-specific (check live schema).
Search public Reddit comments by keyword and return clean, one-row-per-comment data. Use this for social listening, product research, and discussion discovery. It does not fetch full threads, posts, profiles, private com

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Comment search queries |
| `subreddit` | string | Limit to a subreddit |
| `maxComments` | integer (min 1; max 1000) | Maximum comments |
| `sort` | string (one of relevance, new, top, comments) | Comment result order |
| `time` | string (one of hour, day, week, month, year, all) | Search time range |
| `includeNsfw` | boolean | Include NSFW comments |
| `responseFormat` | string (one of concise, detailed) | Response detail |

## reddit-subreddit-search-scraper

`khadinakbar/reddit-subreddit-search-scraper` · ID `dp0G62SqSsVlv77HJ` · build 1.2.4 · required: mode-specific (check live schema).
Search public Reddit communities by keyword and return compact, structured subreddit metadata. Use this for community research, audience discovery, and AI-agent workflow routing. It does not scrape Reddit posts, comments

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Subreddit search queries |
| `maxSubreddits` | integer (min 1; max 100) | Maximum subreddits |
| `minSubscribers` | integer (min 0; max 1000000000) | Minimum subscriber count |
| `sort` | string (one of relevance, subscribers, activity, newest) | Result order |
| `includeNsfw` | boolean | Include NSFW communities |
| `responseFormat` | string (one of concise, detailed) | Response detail |

## linkedin-post-search-scraper

`khadinakbar/linkedin-post-search-scraper` · ID `yMNWUCINasvKFmMED` · build 1.0.11 · required: `query`.

| Field | Type | Meaning |
| --- | --- | --- |
| `query` | string | Search query |
| `datePosted` | string (one of any, last-hour, last-day, last-week, last-month, last-year) | Date posted |
| `maxResults` | integer (min 1; max 500) | Maximum posts |
| `maxProviderPages` | integer (min 1; max 60) | Maximum provider pages |
| `startCursor` | string | Start cursor |
| `includeComments` | boolean | Include public comments |
| `outputMode` | string (one of full, compact) | Output mode |

## linkedin-company-posts-scraper

`khadinakbar/linkedin-company-posts-scraper` · ID `pcdyX7pdaieYWnLm3` · build 0.1.10 · required: `companyUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `companyUrls` | array | LinkedIn company URLs |
| `maxPosts` | integer (min 1; max 1000) | Maximum posts |
| `startPage` | integer (min 1; max 7) | Start page |
| `maxPagesPerCompany` | integer (min 1; max 7) | Max pages per company |
| `includeCompanyProfile` | boolean | Include company profile **contact stage** |
| `enrichPosts` | boolean | Enrich post details **contact stage** |
| `includeRawData` | boolean | Include raw response data |

## linkedin-post-comments-engagements-scraper

`khadinakbar/linkedin-post-comments-engagements-scraper` · ID `0tcbv4SIYhcPCFteQ` · build 0.1.5 · required: `postUrls`.
Scrape known public LinkedIn post URLs for post-level engagement metrics and visible comments. Use only permitted direct/public or licensed API access verified against the actual build. Stop on access denial or rate limi

| Field | Type | Meaning |
| --- | --- | --- |
| `postUrls` | array | LinkedIn post URLs |
| `maxPosts` | integer (min 1; max 500) | Max posts |
| `maxCommentsPerPost` | integer (min 0; max 1000) | Max comments per post |
| `outputMode` | string (one of both, comments, posts) | Output mode |
| `dedupeComments` | boolean | Dedupe comments |
| `includeRawData` | boolean | Include raw response data |
| `maxConcurrency` | integer (min 1; max 5) | Max concurrency |

## x-twitter-search-scraper

`khadinakbar/x-twitter-search-scraper` · ID `6xhgv9qnX0z36Btrv` · build 1.1.4 · required: `queries`.

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Search queries |
| `searchType` | string (one of Top, Latest, People, Photos, Media) | Search type |
| `maxResults` | integer (min 1; max 5000) | Maximum results |
| `maxPagesPerQuery` | integer (min 1; max 100) | Maximum pages per query |
| `startCursor` | string | Start cursor |
| `includeRaw` | boolean | Include raw provider payload |
| `dedupeResults` | boolean | Dedupe results |

## x-twitter-replies-scraper

`khadinakbar/x-twitter-replies-scraper` · ID `HcEzBhLB9Aqdhbz5b` · build 1.0.7 · required: `tweetUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `tweetUrls` | array | Tweet URLs or IDs |
| `rankingMode` | string (one of Relevance, Recency, Likes) | Reply ranking mode |
| `maxReplies` | integer (min 1; max 5000) | Maximum replies |
| `maxPagesPerTweet` | integer (min 1; max 100) | Maximum pages per tweet |
| `startCursor` | string | Start cursor |
| `includeRaw` | boolean | Include raw response payload |
| `dedupeReplies` | boolean | Dedupe replies |

## search-bluesky-posts

`khadinakbar/search-bluesky-posts` · ID `ZuuohTEzrMJbFL7VF` · build 1.0.8 · required: `searchQuery`.
Search public Bluesky posts through Bluesky's public AppView API. One run executes one focused query with optional server-side filters and a hard result cap.

| Field | Type | Meaning |
| --- | --- | --- |
| `useUnblockerFallback` | boolean | Restricted access control **not used** |
| `searchQuery` | string | Post search query |
| `sort` | string (one of latest, top) | Result order |
| `maxResults` | integer (min 1; max 100) | Maximum posts |
| `since` | string | Posts since |
| `until` | string | Posts until |
| `lang` | string | Post language |
| `author` | string | Author handle or DID **contact stage** |
| `mentions` | string | Mentioned account |
| `domain` | string | Linked domain |
| `url` | string | Linked URL |
| `tags` | array | Hashtags |
| `includeReplies` | boolean | Include replies |

## threads-search-scraper

`khadinakbar/threads-search-scraper` · ID `RWcwKI3Xw3RPfS9bv` · build 0.2.4 · required: `queries`.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchType` | string (one of posts, users) | Search type |
| `queries` | array | Search queries |
| `maxResults` | integer (min 1) | Max results (total) |
| `maxResultsPerQuery` | integer (min 1; max 100) | Max results per query |
| `startDate` | string | Start date (posts only) |
| `endDate` | string | End date (posts only) |

## quora-scraper

`khadinakbar/quora-scraper` · ID `sBeeNXEwCMea3jePc` · build 0.1.16 · required: mode-specific (check live schema).
Scrape Quora questions, answers, and profiles. Paste Quora URLs — question, profile, space, or topic. The Actor auto-detects each URL's type and returns flat, structured records.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Quora URLs |
| `maxItemsPerTarget` | integer (min 1; max 1000) | Max records per target |
| `maxConcurrency` | integer (min 1; max 10) | Max concurrent browsers |
| `proxyConfiguration` | object | Restricted access control **not used** |

## github-deep-scraper

`khadinakbar/github-deep-scraper` · ID `VJF7QtGTpSkiFyPli` · build 0.1.16 · required: `mode`.

| Field | Type | Meaning |
| --- | --- | --- |
| `mode` | string (11 options) | Scraping mode |
| `repo` | string | Repository (owner/name) |
| `query` | string | Search query |
| `user` | string | User or organization login |
| `language` | string | Programming language filter |
| `timeframe` | string (one of daily, weekly, monthly) | Trending timeframe |
| `state` | string (one of open, closed, all) | Issue / PR state |
| `since` | string | Since (ISO 8601 date) |
| `maxResults` | integer (min 1; max 1000) | Maximum results |
| `includeComments` | boolean | Include comments (issues/PRs) |
| `includeReviews` | boolean | Include reviews (PRs) |
| `includeFiles` | boolean | Include file diffs (commits) |

## facebook-groups-search-scraper

`khadinakbar/facebook-groups-search-scraper` · ID `9nSWzeI0pi1GzrycY` · build 1.1.2 · required: `searchQueries`.
Use this when you need to discover Google-indexed Facebook groups from one or more keywords. This actor returns search-discovered group records; it does not access private content or scrape posts/comments.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Facebook group search queries |
| `maxResultsPerQuery` | integer (min 1; max 100) | Maximum groups per query |
| `countryCode` | string | Search country code |
| `includeRawData` | boolean | Include raw search response |

## facebook-group-posts-scraper

`khadinakbar/facebook-group-posts-scraper` · ID `hfPwOw0vcVcuYhJVB` · build 1.1.3 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `groupUrls` | array | Facebook group URLs |
| `groupIds` | array | Facebook group IDs |
| `maxPosts` | integer (min 1; max 3000) | Maximum posts |
| `maxPagesPerGroup` | integer (min 1; max 200) | Max provider pages per group |
| `startCursor` | string | Start cursor |
| `sortBy` | string (one of RECENT_ACTIVITY, TOP_POSTS, CHRONOLOGICAL, CHRONOLOGICAL_LISTINGS) | Sort by |
| `dataSource` | string (one of auto, provider, browser) | Data source |
| `useBrowserFallback` | boolean | Restricted access control **not used** |
| `maxBrowserScrolls` | integer (min 0; max 50) | Max browser scrolls |
| `facebookCookies` | string | Leave empty; VibeLeads never supplies keys **not used** |
| `proxy` | object | Restricted access control **not used** |
| `includeRawData` | boolean | Include raw response data |

## skool-community-scraper

`khadinakbar/skool-community-scraper` · ID `DyVrOeKLG39Fy3vNd` · build 0.1.10 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `communityUrls` | array | Community URLs or slugs |
| `searchQueries` | array | Discovery search keywords |
| `enrichDetails` | boolean | Enrich discovery results with full details **contact stage** |
| `maxItems` | integer (min 1; max 100000) | Max communities |
| `maxPagesPerQuery` | integer (min 1; max 34) | Max Discovery pages per keyword |
| `proxyConfiguration` | object | Restricted access control **not used** |

## google-forums-search-scraper

`khadinakbar/google-forums-search-scraper` · ID `bJHodTCveq8PX7rJC` · build 0.7.2 · required: `queries`.

| Field | Type | Meaning |
| --- | --- | --- |
| `queries` | array | Forum search queries |
| `countryCode` | string | Country (gl) |
| `languageCode` | string | Language (hl) |
| `device` | string (one of desktop, mobile, tablet) | Device |
| `maxResultsPerQuery` | integer (min 1; max 100) | Maximum results per query |
| `dateRange` | string (one of anytime, hour, day, week, month, year) | Date range |
| `includeAnswerPreviews` | boolean | Include answer previews |
| `includeDomains` | array | Only these forum domains (optional) |
| `excludeDomains` | array | Exclude forum domains (optional) |
