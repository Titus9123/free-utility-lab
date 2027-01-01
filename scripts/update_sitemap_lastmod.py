#!/usr/bin/env python3
"""Refresh sitemap.xml lastmod values from git history without changing the URL set."""

from __future__ import annotations

import argparse
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from seo_common import SITEMAP_NS, local_path_for_url

ROOT = Path(__file__).resolve().parents[1]


def lastmod_for_html(local_html_path: str | Path, site_root: Path | None = None) -> str:
    """Return YYYY-MM-DD for the latest git commit that touched a local HTML file."""
    site_root = Path(site_root) if site_root is not None else ROOT
    relative = Path(local_html_path).as_posix()
    completed = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", relative],
        cwd=site_root,
        check=False,
        capture_output=True,
        text=True,
    )
    value = (completed.stdout or "").strip()
    if value:
        return value
    target = site_root / relative
    if target.exists():
        from datetime import datetime, timezone

        return datetime.fromtimestamp(target.stat().st_mtime, tz=timezone.utc).strftime("%Y-%m-%d")
    return ""


def _parse_entries(sitemap_path: Path) -> list[dict[str, str]]:
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    entries: list[dict[str, str]] = []
    for url_el in list(root):
        if not url_el.tag.endswith("url"):
            continue
        loc = ""
        lastmod = ""
        priority = ""
        extras: dict[str, str] = {}
        for child in list(url_el):
            tag = child.tag.split("}")[-1]
            text = (child.text or "").strip()
            if tag == "loc":
                loc = text
            elif tag == "lastmod":
                lastmod = text
            elif tag == "priority":
                priority = text
            elif text:
                extras[tag] = text
        if loc:
            entries.append({"loc": loc, "lastmod": lastmod, "priority": priority, **extras})
    return entries


def render_sitemap(entries: list[dict[str, str]]) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for entry in entries:
        parts = [f"<loc>{entry['loc']}</loc>"]
        if entry.get("lastmod"):
            parts.append(f"<lastmod>{entry['lastmod']}</lastmod>")
        if entry.get("priority"):
            parts.append(f"<priority>{entry['priority']}</priority>")
        for key, value in entry.items():
            if key in {"loc", "lastmod", "priority"}:
                continue
            parts.append(f"<{key}>{value}</{key}>")
        lines.append("  <url>" + "".join(parts) + "</url>")
    lines.append("</urlset>")
    lines.append("")
    return "\n".join(lines)


def update_sitemap_lastmod(sitemap_path: Path, site_root: Path) -> tuple[int, int]:
    entries = _parse_entries(sitemap_path)
    updated = 0
    for entry in entries:
        local_path = local_path_for_url(entry["loc"])
        lastmod = lastmod_for_html(local_path, site_root=site_root)
        if lastmod and lastmod != entry.get("lastmod"):
            entry["lastmod"] = lastmod
            updated += 1
        elif lastmod:
            entry["lastmod"] = lastmod
    entries.sort(key=lambda item: item["loc"])
    sitemap_path.write_text(render_sitemap(entries), encoding="utf-8")
    return len(entries), updated


def main() -> int:
    parser = argparse.ArgumentParser(description="Refresh sitemap lastmod dates from git log.")
    parser.add_argument("--sitemap", default="sitemap.xml")
    parser.add_argument("--site-root", default=str(ROOT))
    args = parser.parse_args()
    site_root = Path(args.site_root)
    sitemap_path = Path(args.sitemap)
    if not sitemap_path.is_absolute():
        sitemap_path = site_root / sitemap_path
    total, updated = update_sitemap_lastmod(sitemap_path, site_root)
    print(f"Sitemap lastmod refreshed: {total} URLs, {updated} dates changed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
