#!/usr/bin/env python3
"""Inject a default Open Graph image on indexable Free Utility Lab pages."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from seo_common import (
    OG_DEFAULT_URL,
    is_custom_og_image,
    is_logo_image,
    iter_site_html,
    local_path_for_url,
    robots_noindex,
    sitemap_urls,
)

ROOT = Path(__file__).resolve().parents[1]
META_TAG_RE = re.compile(r"<meta\b[^>]*>", re.IGNORECASE)
HEAD_CLOSE_RE = re.compile(r"</head>", re.IGNORECASE)

OG_TAGS = (
    f'<meta property="og:image" content="{OG_DEFAULT_URL}">',
    '<meta property="og:image:width" content="1200">',
    '<meta property="og:image:height" content="630">',
    '<meta name="twitter:card" content="summary_large_image">',
    f'<meta name="twitter:image" content="{OG_DEFAULT_URL}">',
)


def _attr(tag: str, name: str) -> str | None:
    match = re.search(rf"""\b{name}\s*=\s*(['"])(.*?)\1""", tag, flags=re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(2)
    return None


def _meta_key(tag: str) -> str | None:
    name = _attr(tag, "name")
    prop = _attr(tag, "property")
    key = (name or prop or "").strip().lower()
    return key or None


def _set_content(tag: str, value: str) -> str:
    pattern = re.compile(r"""(\bcontent\s*=\s*)(['"])(.*?)(\2)""", flags=re.IGNORECASE | re.DOTALL)
    if pattern.search(tag):
        return pattern.sub(lambda match: f"{match.group(1)}{match.group(2)}{value}{match.group(2)}", tag, count=1)
    return tag[:-1] + f' content="{value}">'


def _collect_meta(html_text: str) -> dict[str, str]:
    found: dict[str, str] = {}
    for tag in META_TAG_RE.findall(html_text):
        key = _meta_key(tag)
        content = _attr(tag, "content")
        if key and content is not None and key not in found:
            found[key] = content
    return found


def inject_html(html_text: str) -> tuple[str, bool]:
    metas = _collect_meta(html_text)
    og_image = metas.get("og:image", "")
    twitter_image = metas.get("twitter:image", "")
    if is_custom_og_image(og_image):
        return html_text, False

    changed = False

    def replace_tag(match: re.Match[str]) -> str:
        nonlocal changed
        tag = match.group(0)
        key = _meta_key(tag)
        content = _attr(tag, "content") or ""
        if key == "og:image" and (not content or is_logo_image(content) or content == OG_DEFAULT_URL):
            if content != OG_DEFAULT_URL:
                changed = True
                return _set_content(tag, OG_DEFAULT_URL)
        if key == "twitter:image" and (not content or is_logo_image(content) or content == OG_DEFAULT_URL):
            if content != OG_DEFAULT_URL:
                changed = True
                return _set_content(tag, OG_DEFAULT_URL)
        if key == "twitter:card" and content.strip().lower() != "summary_large_image":
            changed = True
            return _set_content(tag, "summary_large_image")
        return tag

    html_text = META_TAG_RE.sub(replace_tag, html_text)
    metas = _collect_meta(html_text)
    missing: list[str] = []
    if "og:image" not in metas:
        missing.append(OG_TAGS[0])
    if "og:image:width" not in metas:
        missing.append(OG_TAGS[1])
    if "og:image:height" not in metas:
        missing.append(OG_TAGS[2])
    if "twitter:card" not in metas:
        missing.append(OG_TAGS[3])
    if "twitter:image" not in metas:
        missing.append(OG_TAGS[4])
    if missing:
        block = "\n  ".join(missing)
        if HEAD_CLOSE_RE.search(html_text):
            html_text = HEAD_CLOSE_RE.sub(f"  {block}\n</head>", html_text, count=1)
            changed = True
        else:
            return html_text, False
    elif og_image and (is_logo_image(og_image) or og_image == OG_DEFAULT_URL):
        # Ensure width/height exist even when og:image was rewritten in place.
        extras = []
        if "og:image:width" not in metas:
            extras.append(OG_TAGS[1])
        if "og:image:height" not in metas:
            extras.append(OG_TAGS[2])
        if extras and HEAD_CLOSE_RE.search(html_text):
            html_text = HEAD_CLOSE_RE.sub("  " + "\n  ".join(extras) + "\n</head>", html_text, count=1)
            changed = True
    return html_text, changed


def target_pages(site_root: Path, sitemap_path: Path) -> list[Path]:
    pages: dict[str, Path] = {}
    for url in sitemap_urls(sitemap_path):
        local = local_path_for_url(url)
        path = site_root / local
        if path.exists():
            pages[local] = path
    for path in iter_site_html(site_root):
        relative = path.relative_to(site_root).as_posix()
        if relative.startswith("google") and relative.endswith(".html"):
            continue
        html_text = path.read_text(encoding="utf-8")
        if robots_noindex(html_text):
            continue
        pages[relative] = path
    return [pages[key] for key in sorted(pages)]


def run(site_root: Path, sitemap_path: Path) -> int:
    updated = 0
    scanned = 0
    for page in target_pages(site_root, sitemap_path):
        scanned += 1
        original = page.read_text(encoding="utf-8")
        rewritten, changed = inject_html(original)
        if changed and rewritten != original:
            page.write_text(rewritten, encoding="utf-8")
            updated += 1
    print(f"OG image inject complete: scanned {scanned} pages, updated {updated}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Inject default OG/Twitter images.")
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
