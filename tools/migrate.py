#!/usr/bin/env python3
"""One-off migration of the TC11 MediaWiki offline backup into Hugo content.

Usage (from the project root):
    .venv/bin/python tools/migrate.py [path/to/TC11-offline]

Writes:
    content/...                 generated Markdown pages (see PAGE_MAP below)
    static/mediawiki/images/    original uploads, under their original names, so
                                old deep links (www.iapr-tc11.org/mediawiki/images/X)
                                keep working if the domain is pointed at the new site
    tools/migration-report.txt  what was converted, skipped, deduplicated, and any
                                links that could not be resolved

Hand-written pages (home, about, officers, events index...) are NOT touched.
Re-running overwrites only the generated files listed in the report.
"""

import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

import yaml
from bs4 import BeautifulSoup, Comment, NavigableString
from markdownify import MarkdownConverter

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "TC11-offline"
CONTENT = ROOT / "content"
FILES_URL = "/mediawiki/images/"
FILES_DIR = ROOT / "static" / "mediawiki" / "images"
OLD_SITE = "http://www.iapr-tc11.org/mediawiki/index.php/"

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

# --------------------------------------------------------------------------
# Which wiki pages become which Hugo pages. pageid -> (content path, title)
# A title of None keeps the wiki title.
# --------------------------------------------------------------------------
PAGE_MAP = {
    # About
    39: ("about/research-areas.md", "Research Areas"),
    90: ("newsletters/opinion-corner-2010.md", "Opinion Corner: Conference Quality Control (2010)"),
    # Events
    230: ("events/history.md", "Conference History and Hosting Bids"),
    481: ("events/summer-school-guidelines.md", "Guidelines for Organising and Bidding to Host the Summer School"),
    33: ("events/archive/iwfhr-1.md", None),
    92: ("events/archive/icdar2003-award-ceremony.md", "ICDAR 2003 Award Ceremony"),
    102: ("events/archive/icdar2003-photos.md", "ICDAR 2003 Photos"),
    344: ("events/archive/icdar2011-doctoral-consortium.md", "ICDAR 2011 Doctoral Consortium"),
    492: ("events/archive/icdar2015-tc10-tc11-joint-meeting.md", "ICDAR 2015 TC10/TC11 Joint Meeting"),
    337: ("events/archive/icdar2015-hosting-bids.md", "Bids to Host ICDAR 2015"),
    485: ("events/archive/icdar2019-call-for-hosting.md", "Call for Proposals to Host ICDAR 2019"),
    523: ("events/archive/icdar2021-call-for-hosting.md", "Call for Proposals to Host ICDAR 2021"),
    389: ("events/das-discussions/_index.md", "DAS Discussion Groups"),
    390: ("events/das-discussions/information-extraction-2010.md", "Information Extraction (2010)"),
    391: ("events/das-discussions/camera-based-dia.md", "Camera-Based DIA"),
    396: ("events/das-discussions/datasets-and-benchmarks.md", "Datasets and Benchmarks"),
    471: ("events/das-discussions/datasets-benchmarks-competition-continuity.md", "Datasets, Benchmarks, Competition, and Continuity of Research"),
    472: ("events/das-discussions/das-2024.md", "DAS 2024"),
    473: ("events/das-discussions/information-extraction-2014.md", "Information Extraction (2014)"),
    502: ("events/das-discussions/systems-that-improve-with-use-2016.md", "Systems that Improve with Use (2016)"),
    # Datasets are a top-level section (/datasets/): they are what people search for most. Software
    # moved under Resources on 2026-12-22 (D14). See docs/MIGRATION.md, "URL scheme", before changing
    # any of these paths.
    22: ("datasets/_index.md", "Datasets"),
    307: ("datasets/by-topic.md", "Legacy Datasets by Topic"),
    297: ("datasets/by-venue.md", "Legacy Datasets by Journal / Conference"),
    236: ("datasets/das2010-special-session.md", "DAS 2010 Special Session on Contributed Datasets"),
    252: ("resources/software/_index.md", "Software"),
    41: ("resources/software/algoval.md", "Algoval"),
    232: ("resources/projects.md", "Projects"),
    233: ("resources/forums.md", "Forums"),
}

