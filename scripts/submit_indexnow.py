#!/usr/bin/env python3
"""Send newly changed Toward Less URLs to IndexNow after Pages deploys."""
from __future__ import annotations

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ENDPOINT = "https://api.indexnow.org/indexnow"
LANGS = {
    "en", "vi", "zh", "hi", "es", "ar", "fr", "bn", "pt", "id",
    "ur", "ja", "ko", "th", "ms", "ru", "mr", "fa",
}
KEY_RE = re.compile(r"^[A-Za-z0-9-]{8,128}$")
SLUG_RE = re.compile(r"^[a-z][a-z0-9-]*$")
MAX_URLS = 10_000


def git_show(revision: str, path: str) -> str | None:
    if not revision:
        return None
    result = subprocess.run(
        ["git", "show", f"{revision}:{path}"],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return result.stdout if result.returncode == 0 else None


def frontmatter(text: str) -> dict[str, str] | None:
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\n|$)", text, re.S)
    if not match:
        return None
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        row = re.match(r"^([A-Za-z][A-Za-z0-9]*):\s*(.*?)\s*$", line)
        if row:
            fields[row.group(1)] = row.group(2).strip().strip('"').strip("'")
    return fields


def published_route(text: str, site_url: str) -> str | None:
    fields = frontmatter(text)
    if not fields or fields.get("draft", "false").lower() == "true":
        return None
    lang = fields.get("lang", "")
    slug = fields.get("slug", "")
    if lang not in LANGS or not SLUG_RE.fullmatch(slug):
        return None
    raw_date = fields.get("pubDatetime", "")
    try:
        published_at = datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
    except ValueError:
        return None
    if published_at.tzinfo is None or published_at > datetime.now(timezone.utc):
        return None
    return urljoin(site_url, f"{lang}/posts/{slug}/")


def belongs_to_site(url: str, site_url: str) -> bool:
    target = urlsplit(url)
    base = urlsplit(site_url)
    base_path = base.path.rstrip("/") + "/"
    return (
        target.scheme == "https"
        and target.netloc.casefold() == base.netloc.casefold()
        and target.path.startswith(base_path)
        and not target.query
        and not target.fragment
    )


def fetch_text(url: str, timeout: int = 30) -> str:
    request = Request(url, headers={"User-Agent": "toward-less-indexnow/1.0"})
    with urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8")


def sitemap_urls(site_url: str) -> list[str]:
    pending = [
        urljoin(site_url, "sitemap.xml"),
        urljoin(site_url, "sitemap-index.xml"),
    ]
    seen_maps: set[str] = set()
    found: set[str] = set()
    while pending:
        sitemap = pending.pop()
        if sitemap in seen_maps:
            continue
        if not belongs_to_site(sitemap, site_url):
            raise RuntimeError(f"Refusing off-site sitemap URL: {sitemap}")
        seen_maps.add(sitemap)
        root = ET.fromstring(fetch_text(sitemap))
        root_name = root.tag.rsplit("}", 1)[-1]
        if root_name not in {"sitemapindex", "urlset"}:
            raise RuntimeError(f"Unexpected sitemap root element in {sitemap}")
        for item in root:
            loc = next(
                (child.text.strip() for child in item
                 if child.tag.rsplit("}", 1)[-1] == "loc" and child.text),
                None,
            )
            if not loc:
                continue
            if root_name == "sitemapindex":
                pending.append(loc)
            elif belongs_to_site(loc, site_url):
                found.add(loc)
    return sorted(found)


