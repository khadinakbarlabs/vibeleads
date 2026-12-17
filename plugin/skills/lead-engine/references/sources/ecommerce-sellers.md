# Ecommerce sellers source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on 2026-10-05, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.

## shopify-all-in-one-scraper

`khadinakbar/shopify-all-in-one-scraper` · ID `pOI3iJZfm6l7C6xPD` · build 1.1.4 · required: mode-specific (check live schema).
Extract products, collections, reviews, and merchant contact info from any Shopify store.

| Field | Type | Meaning |
| --- | --- | --- |
| `storeUrls` | array | Shopify Store URLs / Domains |
| `scrapeProducts` | boolean | Scrape Products |
| `scrapeCollections` | boolean | Scrape Collections |
| `scrapeReviews` | boolean | Scrape Customer Reviews |
| `scrapeContactInfo` | boolean | Scrape Merchant Contact Info **contact stage** |
| `maxProductsPerStore` | integer (min 1) | Max Products per Store |
| `maxCollectionsPerStore` | integer (min 1) | Max Collections per Store |
| `maxReviewsPerProduct` | integer (min 1) | Max Reviews per Product |

## ecommerce-store-scraper

`khadinakbar/ecommerce-store-scraper` · ID `43imkJ5nkiEbP4281` · build 1.0.21 · required: mode-specific (check live schema).

| Field | Type | Meaning |
| --- | --- | --- |
| `startUrls` | array | Store or Product URLs |
| `maxProducts` | integer (min 1; max 10000) | Max products per run |
| `includeVariants` | boolean | Include product variants |
| `includeDescription` | boolean | Include product description |
| `proxyConfiguration` | object | Restricted access control **not used** |

## woocommerce-product-scraper

`khadinakbar/woocommerce-product-scraper` · ID `wNKFSEi4wb1iXE87g` · build 0.1.6 · required: `storeUrls`.

| Field | Type | Meaning |
| --- | --- | --- |
| `storeUrls` | array | WooCommerce store URLs |
| `maxProducts` | integer (min 1; max 10000) | Maximum products per run |
| `search` | string | Product search query |
| `categoryIds` | array | WooCommerce category IDs |
| `stockStatuses` | array (one of instock, outofstock, onbackorder) | Stock-status filter |
| `onSale` | boolean | Only products on sale |
| `featured` | boolean | Only featured products |
| `sortBy` | string (one of date, price, popularity, rating) | Sort products by |
| `sortOrder` | string (one of asc, desc) | Sort direction |
| `proxyConfiguration` | object | Restricted access control **not used** |

## amazon-seller-scraper

`khadinakbar/amazon-seller-scraper` · ID `vzyaCFYKCjXkDp7DK` · build 0.3.5 · required: mode-specific (check live schema).
Provide at least one of: sellerIds, startUrls (seller / storefront / product URLs), or asins. Returns one record per Amazon seller with business name + address, feedback ratings, and optional storefront products.

| Field | Type | Meaning |
| --- | --- | --- |
| `sellerIds` | array | Seller IDs |
| `startUrls` | array | Start URLs |
| `asins` | array | Product ASINs |
| `country` | string (18 options) | Amazon marketplace |
| `includeFeedback` | boolean | Include recent feedback comments |
| `maxFeedback` | integer (min 0; max 100) | Max feedback comments |
| `includeStorefrontProducts` | boolean | Also list storefront products |
| `maxStorefrontProducts` | integer (min 1; max 2000) | Max storefront products per seller |
| `maxStorefrontPages` | integer (min 1; max 20) | Max storefront pages per seller |
| `proxyConfiguration` | object | Restricted access control **not used** |

## amazon-seller-email-scraper

`khadinakbar/amazon-seller-email-scraper` · ID `F9WSyqdmOnC76yM4h` · build 1.0.19 · required: mode-specific (check live schema).
Use this Actor to find contact emails that sellers publicly disclose on Amazon seller pages or their own official websites. It does not infer addresses or verify mailbox deliverability.

| Field | Type | Meaning |
| --- | --- | --- |
| `sellerIds` | array | Amazon seller IDs |
| `startUrls` | array | Amazon seller, storefront, or product URLs |
| `marketplace` | string (18 options) | Amazon marketplace |
| `discoverWebsiteEmails` | boolean | Discover emails on official seller websites **contact stage** |
| `companyWebsites` | array | Known official seller websites |
| `maxResults` | integer (min 1; max 100) | Maximum seller profiles |
| `maxContactPages` | integer (min 1; max 5) | Maximum official website pages per seller **contact stage** |
| `proxyConfiguration` | object | Restricted access control **not used** |

## etsy-shop-details-scraper

`khadinakbar/etsy-shop-details-scraper` · ID `ZAe4FkllNBm4EwWe0` · build 0.2.4 · required: mode-specific (check live schema).
Use this actor when you need public profile details for known Etsy shops. Supply shop URLs, shop names, or both. This actor does not search products, download reviews, or scrape listing details.

| Field | Type | Meaning |
| --- | --- | --- |
| `shopUrls` | array | Etsy shop URLs |
| `shopNames` | array | Etsy shop names |
| `maxShops` | integer (min 1; max 100) | Maximum shops |
| `includeShopSections` | boolean | Include shop sections |
| `proxyConfiguration` | object | Restricted access control **not used** |

## tiktok-shop-scraper

`khadinakbar/tiktok-shop-scraper` · ID `CsvGzdxkpcqmRf3FM` · build 0.1.18 · required: `productUrls`.
Provide one or more TikTok Shop product URLs. The actor extracts price, variants, seller, sold count, ratings, images, and (optionally) reviews. Search/shop/category modes are on the v0.2 roadmap.

| Field | Type | Meaning |
| --- | --- | --- |
| `productUrls` | array | Product URLs |
| `includeReviews` | boolean | Include reviews |
| `maxReviewsPerProduct` | integer (min 1; max 1000) | Max reviews per product |
| `proxyConfiguration` | object | Restricted access control **not used** |