# Legacy dataset pages: pageid -> (short URL slug, kind, title override or None).
# Slugs are hand-picked from the dataset's own name/acronym, so they stay short and match what
# people search for. kind is one of: dataset, competition, ground-truth, task.
# Pages of kind dataset/competition get schema.org Dataset markup.
DATASETS = {
    253: ("hit-or3c", "dataset", None),
    258: ("ibn-sina", "dataset", None),
    269: ("iamondo", "dataset", None),
    276: ("cheminfty", "dataset", None),
    287: ("doclab-tables", "dataset", None),
    295: ("devanagari-characters", "dataset", None),
    301: ("kaist-scene-text", "dataset", None),
    333: ("shiraz-braille", "dataset", None),
    352: ("neocr", "dataset", None),
    375: ("svhn", "dataset", None),
    409: ("street-view-text", "dataset", None),
    416: ("msra-td500", "dataset", None),
    435: ("lrde-dbd", "dataset", None),
    438: ("phibd-2012", "dataset", None),
    449: ("cvl-database", "dataset", "CVL Database: Writer Retrieval, Writer Identification and Word Spotting"),
    324: ("icdar-2005-robust-reading", "competition", None),
    328: ("icdar-2003-robust-reading", "competition", None),
    383: ("sigcomp-2009", "competition", None),
    385: ("sigcomp-2011", "competition", None),
    399: ("4nsigcomp-2010", "competition", None),
    400: ("4nsigcomp-2012", "competition", None),
    418: ("crohme", "competition", None),
    270: ("iamondo-layout-transcription", "ground-truth", "IAMonDo: Hierarchical Layout and Full Transcription"),
    277: ("cheminfty-ground-truth", "ground-truth", "ChemInfty: Chemical Structure Ground Truth"),
    278: ("uw3-unlv-table-ground-truth", "ground-truth", None),
    288: ("doclab-wang-notation", "ground-truth", None),
    302: ("kaist-scene-text-ground-truth", "ground-truth",
          "KAIST Scene Text Ground Truth (Text Location, Segmentation and Recognition)"),
    436: ("lrde-dbd-text-line-ground-truth", "ground-truth", None),
    440: ("phibd-2012-binarized-images", "ground-truth", None),
    442: ("lrde-dbd-binarization-ground-truth", "ground-truth", None),
    445: ("lrde-dbd-ocr-ground-truth", "ground-truth", None),
    450: ("cvl-database-ground-truth", "ground-truth", None),
    254: ("hit-or3c-handwriting-recognition", "task", "Chinese Handwriting Recognition (HIT-OR3C)"),
    261: ("subword-character-discovery", "task", None),
    271: ("iamondo-text-non-text-distinction", "task", None),
    281: ("table-structure-recognition-benchmark", "task", None),
    289: ("web-table-interpretation", "task", None),
    296: ("devanagari-online-recognition", "task", None),
    305: ("kaist-scene-text-localisation", "task", None),
    306: ("kaist-scene-text-segmentation", "task", None),
    348: ("arabic-letter-block-recognition", "task", None),
    353: ("natural-scene-text-recognition", "task", None),
    441: ("phibd-2012-binarization", "task", None),
    443: ("lrde-dbd-binarization-evaluation", "task", None),
    444: ("lrde-dbd-ocr-evaluation", "task", None),
    451: ("cvl-writer-identification-word-spotting", "task", None),
}

# Hand-written meta descriptions for key pages where the first paragraph is a poor summary
# (a notice, an image caption, "click here"...). Other pages get one generated from their text.
DESCRIPTIONS = {
    22: "How to share datasets with the document analysis community through IAPR TC11, and the archive "
        "of datasets, ground truth and benchmark tasks from the TC11 wiki.",
    307: "Legacy TC11 datasets for document analysis and recognition, by topic: scene text, machine-printed, "
         "graphical, mixed-content and handwritten documents, plus software and tools.",
    297: "Legacy TC11 datasets for document analysis and recognition, grouped by the journal or conference "
         "where they first appeared.",
    236: "Datasets contributed to the DAS 2010 special session, the start of the TC11 dataset repository.",
    230: "History of ICDAR, ICFHR, IWFHR and DAS: past editions, winning bids to host them, and the guidelines "
         "for organising and bidding.",
    252: "Software for on-line and off-line handwriting recognition, OCR, pattern classification, information "
         "retrieval, linguistic post-processing and benchmarking.",
    39: "Research and engineering areas covered by IAPR TC11: document image processing, pen-based signal "
        "processing, character and handwriting recognition, document analysis and understanding.",
    389: "Reports of the discussion groups held at every DAS workshop (Document Analysis Systems) since 2010.",
    481: "Guidelines for organising and bidding to host the IAPR TC10/TC11 Summer School on Document Analysis.",
    418: "CROHME, the Competition on Recognition of Online Handwritten Mathematical Expressions: more than "
         "10,000 handwritten expressions with ground truth.",
    281: "Benchmark task for table spotting and table structure recognition on the UW3 and UNLV datasets.",
}

