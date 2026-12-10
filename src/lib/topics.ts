import { readFileSync } from "node:fs";
import { join } from "node:path";
import taxonomyData from "../data/topics.json";
import historical from "../data/topic-backfill.json";
import { localePath, type Lang } from "../i18n";
import type { Post } from "./posts";

export type TopicId = keyof typeof taxonomyData;
export type Category = "technology" | "life" | "practice";
export const categories: Category[] = ["technology", "life", "practice"];
export const taxonomy = taxonomyData as Record<TopicId, {
  category: Category;
  copy: Record<Lang, { label: string; intro: string }>;
}>;
export const topicIds = Object.keys(taxonomy) as TopicId[];
export const MIN_INDEXABLE_ARTICLES = 5;
export const isTopicId = (value: string): value is TopicId => Object.hasOwn(taxonomy, value);
export const topicPath = (lang: Lang, id: TopicId) => localePath(lang, `topics/${id}/`);
export const topicLabel = (lang: Lang, id: TopicId) => taxonomy[id].copy[lang].label;
export const topicIntro = (lang: Lang, id: TopicId) => taxonomy[id].copy[lang].intro;

const valid = (ids: string[]): TopicId[] => {
  if (ids.length < 2 || ids.length > 5 || new Set(ids).size !== ids.length || !ids.every(isTopicId)) {
    throw new Error(`Expected 2–5 distinct controlled topic IDs: ${ids.join(", ")}`);
  }
  return ids as TopicId[];
};

// Historical assignments are stored once per English source file. Resolve the
// translationKey from its actual frontmatter, not from a guess about translated slugs.
// The source validator checks this same map before every build.
let legacy: Map<string, TopicId[]> | undefined;
function legacyTopics() {
  if (legacy) return legacy;
  const entries = new Map<string, TopicId[]>();
  for (const [filename, ids] of Object.entries(historical)) {
    const raw = readFileSync(join(process.cwd(), "src/content/posts/en", filename), "utf8");
    const front = raw.match(/^---\s*\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/)?.[1];
    const key = front?.match(/^translationKey:\s*(.+?)\s*$/m)?.[1].replace(/^["']|["']$/g, "");
    if (!key || entries.has(key)) throw new Error(`Invalid historical topic anchor: ${filename}`);
    entries.set(key, valid(ids));
  }
  legacy = entries;
  return entries;
}

export function topicsFor(post: Post): TopicId[] {
  if (post.data.topics !== undefined) return valid(post.data.topics);
  const ids = legacyTopics().get(post.data.translationKey);
  if (!ids) throw new Error(`Missing semantic topics for ${post.data.translationKey}`);
  return ids;
}

export function topicGroups(posts: Post[]) {
  const groups = new Map<TopicId, Post[]>();
  for (const post of posts) {
    for (const id of topicsFor(post)) {
      const group = groups.get(id) ?? [];
      group.push(post);
      groups.set(id, group);
    }
  }
  return groups;
}

export function adjacentTopics(id: TopicId, posts: Post[], limit = 5): TopicId[] {
  const counts = new Map<TopicId, number>();
  for (const post of posts) {
    for (const other of topicsFor(post)) {
      if (other !== id) counts.set(other, (counts.get(other) ?? 0) + 1);
    }
  }
  return [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
    .slice(0, limit).map(([topic]) => topic);
}

export const topicCopy: Record<Lang, readonly [string, string]> = {
  en: ["Start here", "Related topics"],
  vi: ["Bắt đầu từ đây", "Chủ đề liên quan"],
  zh: ["从这里开始", "相关主题"],
  hi: ["यहाँ से शुरू करें", "संबंधित विषय"],
  es: ["Por dónde empezar", "Temas relacionados"],
  ar: ["ابدأ هنا", "موضوعات ذات صلة"],
  fr: ["Par où commencer", "Sujets connexes"],
  bn: ["এখান থেকে শুরু করুন", "সম্পর্কিত বিষয়"],
  pt: ["Por onde começar", "Temas relacionados"],
  id: ["Mulai di sini", "Topik terkait"],
  ur: ["یہاں سے شروع کریں", "متعلقہ موضوعات"],
  ja: ["まず読む記事", "関連テーマ"],
  ko: ["먼저 읽을 글", "관련 주제"],
  th: ["เริ่มต้นที่นี่", "หัวข้อที่เกี่ยวข้อง"],
  ms: ["Mulakan di sini", "Topik berkaitan"],
  ru: ["С чего начать", "Связанные темы"],
  mr: ["येथून सुरुवात करा", "संबंधित विषय"],
  fa: ["از اینجا آغاز کنید", "موضوع‌های مرتبط"],
};
