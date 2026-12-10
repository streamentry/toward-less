# SEO and generative-search quality

Last reviewed: 2026-12-10. The objective is useful, discoverable and attributable writing, not a guaranteed ranking or AI citation.

## Current guidance

- [Google's guide to generative AI search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) (announced May 15, 2026): ordinary SEO, unique helpful content, and clear technical structure remain foundational. Google does not require llms.txt, artificial chunks or special AI schema.
- [Google Search Essentials](https://developers.google.com/search/docs/essentials), [article structured data](https://developers.google.com/search/docs/appearance/structured-data/article), [profile pages](https://developers.google.com/search/docs/appearance/structured-data/profile-page), [localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) and [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).
- [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) and [AI Performance](https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c): measure search discovery and citation visibility separately.
- [OpenAI crawler documentation](https://developers.openai.com/api/docs/bots): OAI-SearchBot (search) and GPTBot (training) are independent. Search eligibility is not a guarantee of inclusion.

## Implementation

Maintain indexable static HTML and stable per-language URLs. Every article links to real language editions, uses self-canonical metadata, has an exact sitemap entry with its actual published/modified date, and offers same-language links to related topics. Search and style-guide utilities and the root language redirect are noindex; don't disallow them in robots just to hide them from indexing. All 18 language homes have descriptive titles and a consistent website identity. About pages identify the public author and acknowledge AI-assisted drafting/translation. Keep archive attribution intact. Do not claim a native review, credential, personal experience, verified identity, or source that was not established.

The generic social image is for sharing; don't present it as an article-specific image in structured data. Add representative article images only when they benefit readers. No fake FAQ markup, fabricated freshness, keyword stuffing, or translated doorway pages. Do not publish variants solely for search-engine traffic. A factual change belongs in the article and its translations; set modDatetime only after substantive revision. Prefer specific questions, first-hand knowledge that the author actually provides, primary sources near claims, meaningful counterexamples and explicit uncertainty. Use natural language for the intended reader, not keyword density.

## Discovery and measurement

The current GitHub Pages project is hosted below /toward-less/. The project's robots.txt is not the origin's authoritative /robots.txt. The origin was observed returning 404 on December 10, 2026; a missing origin robots file does not itself block crawling. Do not change another repository's origin-wide policy without authorization. If an owned custom domain is adopted, plan a URL migration with redirects, verification and a new origin robots file. Keep search-crawler access separate from decisions about model training.

In the verified Google Search Console URL-prefix property, submit both https://streamentry.github.io/toward-less/sitemap.xml (articles with language and freshness annotations) and https://streamentry.github.io/toward-less/sitemap-index.xml (generated route discovery). Inspect representative English, Vietnamese, CJK and RTL article URLs for indexability and canonical selection. In Bing Webmaster Tools, verify the project and submit the same sitemaps. IndexNow is optional: configure a verified key/location and notify only added, meaningfully updated or removed URLs after successful deployment; do not send every URL on every build. No webmaster account connection or submissions are assumed.

Track a 28-day baseline and compare against the next 28 days: indexed canonical articles by language, impressions, organic clicks, CTR, top queries, AI-search report metrics where available, Bing grounding/citation counts and analytics referrals from AI/search services. Monitor field Core Web Vitals at the 75th percentile where sufficient data exists (LCP <= 2.5s, INP <= 200ms, CLS <= 0.1); use lab tests for diagnosis, not as a substitute for field data. There is no evidence yet that these changes improve ranking, traffic or citations. Diagnose indexing and content quality before increasing publication volume.

## Release gate

Run pnpm build && pnpm verify. The SEO regression gate checks generated HTML, canonical URLs, article identities, timestamps, author attribution, language reciprocity, related links and sitemap coverage. Existing accessibility and translation gates stay enabled. After the deploy job succeeds, verify the actual public URLs and XML. Review indexing data periodically rather than assuming that deployment equals indexing.

## Semantic topic discovery

See [TOPICS.md](TOPICS.md). The controlled taxonomy links article families to localized topic hubs without manufacturing keyword pages. Hub indexing requires at least five due published articles and a localized introduction. This threshold is internal, not a ranking factor. Submit `https://streamentry.github.io/toward-less/sitemap-topics.xml` alongside the existing sitemaps and measure indexing and discovery. Review topical relevance and original introductions over time.
