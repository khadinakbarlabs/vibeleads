# Hiring and expansion source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## linkedin-jobs-scraper

`khadinakbar/linkedin-jobs-scraper` · ID `TBxNczWNXst8K72z2` · build 0.2.6 · required: mode-specific (check live schema).
Scrape LinkedIn job listings by keyword + location, or pass direct job search URLs. No LinkedIn login required.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Job Search Queries |
| `locations` | array | Locations |
| `startUrls` | array | Start URLs |
| `maxResults` | integer (min 1; max 1000) | Maximum Results |
| `datePosted` | string (one of any, r86400, r604800, r2592000) | Date Posted |
| `jobType` | array (one of F, P, C, T, I, O) | Job Type |
| `experienceLevel` | array (one of 1, 2, 3, 4, 5, 6) | Experience Level |
| `workType` | array (one of 1, 2, 3) | Work Type |
| `salaryBase` | string (one of 40000, 60000, 80000, 100000, 120000) | Minimum Salary (USD/yr) |

## linkedin-company-jobs-scraper

`khadinakbar/linkedin-company-jobs-scraper` · ID `jo4IhcXBcbcD0GC3r` · build 0.1.5 · required: `company`.

| Field | Type | Meaning |
| --- | --- | --- |
| `company` | string | Company (LinkedIn URL, slug, or numeric ID) |
| `keywords` | string | Job title keywords (optional) |
| `location` | string | Location filter (optional) |
| `datePosted` | string (one of any, month, week, day) | Date posted |
| `jobType` | string (one of any, full-time, part-time, contract, temporary, internship) | Employment type |
| `experienceLevel` | string (one of any, internship, entry, associate, mid-senior, director, executive) | Experience level |
| `remoteOnly` | boolean | Remote jobs only |
| `maxResults` | integer (min 1; max 1000) | Max jobs |
| `enrichJobDetails` | boolean | Fetch full job details **contact stage** |
| `enrichCompany` | boolean | Attach company metadata **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## indeed-job-scraper

`khadinakbar/indeed-job-scraper` · ID `archZrc8GyycLrX2i` · build 1.1.8 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Job Search Query |
| `location` | string | Location |
| `startUrls` | array | Direct Indeed URLs |
| `maxResults` | integer (min 1; max 1000) | Maximum Results |
| `country` | string (9 options) | Country Domain |
| `proxyConfiguration` | object | Restricted access control **not used** |

## google-jobs-scraper

