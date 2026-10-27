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
| Datasets | `content/datasets/` |
| Software | `content/software/` |
| Other resources (journal, projects, forums) | `content/resources/` |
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

### Renaming or moving a page

Old URLs must keep working: add the old address to the page's `aliases:` front matter. See the
URL rules in [docs/MIGRATION.md](docs/MIGRATION.md#url-rules).

### Search engines

Give every new page a `description:` in its front matter. See [docs/SEO.md](docs/SEO.md).

## Previewing locally

```sh
brew install hugo      # once
hugo server --baseURL http://localhost:1313/   # then open http://localhost:1313
```

Passing `--baseURL` explicitly matters: the site rewrites every link to the configured address, and
if the preview server ever falls back to the production address (it can after `hugo.toml` changes),
the local preview loses its styles and its links point to the live site. If that happens, stop the
server (Ctrl+C) and start it again.

## Publishing

Push to `main`. The workflow in `.github/workflows/deploy.yml` builds the site and deploys it to
GitHub Pages (Settings → Pages → Source: GitHub Actions).

## Checking the site

```sh
hugo --gc --minify && python3 tools/check_site.py
```

This reports broken links and anchors, old wiki URLs that no longer redirect, and pages with a
duplicate title or no description. The deploy workflow runs it too, and stops if anything fails.

## Migration from the old wiki

All decisions taken during the migration, the URL change history, and how to undo each step are
recorded in [docs/MIGRATION.md](docs/MIGRATION.md).

The content was converted by `tools/migrate.py` from an offline backup of the MediaWiki site
(27 October 2026). `tools/migration-report.txt` lists what was converted, merged and skipped, and
`docs/url-map.csv` maps every old wiki URL to its new address. Old wiki URLs
(`/mediawiki/index.php/Page_Title`) redirect to the new pages.

Re-running the script regenerates the migrated pages, so **hand edits to those pages would be lost**.
Hand-written pages are never touched. Details are in
[docs/MIGRATION.md](docs/MIGRATION.md#re-running-the-script).