# Duplicates, redirects and old copies: links to these go to the canonical page.
LINK_ALIASES = {
    10: "/", 119: "/", 7: "/", 4: "/about/", 111: "/about/", 243: "/about/",
    320: "/newsletters/", 40: "/newsletters/", 112: "/newsletters/",
    216: 22, 115: 22, 245: 307, 246: 307, 21: 252, 114: 252, 113: 39,
    116: 90, 117: 41, 118: 92, 100: 92, 386: 385, 522: 523,
    272: 270,  # "Hierarchical Layout and Full Transcription": identical copy of the IAMonDo page
    229: "/resources/", 284: None, 285: None,
}

NEWSLETTER_EXCLUDE = {40, 90, 563, 514}  # archive index, opinion page, raw txt dump, empty page
ARCHIVE_PAGE = 40
OLD_ISSUES_FROM_YEAR = 2016  # archive-page sections from this year down are kept as the "earlier issues" list


def fix_wiki_date(s):
    """The wiki stores dates like 2013-008-24 (zero-padded to 3)."""
    m = re.match(r"(\d{4})-0*(\d{1,2})-0*(\d{1,2})", s.strip())
    if not m:
        return None
    y, mo, d = map(int, m.groups())
    if not (1 <= mo <= 12 and 1 <= d <= 31):
        return None
    return f"{y:04d}-{mo:02d}-{d:02d}"


def clean_id(s):
    return re.sub(r"[^A-Za-z0-9_-]", "_", s)


# --------------------------------------------------------------------------
# Manifest and file mapping
# --------------------------------------------------------------------------
manifest = json.loads((SRC / "manifest.json").read_text())
pages = {p["pageid"]: p for p in manifest["pages"]}
asset_to_file = {}       # "assets/<hash>.ext" -> original file name
file_title_to_name = {}  # "File:Foo bar.pdf" -> "Foo_bar.pdf"
for f in manifest["uploaded_files"]:
    local = manifest["assets"].get(f["url"])
    if local:
        asset_to_file[local] = f["name"]
    file_title_to_name[f["title"]] = f["name"]
# thumbnails -> the original they were scaled from
for url, local in manifest["assets"].items():
    m = re.search(r"/mediawiki/images/thumb/(?:[0-9a-f]/[0-9a-f]{2}/)?([^/]+)/[^/]+$", url)
    if m and local not in asset_to_file:
        asset_to_file[local] = m.group(1)

page_file_pages = {pid: file_title_to_name.get(p["title"])
                   for pid, p in pages.items() if p["ns"] == 6}

report = defaultdict(list)
GENERATED = []  # content paths written by this run (saved to tools/generated-files.txt)
GENERATED_LIST = ROOT / "tools" / "generated-files.txt"
URL_MAP = ROOT / "docs" / "url-map.csv"


def load(pid):
    return (SRC / pages[pid]["file"]).read_text(encoding="utf-8", errors="replace")


# --------------------------------------------------------------------------
# Decide newsletter pages (dedupe by the month printed in the issue itself)
# --------------------------------------------------------------------------
def newsletter_month(pid):
    soup = BeautifulSoup(load(pid), "html.parser")
    body = soup.find(id="mw-content-text")
    text = re.sub(r"\s+", " ", body.get_text(" ")) if body else ""
    # "October-November, 2017" is a combined issue: file it under its first month
    m = re.search(r"\b(" + "|".join(MONTHS) + r")(?:\s*[-–/]\s*(?:" + "|".join(MONTHS) + r"))?,?\s+(\d{4})\b",
                  text[:400])
    if m:
        return int(m.group(2)), MONTHS.index(m.group(1)) + 1, len(text)
    m = re.search(r"(\d{4})[ /_](\d{1,2})", pages[pid]["title"])
    if m:
        return int(m.group(1)), int(m.group(2)), len(text)
    return None, None, len(text)