`khadinakbar/google-jobs-scraper` · ID `QSfNn2wwDEBa69WGO` · build 0.2.15 · required: mode-specific (check live schema).
Configure your Google Jobs search. Provide search queries (e.g. "software engineer New York") and optional filters to extract structured job listings.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQueries` | array | Search Queries |
| `startUrls` | array | Start URLs |
| `maxResults` | integer (min 1; max 500) | Max Results |
| `datePosted` | string (one of any, today, 3days, week, month) | Date Posted Filter |
| `employmentType` | string (one of any, FULLTIME, PARTTIME, CONTRACTOR, INTERN) | Employment Type |
| `remoteOnly` | boolean | Remote Jobs Only |
| `proxyCountry` | string | Restricted access control **not used** |

## wellfound-jobs-scraper

`khadinakbar/wellfound-jobs-scraper` · ID `ddBZbnGzOvViKbPY5` · build 1.3.2 · required: mode-specific (check live schema).
Search Wellfound jobs by role and location, or scrape pasted Wellfound search and job URLs.

| Field | Type | Meaning |
| --- | --- | --- |
| `role` | string | Role |
| `location` | string | Location |
| `remoteOnly` | boolean | Remote only |
| `startUrls` | array | Start URLs |
| `maxItems` | integer (min 1; max 50000) | Maximum jobs |
| `enrichDetails` | boolean | Fetch job detail pages **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `maxConcurrency` | integer (min 1; max 10) | Max concurrency |
| `debugDumpHtml` | boolean | Debug dump HTML |

## glassdoor-jobs-scraper

`khadinakbar/glassdoor-jobs-scraper` · ID `gDgmwzoi4dAD2ZFMm` · build 1.1.2 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Glassdoor jobs URLs (optional) |
| `searchQuery` | string | Job search query |
| `location` | string | Job location |
| `country` | string | Requested country |
| `maxResults` | integer (min 1; max 1000) | Maximum jobs |
| `daysOld` | integer (min 1; max 30) | Posted within days |
| `includeNoSalaryJobs` | boolean | Include jobs without salary |
| `deduplicate` | boolean | Remove duplicates |
| `debug` | boolean | Debug mode |

## greenhouse-jobs-scraper

`khadinakbar/greenhouse-jobs-scraper` · ID `VWE9UWysLxkHbOETu` · build 1.0.4 · required: `boardTokens`.
Extract public Greenhouse job boards for recruiting, job-market research, and structured AI-agent workflows. It reads the public Greenhouse Job Board API and never submits applications.

| Field | Type | Meaning |
| --- | --- | --- |
| `boardTokens` | array | Greenhouse board tokens or URLs |
| `maxResultsPerBoard` | integer (min 1; max 1000) | Maximum jobs per board |
| `titleIncludes` | string | Job title contains |
| `locationIncludes` | string | Location contains |
| `departmentIncludes` | string | Department contains |
| `includeDescriptions` | boolean | Include job descriptions |

## lever-jobs-scraper

`khadinakbar/lever-jobs-scraper` · ID `zThhdw9tYfPAM6GEz` · build 1.1.2 · required: `boardTokens`.
Extract public Lever job boards for recruiting, job-market research, and structured AI-agent workflows. It reads Lever's public postings API and never submits applications.

| Field | Type | Meaning |
| --- | --- | --- |
| `boardTokens` | array | Lever board tokens or URLs |
| `maxResultsPerBoard` | integer (min 1; max 1000) | Maximum jobs per board |
| `titleIncludes` | string | Job title contains |
| `locationIncludes` | string | Location contains |
| `teamIncludes` | string | Team contains |
| `commitmentIncludes` | string | Employment type contains |
| `includeDescriptions` | boolean | Include job descriptions |

## ashby-jobs-scraper

`khadinakbar/ashby-jobs-scraper` · ID `UnbMttEkpRV4otgC9` · build 1.0.9 · required: `boardTokens`.
Extract public Ashby job boards for recruiting, hiring intelligence, job-market research, and structured AI-agent workflows. It reads Ashby's public Posting API and never submits applications.

| Field | Type | Meaning |
| --- | --- | --- |
| `boardTokens` | array | Ashby board tokens or URLs |
| `maxResultsPerBoard` | integer (min 1; max 1000) | Maximum jobs per board |
| `titleIncludes` | string | Job title contains |
| `locationIncludes` | string | Location contains |
| `departmentIncludes` | string | Department contains |
| `remoteOnly` | boolean | Remote jobs only |
| `includeDescriptions` | boolean | Include job descriptions |

## workable-jobs-scraper

`khadinakbar/workable-jobs-scraper` · ID `cetk6UriLHVw6AIVY` · build 1.0.5 · required: `companies`.
Extract current public Workable job boards for recruiting, talent intelligence, and source-linked AI-agent workflows. It reads Workable's public Markdown career-board routes and never submits applications.

| Field | Type | Meaning |
| --- | --- | --- |
| `companies` | array | Workable company slugs or careers URLs |
| `maxJobsPerCompany` | integer (min 1; max 30) | Maximum jobs per company |
| `searchQuery` | string | Workable listing query |
| `titleIncludes` | string | Job title contains |
| `locationIncludes` | string | Location contains |
| `departmentIncludes` | string | Department contains |
| `includeDescriptions` | boolean | Include job descriptions |

## workday-jobs-scraper

`khadinakbar/workday-jobs-scraper` · ID `NkmOXS1fYASEW98Lz` · build 1.1.2 · required: `careerSiteUrls`.
Use this actor to collect public job listings from one or more Workday-powered career boards. It calls the public job-search and optional detail endpoints, then returns one validated record per persisted job. It does not

| Field | Type | Meaning |
| --- | --- | --- |
| `careerSiteUrls` | array | Workday career-site URLs |
| `searchText` | string | Job search text |
| `maxResultsPerSite` | integer (min 1; max 500) | Maximum job records per site |
| `includeJobDetails` | boolean | Include public job details |
| `useApifyProxy` | boolean | Restricted access control **not used** |

## career-site-job-scraper

`khadinakbar/career-site-job-scraper` · ID `NyFhPz1Vq9CMJzn7u` · build 1.2.3 · required: `startUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Career page URLs |
| `maxResultsPerSite` | integer (min 1; max 20000) | Max jobs per career page |
| `enrichDescriptions` | boolean | Enrich full descriptions **contact stage** |
| `descriptionFormat` | string (one of text, html, both, none) | Description format |
| `proxyConfiguration` | object | Restricted access control **not used** |

