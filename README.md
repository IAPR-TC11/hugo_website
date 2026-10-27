# IAPR TC11 website

Website of IAPR Technical Committee 11 on Document Analysis and Recognition, built with
[Hugo](https://gohugo.io) and published with GitHub Pages.

## Editing content

Every page is a Markdown file in `content/`. The URL follows the path:
`content/events/_index.md` is `/events/`, `content/about/officers.md` is `/about/officers/`.

| What | Where |
|---|---|
| Home page | `content/_index.md` (text, and the cards in the front matter) |
| About, officers, research areas | `content/about/` |
| Events, conference history, DAS discussions | `content/events/` |
| Datasets, software | `content/resources/` |
| Newsletters | `content/newsletters/YYYY-MM.md` |
| Menu, mailing-list link, site name | `hugo.toml` |
| Look and feel | `assets/css/main.css` (brand colours at the top), `layouts/` |

### Adding a newsletter

Create `content/newsletters/2026-10.md`:

```markdown
---
title: Newsletter, October 2026
date: 2026-10-01
---

## Message from the Editor

...
```

It appears automatically in the archive, on the home page and in the RSS feed. The sections
(`##` headings) become the "In this issue" menu.

### Files (PDFs, images, downloads)

Put them in `static/files/` and link them as `/files/name.pdf`. Files from the old wiki stay in
`static/mediawiki/images/` so that links to `www.iapr-tc11.org/mediawiki/images/...` keep working.

## Previewing locally

```sh
brew install hugo      # once
hugo server            # then open http://localhost:1313
```

## Publishing

Push to `main`. The workflow in `.github/workflows/deploy.yml` builds the site and deploys it to
GitHub Pages (Settings → Pages → Source: GitHub Actions).

## Migration from the old wiki

The content was converted from an offline backup of the MediaWiki site taken on 27 October 2026 by
`tools/migrate.py`. `tools/migration-report.txt` lists what was converted, which duplicates were
merged and which pages were skipped. Old wiki URLs (`/mediawiki/index.php/Page_Title`) redirect to
the new pages.

The script was a one-off. Its output has since been edited by hand, and re-running it overwrites the
migrated pages (not the hand-written ones: home, about, officers, events and resources index pages).
To re-run it, place the backup in `TC11-offline/` (it is not in the repository) and:

```sh
python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt
.venv/bin/python tools/migrate.py
```
