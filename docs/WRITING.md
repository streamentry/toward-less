# Writing in 18 languages

Supported languages and content directory codes: English `en`, Vietnamese `vi`, Mandarin Chinese in Simplified script `zh`, Hindi `hi`, Spanish `es`, Modern Standard Arabic `ar`, French `fr`, Bengali `bn`, Portuguese `pt`, Indonesian `id`, Urdu `ur`, Japanese `ja`, Korean `ko`, Thai `th`, Malay `ms`, Russian `ru`, Marathi `mr`, and Persian `fa`. “Iranian” is treated as Persian; “Malaysian” is treated as Malay.

Create substantive editions in all 18 languages for each new published article. The build requires full published coverage across all 18 languages. Give every edition natural, idiomatic prose; translate meaning rather than sentence structure and retain source claims, nuance, and references. Keep the same `translationKey` across editions, while titles, descriptions, slugs, and publication dates may differ. Publish user-authorized completed content with `draft: false`; use `draft: true` only when the user requests a draft or content is not ready. The site never auto-translates or auto-publishes.

## Create an article

Create one file per language, for example `src/content/posts/en/my-article.md`:

```yaml
---
title: "A useful observation"
description: "One clear sentence about what the reader will find."
lang: en
slug: a-useful-observation
translationKey: useful-observation-2026
pubDatetime: 2026-10-31T09:00:00+07:00
draft: false
featured: false
tags: [technology]
---
```

Write ordinary Markdown below the front matter. MDX is available when an interactive explanation needs it. Do not use MDX merely for styling prose.

## Translation frontmatter

Create `src/content/posts/vi/mot-quan-sat.md`:

```yaml
---
title: "Một quan sát hữu ích"
description: "Một câu rõ ràng về nội dung bài viết."
lang: vi
slug: mot-quan-sat-huu-ich
translationKey: useful-observation-2026
pubDatetime: 2026-10-31T09:00:00+07:00
draft: false
tags: [technology]
---
```

Keep **the same translationKey** in all 18 editions, but translate the title, description, and body, and give each edition a natural ASCII slug that is unique across the entire collection. Astro requires collection slugs to be globally unique even though public URLs include the language code. Add a short language suffix when two natural slugs would otherwise collide. Publication dates may differ. The site does not automatically translate content.

## Voice and editing

### Purpose and shape

- Before drafting, write one sentence stating the post's objective: what should a reader understand, decide, or be able to do?
- State the central question or claim near the beginning. Use headings that tell readers what each section covers.
- Keep the post as short as the subject allows. Use plain words, short sentences, and short paragraphs. Explain specialized terms when needed.
- Use a scannable structure: brief opening, descriptive headings, and bullet points for grouped claims, evidence, examples, steps, comparisons, options, and takeaways. Keep prose for context or reasoning that needs continuity; avoid long blocks and lists that obscure the point.
- Put evidence close to the claim it supports. Link to the exact source, say what it establishes, and name important limits or uncertainty. Mark interpretation as interpretation.
- Keep only material that serves the objective. End with the conclusion or practical next step the evidence supports; skip a forced lesson or call to action.

Write from a specific question, observation, example, or argument. A short post is fine; it does not need a statement of philosophy at the beginning or a life lesson at the end.

- Keep first-person statements grounded in what the author has actually said or experienced. Never invent anecdotes, family details, quotations, spiritual experiences or claims of attainment to make a draft sound personal. Do not publish private conversation details without permission.
- Translate the meaning rather than the English sentence structure. Use familiar wording in each language and have a fluent reader review sensitive or literary prose. Keep technical or Buddhist terms where they add precision; explain them when readers need it.
- Cut repeated statements about being thoughtful, humble, useful or clear. Retain specific uncertainty, evidence and corrections. Do not add a slogan, rhetorical contrast or metaphor to every section.
- Interface text should explain the state or action: "Chưa có bài viết." is enough. Error messages and footers do not need life advice.