## hiringcafe-jobs-scraper

`khadinakbar/hiringcafe-jobs-scraper` · ID `xaNQkBxhf0brOpk7z` · build 1.3.2 · required: mode-specific (check live schema).
Extract public HiringCafe job-search results. Start with a keyword search for broad discovery or paste an exact public HiringCafe search URL when you need filters configured on the site.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Job search query |
| `searchUrls` | array | HiringCafe search URLs |
| `maxResults` | integer (min 1; max 200) | Maximum job records |
| `maxPages` | integer (min 1; max 10) | Maximum search pages |
| `useUnblockerFallback` | boolean | Restricted access control **not used** |

## remote-jobs-aggregator

`khadinakbar/remote-jobs-aggregator` · ID `aLeztUWQhTlb3jbpa` · build 0.1.3 · required: mode-specific (check live schema).
Collect public remote jobs from seven specialty boards into one deduplicated dataset. Keyword search is optional; omit it to take the latest listings. This is not a LinkedIn, Indeed, or Glassdoor scrape.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search query |
| `sources` | array (one of remoteok, remotive, himalayas, jobicy, arbeitnow, workingnomads, weworkremotely) | Job boards |
| `maxItems` | integer (min 1; max 500) | Maximum jobs |
| `postedWithinDays` | integer (min 0; max 365) | Posted within days |
| `jobTypes` | array (one of full-time, part-time, contract, freelance, internship) | Job types |
| `locationKeywords` | array | Location keywords |
| `excludeKeywords` | array | Exclude keywords |
| `includeDescription` | boolean | Include full description |
| `dedupe` | boolean | Deduplicate across boards |

## multiple-job-board-scraper

`khadinakbar/multiple-job-board-scraper` · ID `bSGPfloZAg10KGSna` · build 0.1.6 · required: `searchQuery`.
Use this when you need a single, normalized job dataset from several public job boards.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search query |
| `location` | string | Location |
| `sources` | array (one of remoteok, remotive, arbeitnow) | Job boards |
| `maxResults` | integer (min 1; max 500) | Maximum jobs |
| `includeDescription` | boolean | Include description |

## jobs-sh-scraper

`khadinakbar/jobs-sh-scraper` · ID `eEmG7ByAaXJgmUPHY` · build 1.0.3 · required: mode-specific (check live schema).
Collect public vacancies from Jobs SHZ (jobs.shz.de), the Schleswig-Holstein job board reached through jobs.sh.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Job search query |
| `startUrls` | array | Specific Jobs SHZ URLs |
| `maxResults` | integer (min 1; max 200) | Maximum vacancies |
| `includeJobDetails` | boolean | Include full job details |
| `responseFormat` | string (one of concise, detailed) | Response format |

## bayt-jobs-scraper

