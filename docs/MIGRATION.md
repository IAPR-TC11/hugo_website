# Migration from the old TC11 wiki: decisions and how to undo them

This file records every decision taken when moving the IAPR TC11 website from MediaWiki
(`www.iapr-tc11.org`) to this Hugo site, why it was taken, and how to reverse it. Read the
[URL rules](#url-rules) section before renaming or moving any page.

| | |
|---|---|
| Source | Offline HTML backup of the MediaWiki site, snapshot of **27 October 2026** (`TC11-offline/`, not in git: 155 MB) |
| Conversion script | `tools/migrate.py` |
| What was converted, merged or skipped | `tools/migration-report.txt` |
| Old URL → new URL, for every wiki page | `docs/url-map.csv` |
| Files the script generated (and may overwrite) | `tools/generated-files.txt` |
| Verification | `tools/check_site.py` (links, anchors, redirects, titles, descriptions) |
| Later static copy (10 December 2026) | `_backups/iapr-tc11-static-copy.zip` (not in git), imported by `tools/import_newsletters.py` (D12) |

## Git history

| Commit | State |
|---|---|
| `9aba693` | First migration; long URLs under `/resources/datasets/legacy/` |
| `c2c34c7` | Hand-written pages, deploy workflow. **Last state with the original URL scheme (v1).** |
| (this commit, see `git log`) | SEO URL scheme (v2), meta descriptions, structured data, this document |

To see exactly what any step changed: `git show <commit> --stat`.

---

## Decisions

Dates are when the decision was taken. "Undo" says how to reverse it.

### D1. Hugo static site on GitHub Pages (2026-10-27)
Content is Markdown in `content/`, the theme is in `layouts/` and `assets/` (no external theme),
and `.github/workflows/deploy.yml` publishes on every push to `main`.
*Why*: free hosting, no server to maintain, one binary to install, and editing through pull requests.
*Undo*: the content is plain Markdown with YAML front matter, so it can be used by most other
static site generators.

### D2. Which wiki pages were migrated (2026-10-27)
The backup holds 666 pages, but only the ~195 in the main namespace are content. The script migrates
178 of them. Not migrated:
- **426 `File:` pages**: wiki description pages for uploads. The files themselves are kept (D6).
- **Templates, categories, `MediaWiki:` settings, help and test pages**: wiki machinery.
- **The `TC11:` namespace**: older copies or redirects of main-namespace pages.
- **Duplicates** (D3, D5), and the old **home page** and **"What's New?"** page, which are replaced by
  the new hand-written home page and the newsletter archive.
- **"Jan2017.html"** (empty), **"Media Newsletter 2018 01.txt"** (raw text dump of an issue that also
  exists as a page), and the GoogleSearch/Search pages.

The full list, with page IDs, is in `tools/migration-report.txt`.
*Undo / add a page*: add its page ID to `PAGE_MAP` in `tools/migrate.py` and re-run (see
[Re-running the script](#re-running-the-script)).

### D3. Newsletter duplicates: one page per month (2026-10-27)
Several issues existed two or three times under different titles. Each issue is filed under the
month **printed in the issue itself**, not its wiki title (page 549, titled "2018/09", actually
contains September 2017). When several pages hold the same month, **the longest is kept**:

| Issue | Kept | Dropped (now redirect to the kept one) |
|---|---|---|
| 2017-01 | 516 Newsletter 2017 01 29 | 517 |
| 2017-03 | 529 IAPR-TC11: Newsletter 2017 03 | 524, 530 |
| 2017-09 | 551 IAPR-TC11: Newsletter 2017/09 | 549 (mis-titled 2018/09) |
| 2018-01 | 565 IAPR TC11 Newsletter 2018 01 | 562 |
| 2018-02 | 569 IAPR-TC11: Newsletter 2018/2 | 567 |
| 2019-01 | 602 IAPR TC11 Newsletter 2019 01b | 600 |

The combined "October–November 2017" issue (page 555) is filed under 2017-10, and the November 2017
issue (557) under 2017-11.
*Undo*: change `newsletter_month()` or the `ISSUES` selection in `tools/migrate.py`.

### D4. Newsletters before 2017 stay plain text (2026-10-27)
Issues from 2000 to 2016 only ever existed as plain-text e-mails (`.txt` uploads). They are listed in
`content/newsletters/_index.md` and link to the original files. Issues from 2017 onwards are full pages.
The whole archive lists the most recent issue first (2026-12-22): years and the months within each year.

### D5. Legacy dataset pages kept, marked as legacy (2026-10-27)
The 46 dataset, ground-truth, competition and task pages are migrated with `legacy: true`, which shows
a notice pointing to the current portal at `datasets.iapr-tc11.org`. Page 272 ("Hierarchical Layout and
Full Transcription") was an identical copy of page 270 and redirects to it.
*Undo*: delete `legacy: true` from a page's front matter to remove the notice.

### D6. Uploaded files keep their old paths (2026-10-27)
All 426 uploads are in `static/mediawiki/images/<original name>`, so they are served at the **same
path as on the old wiki**. Download links in papers (`www.iapr-tc11.org/mediawiki/images/X.zip`)
therefore keep working once the domain points to this site. New files should go in `static/files/`.
*Undo*: not recommended. Moving them breaks every published download link, and static hosting
cannot redirect files.

### D7. URL scheme v2: short, flat, readable (2026-10-27)
See [URL rules](#url-rules) and [URL change history](#url-change-history).
*Why*: datasets are the most-searched content. Top-level `/datasets/<name>/` URLs are shorter, rank
better, and are easier to cite than `/resources/datasets/legacy/<truncated-long-title>/`.

### D8. Old wiki URLs redirect to the new pages (2026-10-27)
Every migrated page lists its old wiki URL(s) under `aliases:` in its front matter, including the URLs
of its duplicates. Hugo generates a small redirect page at each old path. 196 old URLs redirect.
**Three cannot**, because their titles contain `?` or `&`, which static hosting cannot match:
"IAPR-TC11:What's New?", and both copies of "Newsletter Archive - Discussion on quality control & IAPR".

The old wiki also used `index.php?title=Page_Name` URLs. Those cannot be redirected on GitHub Pages
(it ignores query strings), so they land on the home page.

*Limitation*: GitHub Pages cannot send HTTP 301 redirects. The redirect pages use an instant
`<meta http-equiv="refresh">` plus a canonical link, which search engines treat as a permanent
redirect. If the site ever moves to a host with server redirects (Netlify, Cloudflare Pages, a
university server), these can be turned into real 301s from `docs/url-map.csv`.

### D9. Hand-picked titles and descriptions for some pages (2026-10-27)
- **Titles**: `DATASETS` in `tools/migrate.py` sets a clearer title for six pages (for example
  "CVL-Database" became "CVL Database: Writer Retrieval, Writer Identification and Word Spotting",
  and the typo "segmantation" was fixed). The original title is kept in `wiki_title:` in each page's
  front matter.
- **Meta descriptions**: generated from each page's "Description" section or first real paragraph.
  Newsletters get "IAPR TC11 newsletter, Month Year: section titles". `DESCRIPTIONS` in
  `tools/migrate.py` overrides this for 11 key pages where the first paragraph was a notice, an image
  caption or "click here".
*Undo*: remove the entry from `DATASETS[...][2]` or `DESCRIPTIONS` and re-run, or edit the page.

### D10. Conversion choices (2026-10-27)
- **Complex wiki tables** (nested tables, merged cells, lists in cells) are kept as raw HTML inside the
  Markdown. Simple tables become Markdown tables.
- **Wiki `<pre>` blocks**: wiki pages often turned indented text into code blocks by accident. These
  became normal paragraphs, except where the text relies on column alignment.
- **Broken paragraphs**: text pasted from PDFs often had one paragraph per line. Lines that clearly
  continue a sentence were joined. Some artefacts remain on legacy dataset pages.
- **Section anchors keep their wiki ids** (`#Contact_Author`), so links to a section of a page still
  work after the move.
- **Newsletter layout**: the wiki's collapsible "accordion" sections became normal headings, which
  also feed the "In this issue" menu.

### D11. Hand-written pages (2026-10-27)
These were written from scratch from the wiki's content, and the migration script never touches them:
`content/_index.md` (home), `content/about/_index.md`, `content/about/officers.md`,
`content/events/_index.md`, `content/events/archive/_index.md`, `content/resources/_index.md`.
The officer list follows the September 2026 newsletter; affiliations and profile links were added from
the wiki home page in the 10 December 2026 static copy (D12). **TODO**: the roles of four outgoing TC10 officers, and two of their affiliations (see the comment in `officers.md`).

### D12. Issues published after the backup: October and November 2026 (2026-12-22)
A static copy of the wiki made on 10 December 2026 (`_backups/iapr-tc11-static-copy.zip`) has two issues
that the 27 October backup lacks. `tools/import_newsletters.py` converts them with `migrate.py`'s own
functions. Before converting, it restores the wiki addresses of the copy's local links, and turns the
markup of the upgraded wiki (MediaWiki 1.46: Bootstrap 5 accordions, headings wrapped in
`div.mw-heading`, `&` escaped several times in links) back into the old markup. It also copies the
plain-text versions to `static/mediawiki/images/` and adds the pages to `docs/url-map.csv`.
Otherwise the two copies are the same, apart from small fixes: licence icons on three dataset pages,
a thumbnail error in the November 2022 issue. Those were not imported.
These two pages are not in `tools/generated-files.txt`, so re-running `migrate.py` keeps them.
*Undo*: delete `content/newsletters/2026-10.md` and `2026-11.md`, the two `Newsletter_2026_1x.txt`
files, and their two rows at the end of `docs/url-map.csv`.

### D13. Site search with Pagefind (2026-12-22)
The wiki's search box was part of MediaWiki (server-side) and was lost in the move; the wiki's
Search and GoogleSearch pages were not migrated (D2). Pagefind replaces it: a static index built after
each Hugo build, searched in the browser, so it works on GitHub Pages. A Google site search was not
used: it shows ads and cannot search the preview, which is kept out of search engines.
Details in the README ("Search").
*Undo*: remove the "Build search index" step from the workflow, the form in
`layouts/_partials/header.html`, `layouts/search.html` and `content/search.md`.

### D14. Software under Resources, not in the main menu (2026-12-22)
The software list was last updated in 2018 and the Resources page already pointed to it, so Software left
the main menu and moved to `/resources/software/` (it is a sub-section of Resources, so the menu,
breadcrumbs and side navigation show it there). Datasets stay in the main menu. `MOVED_FROM` in
`tools/migrate.py` keeps the old `/software/` addresses redirecting.
*Undo*: put the two paths in `PAGE_MAP` back to `software/...`, remove them from `MOVED_FROM`, re-add the
menu entry in `hugo.toml`, and fix the links in `content/resources/_index.md` and `content/about/_index.md`.

---

## URL rules

1. **Never rename or move a page that is already public without keeping its old URL.** Add the old
   path to the page's `aliases:` front matter:
   ```yaml
   aliases:
     - /datasets/old-name/
   ```
   Then add a row to the [URL change history](#url-change-history) below.
2. URLs are lowercase, use hyphens, and contain no dates except in newsletters (`/newsletters/YYYY-MM/`).
3. Dataset slugs are the dataset's own name or acronym (`svhn`, `crohme`, `cvl-database`). Related
   ground truth and tasks start with the same name (`cvl-database-ground-truth`).
4. After any URL change, run the checks:
   ```sh
   hugo --gc --minify && .venv/bin/python -m pagefind --site public && python3 tools/check_site.py
   ```

### Current URL scheme (v2)

| Content | URL | Source |
|---|---|---|
| Home | `/` | hand-written |
| About, officers, research areas | `/about/`, `/about/officers/`, `/about/research-areas/` | hand-written / migrated |
| Events, conference history, DAS discussions, archive | `/events/...` | hand-written / migrated |
| Datasets: index and every legacy dataset page | `/datasets/`, `/datasets/<short-name>/` | migrated |
| Datasets by topic / by venue | `/datasets/by-topic/`, `/datasets/by-venue/` | migrated |
| Resources: software, projects, forums | `/resources/`, `/resources/software/`, `/resources/software/algoval/`, `/resources/projects/`, `/resources/forums/` | hand-written / migrated |
| Newsletters | `/newsletters/`, `/newsletters/YYYY-MM/` | migrated |
| Old wiki uploads | `/mediawiki/images/<name>` (unchanged from the wiki) | copied |
| Old wiki pages | `/mediawiki/index.php/<Title>` → redirect | generated aliases |

## URL change history

| Date | Change | Old | New | Redirects added? |
|---|---|---|---|---|
| 2026-10-27 | v1 → v2: datasets moved to top level, short slugs | `/resources/datasets/legacy/<long-slug>/` | `/datasets/<short-name>/` | No: v1 was never published |
| 2026-10-27 | v1 → v2 | `/resources/datasets/` (index) | `/datasets/` | No: never published |
| 2026-10-27 | v1 → v2 | `/resources/datasets/legacy/` (list by topic) | `/datasets/by-topic/` | No: never published |
| 2026-10-27 | v1 → v2 | `/resources/datasets/legacy/by-venue/` | `/datasets/by-venue/` | No: never published |
| 2026-10-27 | v1 → v2 | `/resources/software/...` | `/software/...` | No: never published |

| 2026-12-22 | Software moved under Resources (D14) | `/software/`, `/software/algoval/` | `/resources/software/`, `/resources/software/algoval/` | Yes (the review site had published them) |

The v1 slug of every dataset page can be recovered with `git show c2c34c7 --stat`.

## How to undo

| To undo... | Do this |
|---|---|
| The whole v2 URL change (before launch) | `git revert <v2 commit>`. Everything returns to the v1 state of `c2c34c7`. |
| One dataset slug | Before launch: change it in `DATASETS` in `tools/migrate.py` and re-run. After launch, or once the page has been edited by hand: rename the file and add the old URL to its `aliases:`. |
| Moving datasets out of `/datasets/` | Change the paths in `PAGE_MAP`/`DATASETS`, re-run, and fix the `Datasets` menu entry in `hugo.toml` and the links in the hand-written pages (`grep -rn "/datasets/" content layouts`). |
| A title or description override | Remove it from `DATASETS` / `DESCRIPTIONS` and re-run, or edit the page's front matter. |
| A dropped duplicate (D3/D5) | Remove its ID from `LINK_ALIASES` and add it to `PAGE_MAP`, then re-run. |
| Any single page | `git log --follow -- content/<path>` shows its history; `git checkout <commit> -- content/<path>` restores a version. |

## Re-running the script

> **Since 2026-12-22, migrated pages are corrected by hand** (the first was `content/events/history.md`:
> a typo and stray asterisks), as the officers' review proceeds. **Do not re-run `migrate.py`**: it would
> overwrite those corrections. If it must be run, run it on a separate branch and compare with `git diff`.

```sh
python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt   # once
.venv/bin/python tools/migrate.py
hugo --gc --minify && .venv/bin/python -m pagefind --site public && python3 tools/check_site.py
```

- The script first deletes the files listed in `tools/generated-files.txt` (its previous output),
  then regenerates them. Hand-written pages (D11) are never touched.
- **Hand edits to migrated pages are lost on re-run.** Once people start editing migrated pages, stop
  using the script, or check `git diff` afterwards and restore the edits.
- It needs the backup in `TC11-offline/`.