issue_groups = defaultdict(list)
for pid, p in pages.items():
    if p["ns"] == 0 and "Newsletter" in p["title"] and pid not in NEWSLETTER_EXCLUDE:
        y, mo, n = newsletter_month(pid)
        if y is None:
            report["newsletter: no date found, skipped"].append(f"{pid} {p['title']}")
            continue
        issue_groups[(y, mo)].append((n, pid))

ISSUES = {}  # (y, m) -> canonical pid
for key, cands in issue_groups.items():
    cands.sort(reverse=True)
    ISSUES[key] = cands[0][1]
    for _, pid in cands[1:]:
        LINK_ALIASES[pid] = cands[0][1]
        report["newsletter duplicates (kept longest)"].append(
            f"{key[0]}-{key[1]:02d}: kept {cands[0][1]} '{pages[cands[0][1]]['title']}', "
            f"dropped {pid} '{pages[pid]['title']}'")
    PAGE_MAP[cands[0][1]] = (f"newsletters/{key[0]}-{key[1]:02d}.md",
                             f"Newsletter, {MONTHS[key[1] - 1]} {key[0]}")

for pid, (slug, kind, title) in DATASETS.items():
    PAGE_MAP[pid] = (f"datasets/{slug}.md", title)

# Wiki titles that should redirect to each migrated page: its own title plus its duplicates.
redirect_titles = defaultdict(list)


def canonical_pid(pid):
    seen = set()
    while pid in LINK_ALIASES and isinstance(LINK_ALIASES[pid], int) and pid not in seen:
        seen.add(pid)
        pid = LINK_ALIASES[pid]
    return pid


for pid, p in pages.items():
    if p["ns"] in (0, 4):
        target = canonical_pid(pid)
        if target in PAGE_MAP:
            redirect_titles[target].append(p["title"])


def url_for_path(path):
    path = path[:-3]
    if path.endswith("_index"):
        path = path[: -len("_index")]
    else:
        path += "/"
    return "/" + path


def url_for_page(pid, anchor=""):
    seen = set()
    while pid in LINK_ALIASES and pid not in seen and pid not in PAGE_MAP:
        seen.add(pid)
        target = LINK_ALIASES[pid]
        if target is None:
            return None
        if isinstance(target, str):
            return target + anchor
        pid = target
    if pid in PAGE_MAP:
        return url_for_path(PAGE_MAP[pid][0]) + anchor
    if pid in page_file_pages and page_file_pages[pid]:
        return FILES_URL + page_file_pages[pid]
    return None


# Plaintext versions of each issue, taken from the archive page.
plaintext_for = {}
arch = BeautifulSoup(load(ARCHIVE_PAGE), "html.parser")
for li in arch.select("#mw-content-text li"):
    web = li.find("a", href=re.compile(r"\.\./pages/\d+\.html"))
    txt = li.find("a", href=re.compile(r"\.\./assets/"))
    if web and txt:
        pid = int(re.search(r"(\d+)\.html", web["href"]).group(1))
        name = asset_to_file.get(txt["href"].replace("../", ""))
        if name:
            plaintext_for[pid] = FILES_URL + name


# --------------------------------------------------------------------------
# HTML clean-up
# --------------------------------------------------------------------------
def rewrite_links(body, pid):
    for tag, attr in (("a", "href"), ("img", "src")):
        for el in body.find_all(tag):
            v = el.get(attr)
            if not v:
                continue
            m = re.match(r"\.\./pages/(\d+)\.html(#.*)?$", v)
            if m:
                target = int(m.group(1))
                anchor = "#" + clean_id(m.group(2)[1:]) if m.group(2) else ""
                new = url_for_page(target, anchor)
                if new is None:
                    title = pages.get(target, {}).get("title", "?")
                    report["unresolved links (link removed, text kept)"].append(
                        f"on {pid} '{pages[pid]['title']}' -> {target} '{title}'")
                    el.unwrap() if tag == "a" else el.decompose()
                else:
                    el[attr] = new
                continue
            m = re.match(r"\.\./(assets/[^?#]+)", v)
            if m:
                name = asset_to_file.get(m.group(1))
                if name:
                    el[attr] = FILES_URL + name
                else:
                    report["unresolved assets (dropped)"].append(f"on {pid}: {v}")
                    el.unwrap() if tag == "a" else el.decompose()
                continue
            if v.startswith("#"):
                el[attr] = "#" + clean_id(v[1:])
            elif v.startswith("../"):
                report["other relative links (left as is)"].append(f"on {pid}: {v}")
            elif "127.0.0.1/mediawiki/index.php" in v:
                el[attr] = v.replace("http://127.0.0.1/mediawiki/index.php/", OLD_SITE)
    # an image wrapped in a link to its own file page: point the link at the file itself
    for a in body.find_all("a", class_="image"):
        img = a.find("img")
        if img and a.get("href", "").startswith("/") and not a["href"].startswith(FILES_URL):
            a["href"] = img.get("src", a["href"])


