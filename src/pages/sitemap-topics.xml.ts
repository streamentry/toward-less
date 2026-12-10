import type { APIRoute } from "astro";
import { getPosts } from "../lib/posts";
import { languages, languageTags } from "../i18n";
import { topicGroups, topicIds, topicPath, MIN_INDEXABLE_ARTICLES } from "../lib/topics";

const escape = (s: string) => s.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll('"', "&quot;");

export const GET: APIRoute = async ({ site }) => {
  const posts = await getPosts();
  const groups = new Map(languages.map((lang) => [lang, topicGroups(posts.filter((post) => post.data.lang === lang))]));
  const urls = topicIds.flatMap((id) => {
    const available = languages.filter((lang) => (groups.get(lang)!.get(id)?.length ?? 0) >= MIN_INDEXABLE_ARTICLES);
    const alternates = available.map((lang) =>
      `    <xhtml:link rel="alternate" hreflang="${languageTags[lang]}" href="${escape(new URL(topicPath(lang, id), site).href)}" />`);
    if (available.includes("en")) alternates.push(`    <xhtml:link rel="alternate" hreflang="x-default" href="${escape(new URL(topicPath("en", id), site).href)}" />`);
    return available.map((lang) =>
      `  <url>\n    <loc>${escape(new URL(topicPath(lang, id), site).href)}</loc>\n${alternates.join("\n")}\n  </url>`);
  });
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n${urls.join("\n")}\n</urlset>\n`, {
    headers: { "Content-Type": "application/xml; charset=utf-8" },
  });
};
