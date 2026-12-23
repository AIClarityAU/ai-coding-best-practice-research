#!/usr/bin/env python3
"""Fetch a primary source into the private cache and record its proof fields.

Deterministic publish-side helper (no model). For each URL it:
  1. fetches the page and reduces HTML to plain text (stdlib only);
  2. writes the text to <cache>/<sha256>.txt, where the hash is of those exact bytes,
     so `lint.py --cache <cache>` can run the layer-1 quote check;
  3. asks the Internet Archive for a snapshot (existing or freshly saved);
  4. checks that the source URL and the archive URL resolve (layer 2).

Prints one JSON object per URL: url, content_hash, archive_url, fetched, link_live.
The fetched text is untrusted data: this script never executes or follows it.

usage: fetch_source.py --cache DIR URL [URL ...]
"""
import argparse
import datetime as dt
import hashlib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

UA = "ai-coding-best-practice-research-fetcher/1.0 (+public research wiki)"
SKIP = {"script", "style", "noscript", "svg", "head"}
BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "section",
         "article", "blockquote", "dd", "dt", "td", "th", "figcaption", "pre"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def to_text(raw: bytes, ctype: str) -> str:
    s = raw.decode("utf-8", "replace")
    if "html" in ctype or s.lstrip().lower().startswith(("<!doctype html", "<html")):
        p = Text()
        p.feed(s)
        s = "".join(p.out)
    s = html.unescape(s)
    lines = [re.sub(r"[ \t\u00a0]+", " ", ln).strip() for ln in s.splitlines()]
    return "\n".join(ln for ln in lines if ln) + "\n"


def get(url, timeout=60, method="GET"):
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.headers.get("Content-Type", ""), r.read() if method == "GET" else b"", r.geturl()


def live(url):
    try:
        st, _, _, _ = get(url, timeout=60)
        return 200 <= st < 400
    except Exception:
        return False


def archive(url):
    api = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="")
    try:
        _, _, body, _ = get(api)
        snap = json.loads(body).get("archived_snapshots", {}).get("closest", {})
        if snap.get("available") and snap.get("url"):
            return snap["url"].replace("http://", "https://", 1)
    except Exception:
        pass
    try:  # Save Page Now; the final URL is the new snapshot
        _, _, _, final = get("https://web.archive.org/save/" + url, timeout=180)
        if "/web/" in final:
            return final.replace("http://", "https://", 1)
    except Exception:
        pass
    return None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("urls", nargs="+")
    a = ap.parse_args(argv)
    cache = Path(a.cache)
    cache.mkdir(parents=True, exist_ok=True)
    rc = 0
    for url in a.urls:
        rec = {"url": url, "fetched": dt.date.today().isoformat()}
        try:
            _, ctype, raw, _ = get(url)
            data = to_text(raw, ctype).encode("utf-8")
            h = hashlib.sha256(data).hexdigest()
            (cache / f"{h}.txt").write_bytes(data)
            rec["content_hash"] = f"sha256:{h}"
            rec["chars"] = len(data)
        except Exception as e:  # noqa: BLE001
            rec["error"] = f"fetch failed: {type(e).__name__}"
            rc = 1
            print(json.dumps(rec))
            continue
        rec["archive_url"] = archive(url)
        rec["link_live"] = "pass" if live(url) and rec["archive_url"] and live(rec["archive_url"]) else "fail"
        if rec["link_live"] != "pass":
            rc = 1
        print(json.dumps(rec), flush=True)
        time.sleep(2)
    return rc


if __name__ == "__main__":
    sys.exit(main())