`khadinakbar/bayt-jobs-scraper` · ID `BtSz4YwJNYSzjDEUY` · build 0.6.7 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `searchQuery` | string | Search keyword |
| `country` | string (14 options) | Country / market |
| `jobCategory` | string | Job category (optional) |
| `startUrls` | array | Start URLs (advanced) |
| `maxResults` | integer (min 1; max 500) | Max results |
| `proxyConfiguration` | object | Restricted access control **not used** |

## gulftalent-job-scraper

`khadinakbar/gulftalent-job-scraper` · ID `WACeEQaJHjjAi4vsj` · build 1.0.10 · required: mode-specific (check live schema).
Search public GulfTalent job APIs or process GulfTalent search URLs. The actor uses GulfTalent's structured public JSON endpoints and returns normalized public hiring records.

| Field | Type | Meaning |
| --- | --- | --- |
| `searchUrls` | array | GulfTalent search URLs |
| `keyword` | string | Job keyword |
| `maxResults` | integer (min 1; max 200) | Maximum jobs |
| `maxPages` | integer (min 1; max 20) | Maximum search pages |
| `includeJobDetails` | boolean | Include job-page details |
| `proxyCountry` | string (one of AE, SA, QA, KW, BH, OM) | Restricted access control **not used** |

## naukri-jobs-scraper

`khadinakbar/naukri-jobs-scraper` · ID `m5Iff4MjzhrwevpOm` · build 1.6.5 · required: mode-specific (check live schema).
Scrape Naukri.com job listings by keyword, location, experience, and posting age, or paste Naukri search and job URLs.

| Field | Type | Meaning |
| --- | --- | --- |
| `keyword` | string | Keyword |
| `location` | string | Location |
| `startUrls` | array | Start URLs |
| `experience` | string (17 options) | Experience |
| `jobAge` | string (one of any, 1, 3, 7, 15, 30) | Date posted |
| `jobType` | string (one of any, full-time, part-time, contract, internship) | Job type |
| `workMode` | string (one of any, office, hybrid, remote) | Work mode |
| `company` | string | Company |
| `maxItems` | integer (min 1; max 100000) | Maximum jobs |
| `enrichDetails` | boolean | Fetch full job details **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `maxConcurrency` | integer (min 1; max 10) | Max concurrency |
| `debugDumpHtml` | boolean | Debug: dump raw HTML |

## seek-job-scraper

`khadinakbar/seek-job-scraper` · ID `8N1Ho85C9Y6Cy5Tib` · build 1.6.1 · required: mode-specific (check live schema).
Use this actor to search public SEEK Australia and New Zealand job listings for recruiting, job-market research, and structured AI-agent workflows.

| Field | Type | Meaning |
| --- | --- | --- |
| `keywords` | string | Job keywords |
| `location` | string | Location |
| `country` | string (one of AU, NZ) | SEEK market |
| `searchUrls` | array | Direct SEEK search URLs |
| `sortBy` | string (one of relevance, date) | Sort order |
| `maxResults` | integer (min 1; max 200) | Maximum jobs |
| `includeDetails` | boolean | Include job descriptions **contact stage** |
| `proxyCountry` | string (one of AU, NZ) | Restricted access control **not used** |

## stepstone-jobs-scraper

`khadinakbar/stepstone-jobs-scraper` · ID `RRD6DxpNDigqXfwWu` · build 1.0.8 · required: mode-specific (check live schema).
Scrape job postings from StepStone.de by keyword + location, or by pasting StepStone search / job-detail URLs.

| Field | Type | Meaning |
| --- | --- | --- |
| `keyword` | string | Keyword |
| `location` | string | Location |
| `startUrls` | array | Start URLs |
| `postedWithin` | string (one of any, 1, 3, 7, 14, 30) | Date posted |
| `workFromHomeOnly` | boolean | Remote / work-from-home only |
| `maxItems` | integer (min 1; max 100000) | Maximum jobs |
| `enrichDetails` | boolean | Fetch full job details **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |
| `maxConcurrency` | integer (min 1; max 50) | Max concurrency |
| `debugDumpHtml` | boolean | Debug: dump raw HTML |
