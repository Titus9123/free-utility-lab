#!/usr/bin/env python3
"""Shorten overlong titles and meta descriptions on sitemap HTML pages."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from seo_common import decode_text, encode_attr, encode_text, local_path_for_url, sitemap_urls

ROOT = Path(__file__).resolve().parents[1]
TITLE_LIMIT = 60
META_LIMIT = 160
META_TARGET_MIN = 140
META_TARGET_MAX = 155
BRAND_SUFFIXES = (
    " | Free Utility Lab",
    " — Free Utility Lab",
    " - Free Utility Lab",
    " – Free Utility Lab",
)
KEEP_BRAND_PAGES = {
    "tools/index.html",
    "printable-templates/index.html",
    "finance-tools/index.html",
    "meal-planning-tools/index.html",
    "moving-tools/index.html",
    "ai-tools/index.html",
}

TITLE_RE = re.compile(r"(<title\b[^>]*>)(.*?)(</title>)", re.IGNORECASE | re.DOTALL)
META_TAG_RE = re.compile(r"<meta\b[^>]*>", re.IGNORECASE)


def _attr(tag: str, name: str) -> str | None:
    match = re.search(rf"""\b{name}\s*=\s*(['"])(.*?)\1""", tag, flags=re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(2)
    return None


def _set_attr(tag: str, name: str, value: str) -> str:
    pattern = re.compile(rf"""(\b{name}\s*=\s*)(['"])(.*?)(\2)""", flags=re.IGNORECASE | re.DOTALL)
    if pattern.search(tag):
        return pattern.sub(lambda match: f"{match.group(1)}{match.group(2)}{encode_attr(value)}{match.group(2)}", tag, count=1)
    return tag


def _truncate_words(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    clipped = text[:limit].rstrip(" ,;:|-—–")
    if " " in clipped:
        clipped = clipped.rsplit(" ", 1)[0]
    return clipped.rstrip(" ,;:|-—–")


def shorten_title(title: str, keep_brand: bool = False) -> str:
    text = decode_text(title)
    if len(text) <= TITLE_LIMIT:
        return text

    candidate = text
    for suffix in BRAND_SUFFIXES:
        if candidate.endswith(suffix):
            stripped = candidate[: -len(suffix)].rstrip()
            if stripped:
                candidate = stripped
            break

    if len(candidate) > TITLE_LIMIT:
        for separator in (" — ", " – ", " | ", " - "):
            if separator in candidate:
                head = candidate.split(separator, 1)[0].strip()
                if 20 <= len(head) <= TITLE_LIMIT:
                    candidate = head
                    break

    if len(candidate) > TITLE_LIMIT:
        candidate = _truncate_words(candidate, TITLE_LIMIT)

    if keep_brand and "Free Utility Lab" not in candidate:
        branded = f"{candidate} | Free Utility Lab"
        if len(branded) <= TITLE_LIMIT:
            candidate = branded
        else:
            room = TITLE_LIMIT - len(" | Free Utility Lab")
            candidate = f"{_truncate_words(candidate, room)} | Free Utility Lab"
    return candidate


def shorten_meta(description: str) -> str:
    text = decode_text(description)
    if len(text) <= META_LIMIT:
        return text

    window = text[:META_TARGET_MAX]
    sentence_end = max(window.rfind(". "), window.rfind("! "), window.rfind("? "))
    if sentence_end >= META_TARGET_MIN - 1:
        return window[: sentence_end + 1].strip()

    clipped = _truncate_words(text, META_TARGET_MAX)
    if len(clipped) < META_TARGET_MIN:
        clipped = _truncate_words(text, META_TARGET_MAX)
    if clipped and clipped[-1] not in ".!?":
        if len(clipped) < META_TARGET_MAX:
            clipped = clipped.rstrip(" ,;:") + "."
        else:
            clipped = _truncate_words(clipped, META_TARGET_MAX - 1).rstrip(" ,;:") + "."
    return clipped


def _replace_title(html_text: str, new_title: str) -> str:
    def replacer(match: re.Match[str]) -> str:
        return f"{match.group(1)}{encode_text(new_title)}{match.group(3)}"

    return TITLE_RE.sub(replacer, html_text, count=1)


def _meta_key(tag: str) -> str | None:
    name = _attr(tag, "name")
    prop = _attr(tag, "property")
    key = (name or prop or "").strip().lower()
    return key or None


def _update_matching_metas(html_text: str, mapping: dict[str, str]) -> str:
    def replacer(match: re.Match[str]) -> str:
        tag = match.group(0)
        key = _meta_key(tag)
        if key in mapping:
            return _set_attr(tag, "content", mapping[key])
        return tag

    return META_TAG_RE.sub(replacer, html_text)


def process_html(html_text: str, local_path: str) -> tuple[str, list[str]]:
    changes: list[str] = []
    title_match = TITLE_RE.search(html_text)
    current_title = decode_text(title_match.group(2)) if title_match else ""
    new_title = shorten_title(current_title, keep_brand=local_path in KEEP_BRAND_PAGES) if current_title else ""

    description = ""
    og_title = ""
    og_description = ""
    twitter_title = ""
    twitter_description = ""
    for tag in META_TAG_RE.findall(html_text):
        key = _meta_key(tag)
        content = decode_text(_attr(tag, "content") or "")
        if key == "description":
            description = content
        elif key == "og:title":
            og_title = content
        elif key == "og:description":
            og_description = content
        elif key == "twitter:title":
            twitter_title = content
        elif key == "twitter:description":
            twitter_description = content

    new_description = shorten_meta(description) if description else ""
    meta_updates: dict[str, str] = {}

    if current_title and new_title != current_title:
        html_text = _replace_title(html_text, new_title)
        changes.append(f"title {len(current_title)}->{len(new_title)}")
        if og_title:
            shortened_og = shorten_title(og_title, keep_brand=False)
            if len(decode_text(og_title)) > TITLE_LIMIT or og_title == current_title:
                meta_updates["og:title"] = shortened_og if len(decode_text(og_title)) > TITLE_LIMIT else new_title
        if twitter_title:
            shortened_tw = shorten_title(twitter_title, keep_brand=False)
            if len(decode_text(twitter_title)) > TITLE_LIMIT or twitter_title == current_title:
                meta_updates["twitter:title"] = shortened_tw if len(decode_text(twitter_title)) > TITLE_LIMIT else new_title
    else:
        if og_title and len(og_title) > TITLE_LIMIT:
            meta_updates["og:title"] = shorten_title(og_title)
            changes.append(f"og:title {len(og_title)}->{len(meta_updates['og:title'])}")
        if twitter_title and len(twitter_title) > TITLE_LIMIT:
            meta_updates["twitter:title"] = shorten_title(twitter_title)
            changes.append(f"twitter:title {len(twitter_title)}->{len(meta_updates['twitter:title'])}")

    if description and new_description != description:
        meta_updates["description"] = new_description
        changes.append(f"description {len(description)}->{len(new_description)}")
        if og_description:
            meta_updates["og:description"] = shorten_meta(og_description) if len(og_description) > META_LIMIT else new_description
        if twitter_description:
            meta_updates["twitter:description"] = (
                shorten_meta(twitter_description) if len(twitter_description) > META_LIMIT else new_description
            )
    else:
        if og_description and len(og_description) > META_LIMIT:
            meta_updates["og:description"] = shorten_meta(og_description)
            changes.append(f"og:description {len(og_description)}->{len(meta_updates['og:description'])}")
        if twitter_description and len(twitter_description) > META_LIMIT:
            meta_updates["twitter:description"] = shorten_meta(twitter_description)
            changes.append(
                f"twitter:description {len(twitter_description)}->{len(meta_updates['twitter:description'])}"
            )

    if meta_updates:
        html_text = _update_matching_metas(html_text, meta_updates)
        if current_title and new_title != current_title and "og:title" in meta_updates:
            changes.append("og/twitter title synced")
        if description and new_description != description and (
            "og:description" in meta_updates or "twitter:description" in meta_updates
        ):
            changes.append("og/twitter description synced")
    return html_text, changes


def run(site_root: Path, sitemap_path: Path) -> int:
    changed_pages = 0
    scanned = 0
    for url in sitemap_urls(sitemap_path):
        local_path = local_path_for_url(url)
        page = site_root / local_path
        if not page.exists():
            print(f"skip missing {local_path}")
            continue
        scanned += 1
        original = page.read_text(encoding="utf-8")
        updated, changes = process_html(original, local_path)
        if changes and updated != original:
            page.write_text(updated, encoding="utf-8")
            changed_pages += 1
            print(f"{local_path}: {', '.join(changes)}")
    print(f"Meta pass complete: scanned {scanned} pages, updated {changed_pages}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Shorten overlong titles and meta descriptions.")
    parser.add_argument("--sitemap", default="sitemap.xml")
    parser.add_argument("--site-root", default=str(ROOT))
    args = parser.parse_args()
    site_root = Path(args.site_root)
    sitemap_path = Path(args.sitemap)
    if not sitemap_path.is_absolute():
        sitemap_path = site_root / sitemap_path
    return run(site_root, sitemap_path)


if __name__ == "__main__":
    raise SystemExit(main())