def extract_meta(body):
    meta = {}
    text = body.get_text(" ")
    for key, label in (("created", "Created"), ("lastmod", "Last updated")):
        m = re.search(label + r":\s*([\d-]{8,12})", text)
        if m and fix_wiki_date(m.group(1)):
            meta[key] = fix_wiki_date(m.group(1))
    # remove the small date tables / paragraphs that carried this information
    for el in body.find_all(["table", "p", "td", "div", "i", "small"]):
        if el.parent is None:
            continue
        t = re.sub(r"\s+", " ", el.get_text(" ")).strip()
        if re.fullmatch(r"(Created:\s*[\d-]+\s*)?(Last updated:\s*[\d-]+)?", t) and t:
            el.decompose()
    return meta


def remove_boilerplate(body):
    for el in body.select("#toc, .toc, .mw-editsection, script, style, noscript, .printfooter, .catlinks"):
        el.decompose()
    for c in body.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    for el in body.find_all(["p", "div", "small", "i"]):
        if el.parent is None:
            continue
        t = re.sub(r"\s+", " ", el.get_text(" ")).strip()
        if t.startswith("This page is editable only by TC11 Officers"):
            el.decompose()
        elif re.match(r"^(NOTICE: TC11 datasets will be soon moved|Datasets\s*->)", t) and len(t) < 260:
            el.decompose()  # breadcrumbs and an obsolete notice
    for tag in body.find_all(["center", "span", "font"]):
        if tag.name == "span" and tag.get("id") and not tag.get_text(strip=True):
            tag.decompose()
        else:
            tag.unwrap()


def unwrap_accordions(body):
    """Newsletter sections live in Bootstrap accordion panels: make them plain sections."""
    for panel in body.select("div.panel"):
        title = panel.select_one(".panel-title")
        content = panel.select_one(".panel-body")
        name = re.sub(r"\s+", " ", title.get_text(" ")).strip() if title else ""
        if name.lower() == "table of contents":
            panel.decompose()
            continue
        for h in content.find_all(["h1", "h2", "h3", "h4", "h5"]) if content else []:
            h.name = "h" + str(min(6, max(3, int(h.name[1]) + 1)))
        new = BeautifulSoup("", "html.parser")
        h2 = new.new_tag("h2", id=clean_id(name.replace(" ", "_")))
        h2.string = name
        panel.insert_before(h2)
        if content:
            for child in list(content.children):
                panel.insert_before(child.extract())
        panel.decompose()
    for el in body.select("div.panel-group"):
        el.unwrap()
    for p in body.find_all("p"):
        if "Click on the buttons below" in p.get_text():
            p.decompose()


def normalise_headings(body):
    hs = body.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])
    if not hs:
        return
    shift = 2 - min(int(h.name[1]) for h in hs)  # page title is h1; sections start at h2
    for h in hs:
        h.name = "h" + str(min(6, max(2, int(h.name[1]) + shift)))
        hl = h.find(class_="mw-headline")
        if hl and hl.get("id"):
            h["id"] = clean_id(hl["id"])
        elif not h.get("id") and h.get_text(strip=True):
            h["id"] = clean_id(h.get_text(" ", strip=True).replace(" ", "_"))  # MediaWiki-style anchor


def fix_pre(body):
    """Leading-space lines in wikitext become <pre>; most are not code. Keep only aligned text."""
    for pre in body.find_all("pre"):
        text = pre.get_text()
        if re.search(r"\S {3,}\S", text) or re.search(r"^[=\-]{5,}", text, re.M):
            continue
        p = BeautifulSoup("", "html.parser").new_tag("p")
        lines = [ln for ln in pre.decode_contents().strip("\n").split("\n")]
        for i, ln in enumerate(lines):
            for node in BeautifulSoup(ln, "html.parser").contents:
                p.append(node)
            if i < len(lines) - 1:
                p.append(BeautifulSoup("<br/>", "html.parser").br)
        pre.replace_with(p)


