#!/usr/bin/env python3
"""Sanity checks on the built site. Run after `hugo --gc --minify`:

    python3 tools/check_site.py

Checks
  1. every internal link and #anchor points to something that exists;
  2. every old wiki URL in docs/url-map.csv that has a new_url actually redirects there;
  3. every page has a unique <title> and a meta description.
Exits non-zero if anything fails. Uses only the Python standard library.
"""

import csv
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
SAFE_ALIAS = re.compile(r"[/A-Za-z0-9_\-.,():']+")  # keep in sync with wiki_aliases() in migrate.py

if not PUB.exists():
    sys.exit("public/ not found: run `hugo --gc --minify` first")

base = ""
home = (PUB / "index.html").read_text(errors="replace")
m = re.search(r'<link rel="?canonical"? href="?([^"\s>]+)', home)
if m:
    base = m.group(1).rstrip("/")

files = list(PUB.rglob("*.html"))
ids, redirects = {}, {}
for f in files:
    s = f.read_text(errors="replace")
    ids[f] = {unquote(x) for x in re.findall(r'\bid="?([^"\s>]+)', s)}
    r = re.search(r'http-equiv="?refresh"?\s+content="?0;\s*url=([^"\s>]+)', s)
    if r:
        redirects[f] = html.unescape(r.group(1))

problems = []
has_index = (PUB / "pagefind" / "pagefind-ui.js").exists()
if not has_index:
    problems.append("no search index: run `.venv/bin/python -m pagefind --site public` after the Hugo build")


def target_of(url, page):
    if base and url.startswith(base):
        url = url[len(base):] or "/"
    p = urlparse(url)
    path = unquote(p.path)
    t = PUB / path.lstrip("/")
    if t.is_dir() or path.endswith("/"):
        t = t / "index.html"
    return t, unquote(p.fragment)


# 1. links
titles, descs = Counter(), 0
for f in files:
    if f in redirects:
        continue
    s = f.read_text(errors="replace")
    t = re.search(r"<title>(.*?)</title>", s)
    titles[t.group(1) if t else None] += 1
    if not re.search(r'<meta name="?description"? content=', s):
        problems.append(f"no meta description: {f.relative_to(PUB)}")
    for blk in re.findall(r'<script type="?application/ld\+json"?>(.*?)</script>', s, re.S):
        try:
            json.loads(blk)
        except ValueError as e:
            problems.append(f"invalid JSON-LD in {f.relative_to(PUB)}: {e}")
    for u in re.findall(r'(?:href|src)="?([^"\s>]+)', s):
        u = html.unescape(u)
        if u.startswith("#"):
            if len(u) > 1 and unquote(u[1:]) not in ids[f]:
                problems.append(f"broken anchor {u} in {f.relative_to(PUB)}")
            continue
        if not (u.startswith("/") or (base and u.startswith(base))):
            continue
        tgt, frag = target_of(u, f)
        if not has_index and "/pagefind/" in u:
            continue  # reported once above
        if not tgt.exists():
            problems.append(f"broken link {u} in {f.relative_to(PUB)}")
        elif frag and tgt.suffix == ".html" and frag not in ids.get(tgt, set()):
            problems.append(f"broken anchor {u} in {f.relative_to(PUB)}")
for t, n in titles.items():
    if n > 1:
        problems.append(f"{n} pages share the title {t!r}")

# 2. old wiki URLs
ok = skipped = 0
with (ROOT / "docs" / "url-map.csv").open(encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        if not row["new_url"]:
            continue
        if not SAFE_ALIAS.fullmatch(row["old_url"]):
            skipped += 1
            continue
        f = PUB / row["old_url"].lstrip("/") / "index.html"
        if f not in redirects:
            problems.append(f"no redirect for {row['old_url']} (expected -> {row['new_url']})")
            continue
        got, _ = target_of(redirects[f], f)
        want, _ = target_of(row["new_url"], f)
        if got != want:
            problems.append(f"{row['old_url']} redirects to {redirects[f]}, url-map says {row['new_url']}")
        else:
            ok += 1

print(f"{len(files) - len(redirects)} pages, {len(redirects)} redirect pages")
print(f"old wiki URLs: {ok} redirect correctly, {skipped} cannot be redirected (unsafe characters)")
for p in problems:
    print("FAIL", p)
print("OK" if not problems else f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)
