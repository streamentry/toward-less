// Render a temporary MDX article into isolated output, never the deployable dist.
/* eslint-disable no-console -- smoke test reports its result to the invoking process. */
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { spawnSync } from "node:child_process";
import assert from "node:assert/strict";

// Validate the entire source collection before adding the single-language fixture.
const preflight = spawnSync("python3", ["scripts/verify_translations.py"], { stdio: "inherit" });
if (preflight.error) throw preflight.error;
assert.equal(preflight.status, 0, "Article metadata or translation coverage validation failed");

const fixture = "src/content/posts/en/qa-mdx-smoke.mdx";
assert(!existsSync(fixture), `Refusing to overwrite ${fixture}`);
// Astro moves prerendered assets with rename(), so output must share the
// project's filesystem. The system temporary directory can be another mount.
const cache = join(process.cwd(), ".astro");
mkdirSync(cache, { recursive: true });
const output = mkdtempSync(join(cache, "mdx-check-"));
let created = false;
try {
  writeFileSync(fixture, `---
title: "MDX smoke check"
description: "Temporary integration-test content."
lang: en
slug: qa-mdx-smoke
translationKey: qa-mdx-smoke
pubDatetime: 2020-01-01T00:00:00+07:00
draft: false
tags: [technology]
topics: [software-engineering, open-source]
---

import Mark from "../../../components/Mark.astro";

export const answer = 6 * 7;

## Markdown heading

<div id="mdx-probe">{"MDX-" + answer}</div>

<Mark />

\`\`\`js
const value = 42;
\`\`\`
`, { flag: "wx" });
  created = true;
  const build = spawnSync("pnpm", ["exec", "astro", "build", "--outDir", output], { stdio: "inherit" });
  if (build.error) throw build.error;
  assert.equal(build.status, 0, "MDX fixture build failed");
  const html = readFileSync(join(output, "en/posts/qa-mdx-smoke/index.html"), "utf8");
  assert(html.includes("MDX-42"), "MDX expression did not render");
  assert(html.includes('id="markdown-heading"'), "Markdown heading missing");
  assert(html.includes("<pre") && html.includes("<code"), "Code block missing");
  console.log("PASS: MDX expressions, an imported Astro component, Markdown headings and code rendering.");
} finally {
  if (created) rmSync(fixture);
  rmSync(output, { recursive: true, force: true });
}