def merge_broken_paragraphs(body):
    """Text pasted from PDFs often has each line in its own <p>. Join obvious continuations."""
    for p in list(body.find_all("p")):
        if p.parent is None:
            continue
        nxt = p.find_next_sibling()
        while nxt is not None and nxt.name == "p":
            a = p.get_text().rstrip()
            b = nxt.get_text().lstrip()
            if a and b and a[-1] not in ".:!?)]\"" and b[0].islower():
                p.append(" ")
                for child in list(nxt.children):
                    p.append(child.extract())
                nxt.decompose()
                nxt = p.find_next_sibling()
            else:
                break


def drop_empty(body):
    for el in body.find_all(["p", "div"]):
        if el.parent is not None and not el.get_text(strip=True) and not el.find(["img", "table", "iframe", "video"]):
            el.decompose()
    for el in body.find_all(["div"]):
        if el.parent is not None and not el.attrs.get("style"):
            el.unwrap()


# --------------------------------------------------------------------------
# Markdown conversion
# --------------------------------------------------------------------------
def complex_table(el):
    return (el.find("table") is not None
            or el.find(attrs={"rowspan": True}) is not None
            or el.find(attrs={"colspan": True}) is not None
            or el.find(["ul", "ol", "pre", "img", "br"]) is not None
            or len(el.find_all("tr")) < 2)


def raw_html(el):
    for t in [el] + el.find_all(True):
        for attr in ("style", "class", "border", "cellpadding", "cellspacing", "bgcolor"):
            t.attrs.pop(attr, None)
    html = str(el)
    return "\n\n" + re.sub(r"\n\s*\n", "\n", html) + "\n\n"


class Converter(MarkdownConverter):
    def convert_hN(self, n, el, text, parent_tags):
        out = super().convert_hN(n, el, text, parent_tags)
        if el.get("id") and out.strip():
            out = out.rstrip("\n") + " {#" + el["id"] + "}\n\n"
        return out

    def convert_table(self, el, text, parent_tags):
        if complex_table(el):
            return raw_html(el)
        return super().convert_table(el, text, parent_tags)

    def convert_img(self, el, text, parent_tags):
        if el.get("width"):
            alt = (el.get("alt") or "").replace('"', "&quot;")
            return f'<img src="{el["src"]}" alt="{alt}" width="{el["width"]}">'
        return super().convert_img(el, text, parent_tags)

    def convert_a(self, el, text, parent_tags):
        href = el.get("href", "")
        if re.fullmatch(r"\[\d+\]", text.strip()) and href.startswith("http"):
            text = href  # MediaWiki "autonumber" external links
        if el.find("img") and el.get("href") == el.find("img").get("src"):
            return text  # image already shows the file; no need to wrap it in the same link
        return super().convert_a(el, text, parent_tags)


def to_markdown(body):
    md = Converter(heading_style="ATX", bullets="-", escape_underscores=False,
                   escape_misc=False, newline_style="backslash").convert(str(body))
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = re.sub(r"[ \t]+\n", "\n", md)
    return md.strip() + "\n"


def convert(pid, extra_front=None, body_filter=None):
    path, title = PAGE_MAP[pid]
    soup = BeautifulSoup(load(pid), "html.parser")
    body = soup.find(id="mw-content-text")
    body = body.find(class_="mw-parser-output") or body
    if body_filter:
        body_filter(body)
    remove_boilerplate(body)
    unwrap_accordions(body)
    meta = extract_meta(body)
    rewrite_links(body, pid)
    normalise_headings(body)
    fix_pre(body)
    merge_broken_paragraphs(body)
    drop_empty(body)

    old_title = pages[pid]["title"]
    front = {"title": title or old_title}
    if pid in DATASETS:
        front["kind"] = DATASETS[pid][1]
        front["legacy"] = True
    if path.startswith("newsletters/20"):
        front["description"] = newsletter_description(body, extra_front["date"])
    else:
        desc = DESCRIPTIONS.get(pid) or page_description(body)
        if desc:
            front["description"] = desc
    kw = page_keywords(body)
    if kw:
        front["keywords"] = kw
    front.update(meta)
    if extra_front:
        front.update(extra_front)
    front["wiki_title"] = old_title
    aliases = MOVED_FROM.get(pid, []) + wiki_aliases(redirect_titles.get(pid, [old_title]))
    if aliases:
        front["aliases"] = aliases

    out = CONTENT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=True, width=1000) + "---\n\n"
                   + to_markdown(body), encoding="utf-8")
    GENERATED.append(path)
    report["converted"].append(f"{pid:4} {path}  <-  {old_title}")


