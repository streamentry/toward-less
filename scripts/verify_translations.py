"""Check complete language coverage and editorial structure for published posts.

This is a structural check, not a claim of translation quality or native review.
"""
from collections import defaultdict
from pathlib import Path
import re
import sys
import json

ROOT = Path("src/content/posts")
LANGS = {
    "en", "vi", "zh", "hi", "es", "ar", "fr", "bn", "pt", "id",
    "ur", "ja", "ko", "th", "ms", "ru", "mr", "fa",
}
ARCHIVE = {
    "minimalism-2022": ("The Minimalists", "Organization", "https://www.theminimalists.com/minimalism/"),
    "time-with-kids-before-age-12-2022": ("Ginny Yurich", "Person", "https://www.1000hoursoutside.com/blog/time-with-kids-before-age-12"),
}
errors = []
TAXONOMY = json.loads(Path("src/data/topics.json").read_text(encoding="utf-8"))
BACKFILL = json.loads(Path("src/data/topic-backfill.json").read_text(encoding="utf-8"))
for topic, data in TAXONOMY.items():
    if not re.fullmatch(r"[a-z][a-z0-9-]*", topic) or data.get("category") not in {"technology", "life", "practice"}:
        errors.append(f"Invalid topic: {topic}")
    copy = data.get("copy", {})
    if set(copy) != LANGS or any(not entry.get("label", "").strip() or not entry.get("intro", "").strip() for entry in copy.values()):
        errors.append(f"{topic}: incomplete localized labels or descriptions")
def validate_topics(ids, context):
    if not isinstance(ids, list) or not 2 <= len(ids) <= 5 or any(not isinstance(x, str) or x not in TAXONOMY for x in ids) or len(set(ids)) != len(ids):
        errors.append(f"{context}: expected 2–5 unique controlled semantic topic IDs")
def parse_topics(raw):
    # The editorial frontmatter convention is a one-line YAML flow list.
    if not re.fullmatch(r"\[\s*[a-z0-9-]+(?:\s*,\s*[a-z0-9-]+)*\s*\]", raw):
        return []
    return [part.strip() for part in raw[1:-1].split(",")]

groups = defaultdict(dict)
slugs = {}

