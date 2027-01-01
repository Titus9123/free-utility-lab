#!/usr/bin/env python3
"""Add missing WebApplication and BreadcrumbList JSON-LD on calculator tool pages."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from seo_common import SITE_ORIGIN, decode_text

ROOT = Path(__file__).resolve().parents[1]
TITLE_RE = re.compile(r"<title\b[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)
HEAD_CLOSE_RE = re.compile(r"</head>", re.IGNORECASE)
META_TAG_RE = re.compile(r"<meta\b[^>]*>", re.IGNORECASE)


def _attr(tag: str, name: str) -> str | None:
    match = re.search(rf"""\b{name}\s*=\s*(['"])(.*?)\1""", tag, flags=re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(2)
    return None


def _description(html_text: str) -> str:
    for tag in META_TAG_RE.findall(html_text):
        name = (_attr(tag, "name") or "").lower()
        if name == "description":
            return decode_text(_attr(tag, "content") or "")
    return ""


def _canonical(html_text: str, slug: str) -> str:
    match = re.search(r"""<link\b[^>]*rel=['"]canonical['"][^>]*>""", html_text, flags=re.IGNORECASE)
    if match:
        href = _attr(match.group(0), "href")
        if href:
            return href
    return f"{SITE_ORIGIN}/calculators/{slug}/"


def _has_type(html_text: str, schema_type: str) -> bool:
    return bool(re.search(rf'"@type"\s*:\s*"{schema_type}"', html_text))


def _script(payload: dict) -> str:
    return '<script type="application/ld+json">\n  ' + json.dumps(payload, ensure_ascii=False) + "\n  </script>"


def inject_calculator_page(html_text: str, slug: str) -> tuple[str, list[str]]:
    changes: list[str] = []
    title_match = TITLE_RE.search(html_text)
    title = decode_text(title_match.group(1)) if title_match else slug.replace("-", " ").title()
    description = _description(html_text) or title
    url = _canonical(html_text, slug)
    blocks: list[str] = []

    if not _has_type(html_text, "WebApplication"):
        blocks.append(
            _script(
                {
                    "@context": "https://schema.org",
                    "@type": "WebApplication",
                    "name": title,
                    "url": url,
                    "description": description,
                    "applicationCategory": "FinanceApplication",
                    "operatingSystem": "Any",
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                    "publisher": {
                        "@type": "Organization",
                        "name": "Free Utility Lab",
                        "url": f"{SITE_ORIGIN}/",
                    },
                }
            )
        )
        changes.append("WebApplication")

    if not _has_type(html_text, "BreadcrumbList"):
        blocks.append(
            _script(
                {
                    "@context": "https://schema.org",
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Free Utility Lab", "item": f"{SITE_ORIGIN}/"},
                        {
                            "@type": "ListItem",
                            "position": 2,
                            "name": "Calculators",
                            "item": f"{SITE_ORIGIN}/calculators/",
                        },
                        {"@type": "ListItem", "position": 3, "name": title, "item": url},
                    ],
                }
            )
        )
        changes.append("BreadcrumbList")

    if not blocks:
        return html_text, changes
    insertion = "\n  ".join(blocks) + "\n"
    if not HEAD_CLOSE_RE.search(html_text):
        return html_text, []
    return HEAD_CLOSE_RE.sub(insertion + "</head>", html_text, count=1), changes


def run(site_root: Path) -> int:
    calc_root = site_root / "calculators"
    updated = 0
    scanned = 0
    for page in sorted(calc_root.glob("*/index.html")):
        scanned += 1
        original = page.read_text(encoding="utf-8")
        rewritten, changes = inject_calculator_page(original, page.parent.name)
        if changes and rewritten != original:
            page.write_text(rewritten, encoding="utf-8")
            updated += 1
            print(f"{page.relative_to(site_root).as_posix()}: added {', '.join(changes)}")
    print(f"Schema inject complete: scanned {scanned} calculator pages, updated {updated}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Inject missing calculator JSON-LD.")
    parser.add_argument("--site-root", default=str(ROOT))
    args = parser.parse_args()
    return run(Path(args.site_root))


if __name__ == "__main__":
    raise SystemExit(main())