# Earlier addresses of pages on this site that moved after publication (see docs/MIGRATION.md,
# "URL change history"): pageid -> list of old paths that redirect to the page.
MOVED_FROM = {
    252: ["/software/"],
    41: ["/software/algoval/"],
}


def wiki_aliases(titles):
    """Old wiki URLs (/mediawiki/index.php/Title_With_Underscores) that redirect to this page.
    A '/' in a title was a path separator in the old URLs too, so it becomes a sub-folder here.
    Titles with characters whose URL encoding static hosting cannot match ('?', '&', ...) are skipped
    and listed in the migration report."""
    out = []
    for t in sorted(set(titles)):
        alias = "/mediawiki/index.php/" + t.replace(" ", "_")
        if re.fullmatch(r"[/A-Za-z0-9_\-.,():']+", alias):
            out.append(alias)
        else:
            report["wiki titles without a redirect (unsafe characters in URL)"].append(t)
    return out


def _plain(el):
    return re.sub(r"\s+", " ", el.get_text(" ")).replace(" ,", ",").replace(" .", ".").strip()


def _shorten(text, limit=155):
    text = text.strip()
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:-–")
    return cut + "…"


def _section_text(body, heading):
    for h in body.find_all(["h1", "h2", "h3", "h4"]):
        if _plain(h).lower() == heading:
            parts = []
            for sib in h.find_next_siblings():
                if sib.name in ("h1", "h2", "h3", "h4"):
                    break
                parts.append(_plain(sib))
            return " ".join(p for p in parts if p)
    return ""


def page_description(body):
    """Meta description: the page's 'Description' section if it has one, else its first real paragraph."""
    text = _section_text(body, "description")
    if len(text) < 40:
        text = ""
        for p in body.find_all("p"):
            t = _plain(p)
            if len(t) >= 60:
                text = t
                break
    return _shorten(text) if text else None


def page_keywords(body):
    text = _section_text(body, "keywords")
    if not text or len(text) > 300:
        return None
    return [k.strip(" .") for k in re.split(r"[,;]", text) if k.strip(" .")]


def newsletter_description(body, date):
    y, m = int(date[:4]), int(date[5:7])
    topics = [_plain(h) for h in body.find_all("h2")]
    topics = [t for t in topics if t and t.lower() not in ("message from the editor", "table of contents")]
    lead = f"IAPR TC11 newsletter, {MONTHS[m - 1]} {y}"
    return _shorten(lead + (": " + "; ".join(topics) if topics else "."))


def strip_newsletter_header(body):
    """Logo row, the 'September, 2026' heading and its rule: the template shows these."""
    for pre in body.find_all("pre", limit=2):
        if pre.find("img") and not pre.get_text(strip=True):
            pre.decompose()
    first_h = body.find(["h1", "h2"])
    if first_h and re.fullmatch(r"(" + "|".join(MONTHS) + r"),?\s+\d{4}", first_h.get_text(strip=True)):
        hr = first_h.find_next_sibling()
        first_h.decompose()
        if hr is not None and hr.name == "hr":
            hr.decompose()


def build_newsletter_index():
    """Keep the archive page's pre-2017 issue list (plaintext files) and its other sections."""
    soup = BeautifulSoup(load(ARCHIVE_PAGE), "html.parser")
    body = soup.find(id="mw-content-text")
    body = body.find(class_="mw-parser-output") or body
    start = None
    for h in body.find_all("h3"):
        hl = h.find(class_="mw-headline")
        if hl and hl.get_text(strip=True).isdigit() and int(hl.get_text(strip=True)) <= OLD_ISSUES_FROM_YEAR:
            start = h
            break
    keep = BeautifulSoup("<div></div>", "html.parser").div
    node = start
    while node is not None:
        nxt = node.next_sibling
        keep.append(node.extract())
        node = nxt
    remove_boilerplate(keep)
    rewrite_links(keep, ARCHIVE_PAGE)
    normalise_headings(keep)
    for h in keep.find_all(["h2", "h3", "h4"]):
        if re.fullmatch(r"\d{4}", h.get_text(strip=True)):
            h.name = "h3"
            ul = h.find_next_sibling()
            if ul is not None and ul.name == "ul":  # most recent issue first, as in the rest of the archive
                items = [li.extract() for li in ul.find_all("li", recursive=False)]
                for li in reversed(items):
                    ul.append(li)
    drop_empty(keep)
    front = {
        "title": "Newsletters",
        "description": "The monthly TC11 newsletter: deadlines, calls for papers, events and community news.",
        "aliases": ["/mediawiki/index.php/Newsletter_Archive", "/mediawiki/index.php/TC11:Newsletter_Archive"],
    }
    (CONTENT / "newsletters").mkdir(parents=True, exist_ok=True)
    (CONTENT / "newsletters" / "_index.md").write_text(
        "---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=True) + "---\n\n"
        + "## Earlier issues (2000–2016) {#earlier}\n\n"
        + "Issues before 2017 were distributed as plain-text email and are kept in that form.\n\n"
        + to_markdown(keep), encoding="utf-8")
    GENERATED.append("newsletters/_index.md")
    report["converted"].append(f"{ARCHIVE_PAGE:4} newsletters/_index.md (pre-2017 list)  <-  Newsletter Archive")


