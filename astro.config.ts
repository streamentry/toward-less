import { defineConfig } from "astro/config";
import tailwindcss from "@tailwindcss/vite";
import mdx from "@astrojs/mdx";
import sitemap from "@astrojs/sitemap";
import { unified } from "@astrojs/markdown-remark";
import remarkToc from "remark-toc";
import remarkCollapse from "remark-collapse";
import rehypeCallouts from "rehype-callouts";
import {
  transformerNotationDiff,
  transformerNotationHighlight,
  transformerNotationWordHighlight,
} from "@shikijs/transformers";
import { transformerFileName } from "./src/utils/transformers/fileName";
import config from "./astro-paper.config";

export default defineConfig({
  site: config.site.url,
  base: config.base,
  output: "static",
  trailingSlash: "always",
  integrations: [
    mdx(),
    sitemap({
      filter: (page) => {
        const path = new URL(page).pathname;
        const root = config.base.replace(/\/$/, "") + "/";
        return path !== root && !/\/topics\/[^/]+\/$/.test(path) && !/(?:search|style-guide|404)(?:\/|\.html)?$/.test(path);
      },
    }),
  ],
  i18n: {
    locales: [
      "en",
      "vi",
      "zh",
      "hi",
      "es",
      "ar",
      "fr",
      "bn",
      "pt",
      "id",
      "ur",
      "ja",
      "ko",
      "th",
      "ms",
      "ru",
      "mr",
      "fa",
    ],
    defaultLocale: "en",
    routing: "manual",
  },
  markdown: {
    processor: unified({
      remarkPlugins: [remarkToc, [remarkCollapse, { test: "Table of contents" }]],
      rehypePlugins: [rehypeCallouts],
    }),
    shikiConfig: {
      themes: { light: "min-light", dark: "night-owl" },
      defaultColor: false,
      wrap: false,
      transformers: [
        transformerFileName({ style: "v2", hideDot: false }),
        transformerNotationHighlight(),
        transformerNotationWordHighlight(),
        transformerNotationDiff({ matchAlgorithm: "v3" }),
      ],
    },
  },
  vite: { plugins: [tailwindcss()] },
});
