# Semantic topic taxonomy

## Objective

Help readers discover connected ideas in all 18 languages. Use topic labels to describe actual content, not to target every search query. Schema.org keywords and about properties describe the same visible topics; no HTML meta keywords tag is added and ranking gains are not guaranteed.

## Source of truth

- `src/data/topics.json`: controlled identifiers, parent category, localized label and original scope introduction in all 18 languages. 33 topics at launch.
- `src/data/topic-backfill.json`: first-pass assignments for the 177 historical English source files, including drafts. The build resolves the actual translationKey from each English source and applies the exact ordered topic set to all editions. This deliberately avoids rewriting 3,154 content files or changing publication/modified dates. The first pass is editorial classification based on article titles and selected frontmatter; it is not a native-language or full-body review of every article.
- New articles: keep the broad existing `tags` categories for legacy archives. Add a single-line `topics` array of 2–5 distinct controlled IDs in every edition. The first ID is the primary topic. All 18 editions must have the identical ordered array. Never translate the IDs.

Example:

```yaml
tags: [technology, life]
topics: [market-research, entrepreneurship, ai]
```

Read the article and choose its primary subject. Add only topics that receive substantive treatment. A passing mention of a tool, source or popular term does not qualify. Do not add tags merely for traffic. For a historical correction, edit the centralized mapping, or explicitly declare the same corrected topics in all editions (explicit assignments take precedence). If renaming a historical English file, update its anchor. New families must declare topics explicitly; the backfill is not a shortcut for new publishing.

## Topic directory and hubs

Visit `/<lang>/topics/` for the grouped directory, and `/<lang>/topics/<id>/` for a localized hub. Each hub has a scope introduction, up to three starting articles (primary-topic matches first, recent first within that group), remaining articles and co-occurring topic links. These are automatically curated suggestions, not an independently reviewed reading curriculum. All links use the same language. Existing article and /tags/ URLs remain unchanged.

A hub with fewer than five published due articles is browsable but noindex and omitted from the topic sitemap. The five-article threshold is our editorial guardrail, not a search engine requirement. Review scope and actual usefulness before expanding or promoting a hub; article count alone is insufficient. Do not create synonym hubs, keyword permutations, empty pages, fabricated definitions, or doorway pages. To add a genuinely distinct topic, edit the taxonomy with natural labels and introductions in all 18 languages, assign existing or new articles, and run validation. Keep identifiers stable; plan redirects before changing them.

## Related reading and schema

Recommendations use shared topic IDs, weighting rare topics and primary-topic matches more heavily. Do not generate fake evidence or claim that this is a measured relevance ranking. Article JSON-LD includes localized keywords and about links matching visible topic links; eligible topic hubs use CollectionPage and ItemList matching visible content. Exact reciprocal hreflang and the topic sitemap are tested. The project-level robots file advertises sitemap-topics.xml; submit it directly in verified Search Console and Bing properties.

## QA and improvement

Run `python3 scripts/verify_translations.py`, `pnpm build && pnpm verify`, and inspect representative topic and article pages at mobile and desktop sizes, including CJK and RTL languages. The validators require known unique topic IDs, identical assignment/order across published translations, complete localized taxonomy copy, exact hub membership, canonical URLs, reciprocal language links and noindex/sitemap eligibility. Confirm CI and actual live pages after deployment. Native-speaker review and substantive quality review remain separate. Review weak/misclassified topics and measure topic hub impressions, indexing, article click-through and engaged reading before increasing taxonomy size.
