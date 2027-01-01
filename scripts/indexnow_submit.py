#!/usr/bin/env python3
"""Submit Free Utility Lab URLs to IndexNow."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

from seo_common import SITE_ORIGIN, local_path_for_url, sitemap_urls, url_for_local_path

ROOT = Path(__file__).resolve().parents[1]
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
INDEXNOW_HOST = "freeutilitylab.com"
INDEXNOW_KEY = "0382d79663e669e8abee80ab5d61432f"
INDEXNOW_KEY_LOCATION = f"{SITE_ORIGIN}/{INDEXNOW_KEY}.txt"
BATCH_SIZE = 10000


def _normalize_url(value: str) -> str:
    raw = value.strip()
    if not raw:
        return ""
    if raw.startswith("http://") or raw.startswith("https://"):
        parsed = urlparse(raw)
        path = parsed.path or "/"
        if path != "/" and path.endswith("/index.html"):
            path = path[: -len("index.html")]
        return f"{SITE_ORIGIN}{path if path.startswith('/') else '/' + path}"
    return url_for_local_path(raw)


def _urls_from_paths(paths: list[str]) -> list[str]:
    urls: list[str] = []
    seen: set[str] = set()
    for path in paths:
        url = _normalize_url(path)
        if url and url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


def _git_changed_html(diff_base: str, site_root: Path) -> list[str]:
    completed = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=ACMR", diff_base, "--", "*.html"],
        cwd=site_root,
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.strip() or f"git diff failed against {diff_base}")
    paths = []
    for line in completed.stdout.splitlines():
        relative = line.strip()
        if relative.endswith(".html"):
            paths.append(relative)
    return paths


def collect_urls(args: argparse.Namespace, site_root: Path) -> list[str]:
    if args.urls:
        return _urls_from_paths(args.urls)
    if args.changed_only:
        return _urls_from_paths(args.changed_only)
    if args.from_git:
        return _urls_from_paths(_git_changed_html(args.from_git, site_root))
    sitemap_path = Path(args.sitemap)
    if not sitemap_path.is_absolute():
        sitemap_path = site_root / sitemap_path
    urls = []
    seen: set[str] = set()
    for url in sitemap_urls(sitemap_path):
        local = local_path_for_url(url)
        if local and (site_root / local).exists() and url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


def _post_batch(url_list: list[str]) -> int:
    payload = {
        "host": INDEXNOW_HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": INDEXNOW_KEY_LOCATION,
        "urlList": url_list,
    }
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=body,
        method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            status = int(response.status)
            response.read()
            return status
    except urllib.error.HTTPError as exc:
        return int(exc.code)


def submit(urls: list[str], dry_run: bool) -> int:
    if not urls:
        print("IndexNow: 0 URLs, nothing to submit")
        return 0

    batches = [urls[index : index + BATCH_SIZE] for index in range(0, len(urls), BATCH_SIZE)]
    last_status = 0
    for batch_index, batch in enumerate(batches, start=1):
        if dry_run:
            print(f"DRY RUN batch {batch_index}/{len(batches)}: {len(batch)} URLs")
            for url in batch[:10]:
                print(f"  {url}")
            if len(batch) > 10:
                print(f"  ... {len(batch) - 10} more")
            last_status = 0
            continue
        last_status = _post_batch(batch)
        print(f"IndexNow status {last_status}: submitted {len(batch)} URLs")
        if last_status >= 400:
            return 1
    if dry_run:
        print(f"DRY RUN status {last_status}: {len(urls)} URLs")
    else:
        print(f"IndexNow complete: status {last_status}, {len(urls)} URLs")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Submit Free Utility Lab URLs to IndexNow.")
    parser.add_argument("--sitemap", default="sitemap.xml", help="Sitemap path used when no URL list is given")
    parser.add_argument("--urls", nargs="+", help="Explicit URLs or local HTML paths to submit")
    parser.add_argument("--changed-only", nargs="+", help="Local HTML paths whose URLs should be submitted")
    parser.add_argument("--from-git", metavar="DIFF_BASE", help="Submit URLs for HTML files changed vs this git ref")
    parser.add_argument("--limit", type=int, default=0, help="Submit at most N URLs")
    parser.add_argument("--dry-run", action="store_true", help="Print the submission without POSTing")
    parser.add_argument("--site-root", default=str(ROOT))
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    site_root = Path(args.site_root)
    try:
        urls = collect_urls(args, site_root)
    except (OSError, RuntimeError) as exc:
        print(f"IndexNow error: {exc}", file=sys.stderr)
        return 1
    if args.limit and args.limit > 0:
        urls = urls[: args.limit]
    return submit(urls, dry_run=args.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
