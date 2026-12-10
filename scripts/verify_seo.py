"""Regression gate for published article metadata, discoverability and language clusters."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json
import os
import re
import xml.etree.ElementTree as ET

ROOT = Path("dist")
BASE = os.environ.get("BASE_PATH", "/toward-less").rstrip("/")
SITE = os.environ.get("SITE_URL", "https://streamentry.github.io").rstrip("/")
LANGS = ("en", "vi", "zh", "hi", "es", "ar", "fr", "bn", "pt", "id", "ur", "ja", "ko", "th", "ms", "ru", "mr", "fa")
TAGS = {lang: ("zh-Hans" if lang == "zh" else lang) for lang in LANGS}
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9", "xhtml": "http://www.w3.org/1999/xhtml"}
OWNER_ID = f"{SITE}{BASE}/en/about/#person"
SITE_ID = f"{SITE}{BASE}/#website"
errors = []

class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.meta = {}
        self.alts = {}
        self.canonical = None
        self.lang = None
        self.jsonld = []
        self.related = []
        self.author_links = []
        self.topic_links = []
        self.topic_articles = []
        self.title = ""
        self.in_title = False
        self.in_json = False
        self.buf = []
        self.feed(file.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang")
        if tag == "meta": self.meta[a.get("name") or a.get("property")] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical": self.canonical = a.get("href")
        if tag == "link" and a.get("hreflang"): self.alts[a["hreflang"]] = a.get("href")
        if tag == "a" and "data-related-post" in a: self.related.append(a.get("href"))
        if tag == "a" and a.get("rel") == "author": self.author_links.append(a.get("href"))
        if tag == "a" and "data-topic" in a: self.topic_links.append((a["data-topic"], a.get("href")))
        if tag == "a" and "data-topic-article" in a: self.topic_articles.append(a.get("href"))
        if tag == "title": self.in_title = True
        if tag == "script" and a.get("type") == "application/ld+json":
            self.in_json = True
            self.buf = []

    def handle_data(self, data):
        if self.in_title: self.title += data
        if self.in_json: self.buf.append(data)

    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if tag == "script" and self.in_json:
            self.jsonld.append(json.loads("".join(self.buf)))
            self.in_json = False

def check(condition, message):
    if not condition: errors.append(message)

def page_url(file):
    return f"{SITE}{BASE}/" + file.relative_to(ROOT).parent.as_posix() + "/"

sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
entries = {}
for node in sitemap.findall("sm:url", NS):
    loc = node.findtext("sm:loc", namespaces=NS)
    check(loc not in entries, f"Duplicate sitemap URL: {loc}")
    entries[loc] = (
        node.findtext("sm:lastmod", namespaces=NS),
        {a.get("hreflang"): a.get("href") for a in node.findall("xhtml:link", NS)},
    )

taxonomy = json.loads(Path("src/data/topics.json").read_text(encoding="utf-8"))
topic_routes = {}
topic_sitemap = {}
for node in ET.parse(ROOT / "sitemap-topics.xml").getroot().findall("sm:url", NS):
    loc = node.findtext("sm:loc", namespaces=NS)
    check(loc not in topic_sitemap, f"Duplicate topic sitemap entry: {loc}")
    topic_sitemap[loc] = {a.get("hreflang"): a.get("href") for a in node.findall("xhtml:link", NS)}

pages = {}
for lang in LANGS:
    for file in (ROOT / lang / "posts").glob("*/index.html"):
        if not re.fullmatch(r"[a-z][a-z0-9-]*", file.parent.name):
            continue  # Pagination is not an article.
        url = page_url(file)
        page = Page(file)
        pages[url] = page
        check(page.canonical == url, f"Wrong self-canonical: {url}")
        check(page.lang == TAGS[lang], f"Wrong article language: {url}")
        check("noindex" not in page.meta.get("robots", ""), f"Published article is noindex: {url}")
        check(bool(page.title.strip() and page.meta.get("description", "").strip()), f"Missing title or description: {url}")
        check(page.meta.get("twitter:title") == page.title, f"Twitter title mismatch: {url}")
        check(page.alts.get(TAGS[lang]) == url, f"Missing self hreflang: {url}")
        if "en" in page.alts:
            check(page.alts.get("x-default") == page.alts["en"], f"Wrong x-default: {url}")
        data = next((v for v in page.jsonld if v.get("@type") == "BlogPosting"), {})
        check(data.get("url") == url and data.get("@id") == url + "#article", f"Missing article identity: {url}")
        check(data.get("mainEntityOfPage", {}).get("@id") == url, f"Wrong mainEntityOfPage: {url}")
        check(data.get("inLanguage") == page.lang and data.get("description") == page.meta.get("description"), f"Schema metadata mismatch: {url}")
        check(data.get("datePublished") == page.meta.get("article:published_time") and bool(data.get("datePublished")), f"Publication date mismatch: {url}")
        check(data.get("publisher", {}).get("@id") == OWNER_ID, f"Wrong publisher: {url}")
        check(data.get("isPartOf", {}).get("@id") == SITE_ID, f"Wrong website identity: {url}")
        author = data.get("author", {})
        check(author.get("name") == page.meta.get("author"), f"Author mismatch: {url}")
        if author.get("@id") == OWNER_ID:
            check(f"{BASE}/{lang}/about/" in page.author_links, f"Missing visible author link: {url}")
        check(len(page.related) <= 3 and len(set(page.related)) == len(page.related), f"Duplicate/excess recommendations: {url}")
        for href in page.related:
            check(bool(href and href.startswith(f"{BASE}/{lang}/posts/") and SITE + href != url), f"Wrong related article: {url} -> {href}")
        ids = [id for id, href in page.topic_links]
        check(2 <= len(ids) <= 5 and len(set(ids)) == len(ids) and all(id in taxonomy for id in ids), f"Missing or invalid article topics: {url}")
        if all(id in taxonomy for id in ids):
            check(data.get("keywords") == [taxonomy[id]["copy"][lang]["label"] for id in ids], f"Localized topic schema mismatch: {url}")
            check([x.get("url") for x in data.get("about", [])] == [f"{SITE}{BASE}/{lang}/topics/{id}/" for id in ids], f"Topic entity links mismatch: {url}")
        for id, href in page.topic_links:
            check(href == f"{BASE}/{lang}/topics/{id}/", f"Wrong topic link: {url} -> {href}")
            topic_routes.setdefault(SITE + str(href), set()).add(url)
        lastmod, alts = entries.get(url, (None, {}))
        check(lastmod == data.get("dateModified") and bool(lastmod), f"Missing article sitemap or freshness mismatch: {url}")
        check(alts == page.alts, f"HTML and sitemap language annotations differ: {url}")

check(set(pages) == set(entries), "Article sitemap and rendered article URL sets differ")
for url, page in pages.items():
    for lang, target in page.alts.items():
        if lang == "x-default": continue
        other = pages.get(target)
        check(other is not None and other.alts == page.alts, f"Nonreciprocal hreflang: {url} -> {target}")
        if other is not None:
            check([id for id, _ in other.topic_links] == [id for id, _ in page.topic_links], f"Topics differ across translations: {url} -> {target}")
    for href in page.related:
        check(SITE + str(href) in pages, f"Broken recommendation: {url} -> {href}")

hub_pages = {}
for lang in LANGS:
    directory = ROOT / lang / "topics"
    check((directory / "index.html").is_file(), f"Missing topic directory: {lang}")
    for file in directory.glob("*/index.html"):
        hub = Page(file)
        url = page_url(file)
        hub_pages[url] = hub
        id = file.parent.name
        check(id in taxonomy, f"Unknown topic route: {url}")
        expected = topic_routes.get(url, set())
        actual = [SITE + str(href) for href in hub.topic_articles]
        check(bool(expected) and set(actual) == expected and len(actual) == len(set(actual)), f"Wrong or duplicate hub membership: {url}")
        check(hub.canonical == url and hub.lang == TAGS[lang], f"Topic canonical or language mismatch: {url}")
        indexable = len(expected) >= 5
        check(("noindex" not in hub.meta.get("robots", "")) == indexable, f"Thin topic indexability mismatch: {url}")
        check((url in topic_sitemap) == indexable, f"Topic sitemap eligibility mismatch: {url}")
        if indexable:
            data = next((v for v in hub.jsonld if v.get("@type") == "CollectionPage"), {})
            check(data.get("url") == url and data.get("name") == taxonomy[id]["copy"][lang]["label"], f"Missing or inconsistent topic schema: {url}")
            check([x.get("url") for x in data.get("mainEntity", {}).get("itemListElement", [])] == actual, f"Topic ItemList mismatch: {url}")
            check(hub.alts == topic_sitemap.get(url), f"Topic HTML/sitemap hreflang mismatch: {url}")
check(set(hub_pages) == set(topic_routes), "Topic hubs and article assignments differ")
check(set(topic_sitemap) == {url for url, posts in topic_routes.items() if len(posts) >= 5}, "Topic sitemap coverage differs")
for url, hub in hub_pages.items():
    for lang, target in hub.alts.items():
        if lang == "x-default": continue
        other = hub_pages.get(target)
        check(other is not None and other.alts == hub.alts, f"Nonreciprocal topic hreflang: {url} -> {target}")

for lang in LANGS:
    home = Page(ROOT / lang / "index.html")
    profile = Page(ROOT / lang / "about/index.html")
    website = next((v for v in home.jsonld if v.get("@type") == "WebSite"), {})
    person = next((v.get("mainEntity", {}) for v in profile.jsonld if v.get("@type") == "ProfilePage"), {})
    check(website.get("@id") == SITE_ID, f"Missing website identity: {lang}")
    check(person.get("@id") == OWNER_ID, f"Missing author profile: {lang}")
    check(home.title != "Toward Less — C.S Chánh Niệm", f"Generic home title: {lang}")
    for route in ("search/index.html", "style-guide/index.html"):
        check("noindex" in Page(ROOT / lang / route).meta.get("robots", ""), f"Private utility page indexable: {lang}/{route}")

for file in ROOT.glob("sitemap*.xml"):
    doc = ET.parse(file).getroot()
    for loc in doc.findall("sm:url/sm:loc", NS):
        url = loc.text or ""
        path = urlsplit(url).path
        check(path.rstrip("/") != BASE, f"Noindex language selector in {file.name}")
        if url in hub_pages:
            check(url in topic_sitemap, f"Thin topic in sitemap: {url}")
            check(file.name == "sitemap-topics.xml", f"Duplicate topic sitemap route: {url}")
        check(not re.search(r"/(?:search|style-guide|404)(?:/|\.html)?$", path), f"Utility route in {file.name}: {url}")

if errors:
    raise SystemExit("SEO validation failed:\n" + "\n".join(errors[:100]))
print(f"PASS: {len(pages)} article identities, topic assignments, {len(hub_pages)} localized hubs ({len(topic_sitemap)} indexable), exact sitemaps, reciprocal hreflang, related links and {len(LANGS)} author profiles.")