The site tagline is intentional. It need not be repeated at the end of articles. AI-assisted drafts require the author's review before publication; stylistic polish does not make an unsupported personal claim authentic.

## Publication rules

Change `draft` to `false` when ready. The publication date must have arrived at build time. Scheduled posts become visible on the next push or manual deployment after the date; there is no timer service. Drafts and future posts are excluded from HTML, RSS, Pagefind and language-switch targets.

Use `modDatetime` only for a meaningful revision. Do not change a published slug without adding a redirect. Every published `(lang, slug)` and `(lang, translationKey)` pair must be unique; duplicates fail the build.

The filename is organizational; `slug` determines the public URL. Slugs and tag identifiers use lowercase ASCII, numbers and hyphens, beginning with a letter. This avoids accidental collisions with pagination routes. Keep dates timezone-aware.

## Topics

Built-in topic identifiers: `technology`, `life`, `practice`. Their localized labels live in `src/i18n.ts`. Additional tag IDs work automatically; add translated labels there to avoid exposing raw identifiers.

## Check before publishing

Run `pnpm build && pnpm verify`, then `pnpm preview`. Check all 18 language routes, both themes, mobile width, and RTL behavior for Arabic, Urdu, and Persian. Test translation links, code blocks, diacritics, and external sources. Search needs the production build and includes published articles and the About page. Reading-time labels are approximate.

The two introductory articles are unpublished starter drafts, not imported historical writing. They duplicate the About page and do not need to be published. An empty article list is supported; do not publish placeholders just to satisfy a test or fill the homepage.

Keep private information out of the public repository, including drafts: **draft means unpublished on the website, not secret on GitHub**.

## Toward Less editorial identity — lush and lean

Lush in observation, lean in language. Keep concrete scenes, human complexity, careful distinctions, and a real counterargument. Remove filler, launch hype, repeated claims, decorative metaphors, and forced life lessons. A short, precise essay beats a long generic one.

The recurring question is how to work, build, care for family, read, and practice with less craving and attachment. This is not anti-ambition, anti-technology, or a mandate to make every article a Buddhist sermon. Distinguish contentment from avoidance, intention from attachment, evidence from speculation, and a project vision from what actually exists.

Never invent first-person memories, personal experiences, family details, spiritual attainments, or endorsements. Preserve the original authorship and text of attributed 2022 archival translations; write a separate editorial reflection instead of silently rewriting another author's words.

**Full translations mean full translations.** Preserve each article's substantive claims, examples, uncertainty, sources, and conclusion in all requested languages. An abridged adaptation must be labeled as such. Keep the same translationKey and globally unique slugs. AI translation is not native-speaker review; do not claim otherwise. Missing languages are tracked honestly rather than replaced with thin summaries.

When the user explicitly requests publication, create and check all 18 full-language editions before committing them as published. Do not default new posts to draft mode. If any edition is incomplete or unsafe to publish, report the blocker rather than representing an abbreviated text as a full translation.

## Search and AI discovery

Follow [SEO and generative-search quality](SEO_GEO.md). Write a descriptive localized title and accurate unique description; keep the central answer and evidence easy to find. Preserve URL and language identity, cite exact sources, and disclose AI-assisted translations honestly. Avoid publishing search-keyword variations, invented expertise or fake freshness. Every release must pass the SEO regression gate and the existing publication checks.

## Semantic topic assignments (required)

Read [the topic taxonomy and editorial workflow](TOPICS.md). For every new article, choose 2–5 distinct controlled semantic topic IDs, primary first, from `src/data/topics.json`; add the identical one-line `topics: [primary-id, secondary-id]` array to all 18 editions. Keep the existing broad `tags` for category archives. Choose topics after reading the article, not from search-volume guesses or incidental words. Never translate topic IDs or add keyword synonyms. Review the localized topic hub, related reading and validation results; correct genuine misclassifications. Do not alter dates or slugs for a metadata-only change.
