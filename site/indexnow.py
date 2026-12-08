#!/usr/bin/env python3
"""Tell IndexNow engines (Bing, Yandex, Seznam, Naver and others) which pages changed, after a merge goes live.

    python3 site/indexnow.py                      every URL in website/sitemap.xml
    python3 site/indexnow.py --since 2026-12-08   only URLs whose <lastmod> is on or after that date
    python3 site/indexnow.py URL [URL ...]        just these URLs
    add --dry-run to print the list without sending it

The key lives in INDEXNOW_KEY in site/content/firm.py, and the build serves it at /<key>.txt. Run this only against the
live domain, after the merge has deployed, because the engines fetch the key file before they accept a submission.
Google does not read IndexNow; it reads the sitemap and Search Console.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import firm  # noqa: E402

ENDPOINT = "https://api.indexnow.org/indexnow"
HOST = firm.ORIGIN.split("//", 1)[1]


def sitemap_urls(since=None):
    xml = open(os.path.join(os.path.dirname(HERE), "website", "sitemap.xml"), encoding="utf-8").read()
    rows = re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", xml)
    return [u for u, d in rows if not since or d >= since]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--since", help="only sitemap URLs with lastmod on or after this YYYY-MM-DD date")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    urls = a.urls or sitemap_urls(a.since)
    bad = [u for u in urls if not u.startswith(firm.ORIGIN + "/")]
    if bad:
        sys.exit(f"not on {firm.ORIGIN}: {bad[:3]}")
    print(f"{len(urls)} URLs")
    if a.dry_run or not urls:
        print("\n".join(urls))
        return
    key_url = f"{firm.ORIGIN}/{firm.INDEXNOW_KEY}.txt"
    try:
        live = urllib.request.urlopen(key_url, timeout=30).read().decode().strip()
    except urllib.error.URLError as e:
        sys.exit(f"key file not reachable at {key_url}: {e}. Merge and wait for the deploy first.")
    if live != firm.INDEXNOW_KEY:
        sys.exit(f"key file at {key_url} does not match INDEXNOW_KEY")
    for i in range(0, len(urls), 10000):
        body = json.dumps({"host": HOST, "key": firm.INDEXNOW_KEY, "keyLocation": key_url, "urlList": urls[i:i + 10000]}).encode()
        req = urllib.request.Request(ENDPOINT, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                print("IndexNow answered", r.status, "(200 or 202 means accepted)")
        except urllib.error.HTTPError as e:
            sys.exit(f"IndexNow answered {e.code}: {e.read().decode(errors='replace')[:300]}")


if __name__ == "__main__":
    main()
