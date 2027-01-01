#!/usr/bin/env python3
"""Validate that sitemap.xml maps to local static HTML pages."""

from __future__ import annotations

import argparse
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

BASE_PATH = "/"
INTENTIONAL_EXCLUSIONS = {
    "privacy-policy.html",
    "terms/index.html",
}


class SitemapValidationResult:
    def __init__(
        self,
        errors: list[str],
        url_count: int,
        local_html_count: int,
        warnings: list[str] | None = None,
    ) -> None:
        self.errors = errors
        self.url_count = url_count
        self.local_html_count = local_html_count
        self.warnings = warnings or []

    @property
    def ok(self) -> bool:
        return not self.errors


def _local_path_for_url(url: str) -> str:
    parsed = urlparse(url)
    path = parsed.path
    if not path.startswith(BASE_PATH):
        return ""
    relative = path[len(BASE_PATH) :]
    if not relative:
        return "index.html"
    if relative.endswith("/"):
        return f"{relative}index.html"
    return relative


def _local_html_files(site_root: Path) -> set[str]:
    ignored_parts = {".git", ".pytest_cache", "tests", "scripts", "docs", "data", "__pycache__"}
    files: set[str] = set()
    for path in site_root.rglob("*.html"):
        relative = path.relative_to(site_root)
        if any(part in ignored_parts for part in relative.parts):
            continue
        files.add(relative.as_posix())
    return files


def _sitemap_urls(sitemap_path: Path) -> list[str]:
    root = ET.fromstring(sitemap_path.read_text(encoding="utf-8"))
    namespace = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    urls = []
    for loc in root.iter(f"{namespace}loc"):
        if loc.text:
            urls.append(loc.text.strip())
    if not urls:
        for loc in root.iter("loc"):
            if loc.text:
                urls.append(loc.text.strip())
    return urls


def _is_verification_file(local_path: str) -> bool:
    name = Path(local_path).name.lower()
    return name.startswith("google") and name.endswith(".html")


def _has_noindex(site_root: Path, local_path: str) -> bool:
    page = site_root / local_path
    if not page.exists():
        return False
    html = page.read_text(encoding="utf-8", errors="replace")
    for match in re.finditer(r"<meta\b[^>]*>", html, flags=re.IGNORECASE):
        tag = match.group(0)
        if not re.search(r"""\bname\s*=\s*['"]robots['"]""", tag, flags=re.IGNORECASE):
            continue
        content = re.search(r"""\bcontent\s*=\s*['"]([^'"]*)['"]""", tag, flags=re.IGNORECASE)
        if content and "noindex" in content.group(1).lower():
            return True
    return False


def _is_intentional_exclusion(site_root: Path, local_path: str) -> bool:
    if local_path in INTENTIONAL_EXCLUSIONS:
        return True
    if _is_verification_file(local_path):
        return True
    return _has_noindex(site_root, local_path)


def validate_sitemap(sitemap_path: Path | str, site_root: Path | str = Path(".")) -> SitemapValidationResult:
    sitemap_path = Path(sitemap_path)
    site_root = Path(site_root)
    errors: list[str] = []
    warnings: list[str] = []

    try:
        urls = _sitemap_urls(sitemap_path)
    except FileNotFoundError:
        return SitemapValidationResult([f"missing sitemap: {sitemap_path}"], 0, len(_local_html_files(site_root)))
    except ET.ParseError as exc:
        return SitemapValidationResult([f"invalid sitemap XML: {exc}"], 0, len(_local_html_files(site_root)))

    if len(urls) != len(set(urls)):
        errors.append("sitemap contains duplicate URLs")

    local_html = _local_html_files(site_root)
    sitemap_local_paths = {_local_path_for_url(url) for url in urls}
    sitemap_local_paths.discard("")

    for url in urls:
        local_path = _local_path_for_url(url)
        if not local_path:
            errors.append(f"URL outside current base path: {url}")
            continue
        if local_path not in local_html:
            errors.append(f"missing local html for sitemap URL: {url} -> {local_path}")

    missing_from_sitemap = sorted(local_html - sitemap_local_paths)
    unexpected_missing = [
        path for path in missing_from_sitemap if not _is_intentional_exclusion(site_root, path)
    ]
    if unexpected_missing:
        sample = ", ".join(unexpected_missing[:10])
        warnings.append(
            f"indexable local HTML missing from sitemap ({len(unexpected_missing)}): {sample}"
        )

    return SitemapValidationResult(
        errors=errors,
        url_count=len(urls),
        local_html_count=len(local_html),
        warnings=warnings,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate sitemap.xml against local HTML files.")
    parser.add_argument("sitemap", nargs="?", default="sitemap.xml")
    parser.add_argument("--site-root", default=".")
    args = parser.parse_args()
    result = validate_sitemap(args.sitemap, site_root=args.site_root)
    for warning in result.warnings:
        print(f"warning: {warning}")
    if not result.ok:
        for error in result.errors:
            print(error)
        return 1
    print(f"Sitemap OK: {result.url_count} URLs, {result.local_html_count} local HTML files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
