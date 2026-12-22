#!/usr/bin/env python3
"""Import newsletter issues that are in a later static copy of the wiki but not yet on the site.

The site was migrated from the 27 October 2026 backup (TC11-offline/). The static copy of
10 December 2026 (_backups/iapr-tc11-static-copy.zip) has two more issues, October and
November 2026. This script converts such issues with the same functions as migrate.py, so
they look exactly like the migrated ones.

Usage (from the project root):
    unzip -q _backups/iapr-tc11-static-copy.zip -x '__MACOSX/*' -d /some/folder
    .venv/bin/python tools/import_newsletters.py /some/folder/iapr-tc11-static-copy

It only adds issues that have no file in content/newsletters/ yet, copies their plain-text
version to static/mediawiki/images/, and adds them to docs/url-map.csv. The pages it writes
are NOT in tools/generated-files.txt, so re-running migrate.py does not delete them.
Needs TC11-offline/ (migrate.py loads it on import).
"""

import csv
import json
import re
import shutil
import sys
import urllib.parse as up
from pathlib import Path

copy_dir = Path(sys.argv[1]).resolve()
sys.argv = sys.argv[:1]  # migrate.py reads its own source folder from argv
sys.path.insert(0, str(Path(__file__).resolve().parent))
import migrate as m  # noqa: E402  (runs migrate's set-up, not its main())
from bs4 import BeautifulSoup  # noqa: E402

WIKI = "http://www.iapr-tc11.org/mediawiki/"
manifest = json.loads((copy_dir / "download-manifest.json").read_text(encoding="utf-8"))
local_to_url = {v["path"]: url for url, v in manifest.items() if v["status"] == "200"}

old_pid_by_title = {p["title"]: pid for pid, p in m.pages.items() if p["ns"] in (0, 4)}
file_to_old_asset = {name: asset for asset, name in m.asset_to_file.items()}


def title_of(url):
    return up.unquote(url.split("/index.php/", 1)[1]).replace("_", " ")


issues = {}  # fake pid -> (year, month, title, local html path)
for url, v in manifest.items():
    if "/index.php/" not in url or v["status"] != "200":
        continue
    t = title_of(url)
    mm = re.fullmatch(r"IAPR TC11 Newsletter (\d{4}) (\d{2})", t)
    if not mm or t in old_pid_by_title:
        continue
    y, mo = int(mm.group(1)), int(mm.group(2))
    if (m.CONTENT / "newsletters" / f"{y}-{mo:02d}.md").exists():
        continue
    issues[900000 + y * 100 + mo] = (y, mo, t, v["path"])
new_pid_by_title = {t: pid for pid, (_, _, t, _) in issues.items()}


def to_old_markup(soup):
    """The wiki was upgraded (MediaWiki 1.46, Bootstrap 5) after the October backup. Turn the new
    markup back into the old one, which migrate.py's clean-up functions expect."""
    for item in soup.select("div.accordion-item"):  # newsletter sections
        item["class"] = ["panel"]
        head = item.find(class_="accordion-header")
        if head:
            head.name, head["class"] = "h4", ["panel-title"]
            del head["id"]
        body = item.find(class_="accordion-body")
        if body:
            body["class"] = ["panel-body"]
    for wrap in soup.select("div.mw-heading"):  # <div class="mw-heading"><h2 id=...>
        h = wrap.find(["h1", "h2", "h3", "h4", "h5", "h6"])
        if h is not None and h.get("id"):
            span = soup.new_tag("span", attrs={"class": "mw-headline", "id": h["id"]})
            for child in list(h.contents):
                span.append(child.extract())
            h.append(span)
            del h["id"]
        wrap.unwrap()
    for a in soup.select("a.mw-file-description"):  # image linked to its file page
        a["class"] = ["image"]
    for a in soup.find_all("a", href=True):  # the upgraded wiki escapes "&" two or three times
        a["href"] = re.sub(r"&(amp;)+", "&", a["href"])


def to_snapshot_html(html):
    """Rewrite the copy's markup and local links into the form migrate.py understands."""
    soup = BeautifulSoup(html, "html.parser")
    to_old_markup(soup)
    for tag, attr in (("a", "href"), ("img", "src")):
        for el in soup.find_all(tag):
            v = el.get(attr)
            if not v or v.startswith(("#", "mailto:")):
                continue
            path, _, anchor = v.partition("#")
            if v.startswith(("http:", "https:")):
                url = path if path.startswith(WIKI) else None  # absolute link to a wiki page
            else:
                url = local_to_url.get(path[3:] if path.startswith("../") else "pages/" + path)
            if url is None:
                continue
            anchor = "#" + anchor if anchor else ""
            if "/index.php/" in url:
                t = title_of(url)
                if t.startswith("File:"):
                    name = t[5:].replace(" ", "_")
                    el[attr] = "../" + file_to_old_asset[name] if name in file_to_old_asset else m.FILES_URL + name
                elif t in new_pid_by_title:
                    pid = new_pid_by_title[t]
                    el[attr] = m.url_for_path(m.PAGE_MAP[pid][0]) + anchor
                elif t in old_pid_by_title:
                    el[attr] = f"../pages/{old_pid_by_title[t]}.html{anchor}"
                else:
                    el[attr] = url + anchor  # leave unknown wiki pages pointing at the old site
            elif "/mediawiki/images/" in url:
                name = up.unquote(url.rsplit("/", 1)[1])
                orig = re.sub(r"^(?:page\d+-)?\d+px-", "", name)  # thumbnail -> uploaded original
                if name in file_to_old_asset:
                    el[attr] = "../" + file_to_old_asset[name]
                elif orig in file_to_old_asset:
                    el[attr] = "../" + file_to_old_asset[orig]
                else:
                    el[attr] = m.FILES_URL + name
    return str(soup)


work = m.ROOT / "tools" / ".import-tmp"
work.mkdir(exist_ok=True)
rows = []
try:
    for pid, (y, mo, t, rel) in sorted(issues.items()):
        m.PAGE_MAP[pid] = (f"newsletters/{y}-{mo:02d}.md", f"Newsletter, {m.MONTHS[mo - 1]} {y}")
    for pid, (y, mo, t, rel) in sorted(issues.items()):
        src = work / f"{pid}.html"
        src.write_text(to_snapshot_html((copy_dir / rel).read_text(encoding="utf-8")), encoding="utf-8")
        m.pages[pid] = {"pageid": pid, "ns": 0, "title": t, "file": str(src)}
        extra = {"date": f"{y}-{mo:02d}-01"}
        txt = f"Newsletter_{y}_{mo:02d}.txt"
        txt_url = WIKI + "images/" + txt
        if txt_url in manifest and manifest[txt_url]["status"] == "200":
            shutil.copyfile(copy_dir / manifest[txt_url]["path"], m.FILES_DIR / txt)
            extra["plaintext"] = m.FILES_URL + txt
        m.convert(pid, extra, m.strip_newsletter_header)
        path = m.PAGE_MAP[pid][0]
        rows.append(["", t, "/mediawiki/index.php/" + t.replace(" ", "_"), m.url_for_path(path),
                     "migrated (static copy 2026-12-10)", "content/" + path])
        print("added", path)
finally:
    shutil.rmtree(work, ignore_errors=True)

if rows:
    with (m.ROOT / "docs" / "url-map.csv").open("a", newline="", encoding="utf-8") as fh:
        csv.writer(fh, lineterminator="\r\n").writerows(rows)
for k, v in m.report.items():
    if k.startswith(("unresolved", "other relative")):
        print(f"{k}:", *sorted(set(v)), sep="\n  ")
if not rows:
    print("nothing to add")
