import type { APIRoute } from "astro";
import { withBase } from "../i18n";
export const GET: APIRoute = ({ site }) =>
  new Response(
    `User-agent: *\nAllow: /\n\nSitemap: ${new URL(withBase("sitemap.xml"), site).href}\nSitemap: ${new URL(withBase("sitemap-index.xml"), site).href}\nSitemap: ${new URL(withBase("sitemap-topics.xml"), site).href}\n`,
    { headers: { "Content-Type": "text/plain; charset=utf-8" } },
  );