def submit(urls: list[str], host: str, key: str, key_location: str) -> None:
    for start in range(0, len(urls), MAX_URLS):
        batch = urls[start:start + MAX_URLS]
        payload = json.dumps({
            "host": host,
            "key": key,
            "keyLocation": key_location,
            "urlList": batch,
        }).encode("utf-8")
        request = Request(
            ENDPOINT,
            data=payload,
            headers={
                "Content-Type": "application/json; charset=utf-8",
                "Accept": "application/json",
                "User-Agent": "toward-less-indexnow/1.0",
            },
            method="POST",
        )
        for attempt in range(4):
            try:
                with urlopen(request, timeout=30) as response:
                    status = response.status
                    detail = response.read().decode("utf-8", errors="replace")
                if status not in {200, 202}:
                    raise RuntimeError(
                        f"IndexNow returned HTTP {status}: {detail[:500]}"
                    )
                state = "accepted; key validation may still be pending" if status == 202 else "accepted"
                print(f"IndexNow {state}: {len(batch)} URL(s), HTTP {status}.")
                break
            except HTTPError as error:
                detail = error.read().decode("utf-8", errors="replace")
                if error.code in {429, 500, 502, 503, 504} and attempt < 3:
                    time.sleep((2, 5, 10)[attempt])
                    continue
                raise RuntimeError(
                    f"IndexNow returned HTTP {error.code}: {detail[:500]}"
                ) from error
            except URLError as error:
                if attempt < 3:
                    time.sleep((2, 5, 10)[attempt])
                    continue
                raise RuntimeError(f"IndexNow request failed: {error.reason}") from error


def main() -> int:
    site_url = os.environ.get("SITE_URL", "").strip()
    if not site_url:
        raise RuntimeError("The successful Pages deployment did not provide SITE_URL.")
    if not site_url.endswith("/"):
        site_url += "/"
    base = urlsplit(site_url)
    if base.scheme != "https" or not base.netloc or base.query or base.fragment:
        raise RuntimeError(f"Unexpected Pages deployment URL: {site_url}")

    key_file = os.environ["INDEXNOW_KEY_FILE"]
    if not re.fullmatch(r"[A-Za-z0-9-]{8,128}\.txt", key_file):
        raise RuntimeError("INDEXNOW_KEY_FILE must be a plain IndexNow key filename.")
    key_path = Path("public") / key_file
    if not key_path.is_file():
        raise RuntimeError(f"IndexNow public key file is missing: {key_path}")
    key = key_path.read_text(encoding="utf-8").strip()
    if not KEY_RE.fullmatch(key) or key_file != f"{key}.txt":
        raise RuntimeError("IndexNow key filename and public key contents do not match.")

    key_location = urljoin(site_url, key_file)
    if not belongs_to_site(key_location, site_url):
        raise RuntimeError("IndexNow key location is outside the deployed project path.")
    deployed_key = fetch_text(key_location).strip()
    if deployed_key != key:
        raise RuntimeError("The deployed IndexNow key file does not match the repository.")

    base_sha = os.environ.get("BASE_SHA", "").strip()
    head_sha = os.environ.get("HEAD_SHA", "").strip()
    full_refresh = os.environ.get("FULL_REFRESH", "").strip().lower() == "true"
    bootstrap = not base_sha or set(base_sha) == {"0"}
    if base_sha and set(base_sha) != {"0"}:
        bootstrap = git_show(base_sha, f"public/{key_file}") is None

    if full_refresh:
        urls = sitemap_urls(site_url)
        print(f"Manual full refresh: collected {len(urls)} sitemap URL(s).")
    elif bootstrap:
        urls = sitemap_urls(site_url)
        print(f"First key deployment: collected {len(urls)} sitemap URL(s) once.")
    elif not base_sha or not head_sha or base_sha == head_sha:
        print("No push range to inspect; IndexNow submission skipped.")
        return 0
    else:
        changed = subprocess.run(
            ["git", "diff", "--name-only", base_sha, head_sha, "--", "src/content/posts"],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        ).stdout.splitlines()
        urls_set: set[str] = set()
        for path in changed:
            if not path.endswith((".md", ".mdx")):
                continue
            for revision in (base_sha, head_sha):
                content = git_show(revision, path)
                if content is not None:
                    route = published_route(content, site_url)
                    if route:
                        urls_set.add(route)
        urls = sorted(urls_set)
        if not urls:
            print("No published article URLs changed; IndexNow submission skipped.")
            return 0
        print(f"Changed article files: {len(changed)}; notifying {len(urls)} URL(s).")

    urls = sorted({url for url in urls if belongs_to_site(url, site_url)})
    if not urls:
        print("No in-scope URLs to submit.")
        return 0

    submit(urls, base.netloc, key, key_location)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"IndexNow notification failed: {error}", file=sys.stderr)
        raise SystemExit(1)