for path in sorted(ROOT.rglob("*")):
    if path.suffix not in {".md", ".mdx"}:
        continue
    raw = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\n|$)(.*)", raw, re.S)
    if not match:
        errors.append(f"{path}: invalid or missing frontmatter")
        continue
    fields = {}
    for line in match.group(1).splitlines():
        row = re.match(r"^([A-Za-z][A-Za-z0-9]*):\s*(.*?)\s*$", line)
        if row:
            fields[row[1]] = row[2].strip().strip('"').strip("'")
    body = match.group(2)
    missing_fields = {"title", "description", "lang", "slug", "translationKey", "pubDatetime"} - fields.keys()
    if missing_fields:
        errors.append(f"{path}: missing {sorted(missing_fields)}")
        continue
    lang = fields["lang"]
    key = fields["translationKey"]
    slug = fields["slug"]
    if not re.fullmatch(r"[a-z][a-z0-9-]*", slug):
        errors.append(f"{path}: invalid slug {slug!r}; use lowercase ASCII starting with a letter")
    if lang not in LANGS or path.parent.name != lang:
        errors.append(f"{path}: invalid language/directory {lang}")
    if lang in groups[key]:
        errors.append(f"{path}: duplicate translationKey {lang}/{key}")
    published = fields.get("draft", "false").lower() != "true"
    groups[key][lang] = (path, fields, body, published)
    if published:
        if slug in slugs:
            errors.append(f"{path}: global published slug {slug} also in {slugs[slug]}")
        slugs[slug] = path
    if key in ARCHIVE:
        author, author_type, url = ARCHIVE[key]
        if fields.get("author") != author or fields.get("authorType", "Person") != author_type:
            errors.append(f"{path}: archive authorship lost")
        if fields.get("sourceURL") != url or url not in body:
            errors.append(f"{path}: missing archive provenance")
    if published and key == "temptation-bundling-2026":
        if len(re.findall(r"(?m)^##\s+", body)) != 3:
            errors.append(f"{path}: temptation bundling needs three sections")
        if any(source not in body for source in ("10.1287/mnsc.2013.1784", "10.1016/j.obhdp.2020.09.003")):
            errors.append(f"{path}: two primary research sources missing")
    if published and key == "life-not-dress-rehearsal-2026":
        if len(re.findall(r"(?m)^##\s+", body)) != 1:
            errors.append(f"{path}: life essay must retain its central reflection section")
        if "blog.samaltman.com/the-days-are-long-but-the-decades-are-short" not in body:
            errors.append(f"{path}: missing original verified Sam Altman source")
    if published and key == "failure-is-not-identity-2026":
        if len(re.findall(r"(?m)^##\s+", body)) != 2:
            errors.append(f"{path}: identity essay needs two sections")
        if "structural emotional neutralization" not in body:
            errors.append(f"{path}: missing provenance and uncertainty about AI screenshot wording")
    if published and key == "build-what-people-use-2026":
        if len(re.findall(r"(?m)^##\s+", body)) != 3:
            errors.append(f"{path}: product demand essay must preserve its three arguments")
        if "2119539599311782088" not in body:
            errors.append(f"{path}: missing exact original Max Torchbearer source")
    if published and key == "intermittent-fasting-plaque-mice-2026":
        if len(re.findall(r"(?m)^##\s+", body)) != 4:
            errors.append(f"{path}: fasting evidence essay needs four substantive sections")
        if any(link not in body for link in (
            "10.1186/s12964-026-03140-3",
            "2026-guideline-on-the-management-of-dyslipidemia",
            "10.1016/j.jacc.2026.08.025",
            "CD013496"
        )):
            errors.append(f"{path}: fasting evidence essay missing a primary/guideline/review reference")
    if published and key == "perfect-days-simple-life-2026":
        if len(re.findall(r"(?m)^##\s+", body)) < 4:
            errors.append(f"{path}: Perfect Days must have all four sections")
    if published and key == "dutch-play-seven-games-2026":
        if len(re.findall(r"(?m)^##\s+", body)) != 8:
            errors.append(f"{path}: seven play activities and the closing argument must all be present")
        if any(link not in body for link in (
            "unicef.org/innocenti/reports/report-card-20",
            "doi.org/10.1542/peds.2018-2058",
            "publications.aap.org/pediatrics",
            "who.int/publications/"
        )):
            errors.append(f"{path}: missing research links for the Dutch-inspired play essay")
    if published and key == "the-dig-what-remains-2026":
        if len(re.findall(r"(?m)^##\s+", body)) != 4:
            errors.append(f"{path}: The Dig must preserve all four sections")
        if any(source not in body for source in (
            "nationaltrust.org.uk/", "britishmuseum.org/", "filmsandfestivals.britishcouncil.org/"
        )):
            errors.append(f"{path}: The Dig must retain its three historical and film sources")
    if published and key == "chatgpt-tabex-90-days-2026":
        if len(re.findall(r"(?m)^##\s+", body)) != 4:
            errors.append(f"{path}: Smoking-cessation account must have four sections")
        has_who_guideline = any(source in body for source in (
            "who.int/news/item/",
            "who.int/publications/i/item/9789240096431",
        ))
        has_cochrane_review = "cochrane.org/evidence/" in body
        if not has_who_guideline or not has_cochrane_review:
            errors.append(f"{path}: Missing WHO or Cochrane evidence sources")
        if "Tabex" not in body or "cytisine" not in body.lower():
            errors.append(f"{path}: Missing Tabex/cytisine treatment context")
    if published and key == "wanting-to-read-proust-2026":
        if len(re.split(r"\n\s*\n", body.strip())) < 10:
            errors.append(f"{path}: Proust must retain the full essay, not a short summary")
    if published and key == "minimalism-2022":
        if len(re.findall(r"(?m)^-\s+", body)) < 16:
            errors.append(f"{path}: minimalism archive must retain 12 benefits and 4 references")
    if published and key == "time-with-kids-before-age-12-2022":
        if len(re.findall(r"(?m)^>\s+", body)) < 2:
            errors.append(f"{path}: missing archive and disputed-number disclaimers")

legacy_by_key = {}
english_anchors = {entries["en"][0].name: key for key, entries in groups.items() if "en" in entries}
for filename, ids in BACKFILL.items():
    validate_topics(ids, filename)
    if filename not in english_anchors:
        errors.append(f"Historical topic anchor missing: {filename}")
        continue
    key = english_anchors[filename]
    if key in legacy_by_key:
        errors.append(f"Duplicate historical topic key: {key}")
    legacy_by_key[key] = ids

published_groups = 0
topic_editions = 0
for key, entries in sorted(groups.items()):
    if not any(data[3] for data in entries.values()):
        continue
    published_groups += 1
    declared = [data[1].get("topics") for data in entries.values() if data[3]]
    expected = legacy_by_key.get(key)
    if any(raw is not None for raw in declared):
        if any(raw is None for raw in declared):
            errors.append(f"{key}: declare topics consistently across all published translations")
        explicit = [parse_topics(raw) for raw in declared if raw is not None]
        for ids in explicit:
            validate_topics(ids, key)
        if explicit and any(ids != explicit[0] for ids in explicit):
            errors.append(f"{key}: topic IDs and primary-topic order differ between translations")
        expected = explicit[0] if explicit else None
    if expected is None:
        errors.append(f"{key}: missing topics; new articles must declare the same topics in all 18 editions")
    else:
        validate_topics(expected, key)
        topic_editions += len(declared)
    published_languages = {lang for lang, data in entries.items() if data[3]}
    missing = LANGS - published_languages
    if missing:
        errors.append(f"{key}: published translations missing in {', '.join(sorted(missing))}")

if errors:
    raise SystemExit("Translation validation failed:\n" + "\n".join(errors))
print(
    f"PASS: {published_groups} published translation groups across {len(LANGS)} languages "
    f"({len(slugs)} published post slugs); {sum(len(x) for x in groups.values()) - len(slugs)} drafts. "
    f"{topic_editions} published editions have semantic topic assignments. "
    "This verifies coverage and structure, not linguistic quality."
)