def copy_files():
    FILES_DIR.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in manifest["uploaded_files"]:
        local = manifest["assets"].get(f["url"])
        if local and (SRC / local).exists():
            shutil.copyfile(SRC / local, FILES_DIR / f["name"])
            n += 1
        else:
            report["uploads missing from backup"].append(f["name"])
    report["files"].append(f"{n} uploads copied to static/mediawiki/images/")


def remove_previous_output():
    """Delete what the previous run generated, so pages whose path changed leave no stale copy.
    Hand-written pages are never in this list."""
    if not GENERATED_LIST.exists():
        return
    for rel in GENERATED_LIST.read_text().split():
        f = CONTENT / rel
        if f.exists():
            f.unlink()
    for d in sorted(CONTENT.rglob("*"), reverse=True):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()


def write_url_map():
    """docs/url-map.csv: every main-namespace wiki page, its old URL, and where it lives now."""
    import csv
    URL_MAP.parent.mkdir(parents=True, exist_ok=True)
    with URL_MAP.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["pageid", "wiki_title", "old_url", "new_url", "status", "content_file"])
        for pid, p in sorted(pages.items(), key=lambda kv: kv[1]["title"].lower()):
            if p["ns"] not in (0, 4):
                continue
            old = "/mediawiki/index.php/" + p["title"].replace(" ", "_")
            if pid in PAGE_MAP:
                status, new, src = "migrated", url_for_page(pid), "content/" + PAGE_MAP[pid][0]
            elif pid in LINK_ALIASES:
                new = url_for_page(pid)
                status = "duplicate, redirected" if new else "dropped"
                src = ""
            else:
                status, new, src = "not migrated", "", ""
            w.writerow([pid, p["title"], old, new or "", status, src])


def main():
    remove_previous_output()
    copy_files()
    for pid in sorted(PAGE_MAP):
        path = PAGE_MAP[pid][0]
        if path.startswith("newsletters/20"):
            y, mo = map(int, re.search(r"(\d{4})-(\d{2})", path).groups())
            extra = {"date": f"{y}-{mo:02d}-01"}
            if pid in plaintext_for:
                extra["plaintext"] = plaintext_for[pid]
            else:
                for other, target in LINK_ALIASES.items():
                    if target == pid and other in plaintext_for:
                        extra["plaintext"] = plaintext_for[other]
                        break
            convert(pid, extra, strip_newsletter_header)
        else:
            convert(pid)
    build_newsletter_index()
    GENERATED_LIST.write_text("\n".join(sorted(GENERATED)) + "\n", encoding="utf-8")
    write_url_map()

    content_ids = {pid for pid, p in pages.items() if p["ns"] == 0}
    for pid in sorted(content_ids - set(PAGE_MAP)):
        why = "duplicate / redirect" if pid in LINK_ALIASES else "not migrated"
        report[f"skipped main-namespace pages ({why})"].append(f"{pid} {pages[pid]['title']}")

    lines = []
    for k, v in report.items():
        lines.append(f"== {k} ({len(v)})")
        lines += ["   " + x for x in sorted(set(v))]
        lines.append("")
    (ROOT / "tools" / "migration-report.txt").write_text("\n".join(lines), encoding="utf-8")
    for k, v in report.items():
        print(f"{k}: {len(set(v))}")


if __name__ == "__main__":
    main()
