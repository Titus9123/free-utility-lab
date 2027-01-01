#!/usr/bin/env python3
"""Shared helpers for Free Utility Lab SEO scripts."""

from __future__ import annotations

import html
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

SITE_ORIGIN = "https://freeutilitylab.com"
SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
IGNORED_HTML_PARTS = {".git", ".pytest_cache", "tests", "scripts", "docs", "data", "__pycache__"}
LOGO_IMAGE_MARKERS = ("/images/logo.png", "/images/logo.webp", "/images/logo-sm.png", "/images/logo-sm.webp")
OG_DEFAULT_PATH = "/images/og-default.png"
OG_DEFAULT_URL = f"{SITE_ORIGIN}{OG_DEFAULT_PATH}"


def local_path_for_url(url: str) -> str:
    parsed = urlparse(url)
    path = parsed.path or "/"
    relative = path[1:] if path.startswith("/") else path
    if not relative:
        return "index.html"
    if relative.endswith("/"):
        return f"{relative}index.html"
    return relative


def url_for_local_path(local_path: str) -> str:
    normalized = local_path.replace("\\", "/").lstrip("./")
    if normalized in {"", "index.html"}:
        return f"{SITE_ORIGIN}/"
    if normalized.endswith("/index.html"):
        return f"{SITE_ORIGIN}/{normalized[: -len('index.html')]}"
    if normalized.endswith(".html"):
        return f"{SITE_ORIGIN}/{normalized}"
    if normalized.endswith("/"):
        return f"{SITE_ORIGIN}/{normalized}"
    return f"{SITE_ORIGIN}/{normalized}/"


def sitemap_urls(sitemap_path: Path) -> list[str]:
    root = ET.fromstring(sitemap_path.read_text(encoding="utf-8"))
    urls: list[str] = []
    for loc in root.iter(f"{SITEMAP_NS}loc"):
        if loc.text:
            urls.append(loc.text.strip())
    if not urls:
        for loc in root.iter("loc"):
            if loc.text:
                urls.append(loc.text.strip())
    return urls


def iter_site_html(site_root: Path) -> list[Path]:
    files: list[Path] = []
    for path in site_root.rglob("*.html"):
        relative = path.relative_to(site_root)
        if any(part in IGNORED_HTML_PARTS for part in relative.parts):
            continue
        files.append(path)
    return sorted(files)


def robots_noindex(html_text: str) -> bool:
    for match in re.finditer(r"<meta\b[^>]*>", html_text, flags=re.IGNORECASE):
        tag = match.group(0)
        if not re.search(r"""\bname\s*=\s*['"]robots['"]""", tag, flags=re.IGNORECASE):
            continue
        content = re.search(r"""\bcontent\s*=\s*['"]([^'"]*)['"]""", tag, flags=re.IGNORECASE)
        if content and "noindex" in content.group(1).lower():
            return True
    return False


def decode_text(value: str) -> str:
    return html.unescape(re.sub(r"\s+", " ", value)).strip()


def encode_text(value: str) -> str:
    return html.escape(value, quote=False)


def encode_attr(value: str) -> str:
    return html.escape(value, quote=True)


def is_logo_image(url: str) -> bool:
    lowered = url.strip().lower()
    return any(marker in lowered for marker in LOGO_IMAGE_MARKERS)


def is_custom_og_image(url: str) -> bool:
    cleaned = url.strip()
    if not cleaned:
        return False
    if is_logo_image(cleaned):
        return False
    if cleaned.rstrip("/").endswith(OG_DEFAULT_PATH):
        return False
    return True
