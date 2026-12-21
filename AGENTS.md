# AGENTS.md

Guidance for AI coding agents working on the source of [blog.ipspace.net](https://blog.ipspace.net/).

## Overview

* Static site built with **Hugo** (extended), deployed through a CI/CD pipeline.
* Thousands of articles dating back to 2006: ~2800 Markdown files and ~2000 legacy HTML files (mostly Blogger imports).
* Site configuration: `config.yaml`. Production theme: `themes/ipspace`.
* `themes/minimal` renders "pure" content without sidebars (previews, browser print-to-PDF). Mostly ignore it, but don't delete it -- it carries its own copies of many shortcodes, so a new/changed shortcode in `themes/ipspace` might not render there.

## Repository layout

| Path | Contents |
|------|----------|
| `content/posts/YYYY/MM/` | Blog posts (`.md` or legacy `.html`). Permalink: `/:year/:month/:contentbasename` |
| `content/tags/<tag>/_index.md` | Curated tag landing pages (see *Tag sub-categories*) |
| `content/series/<series>/_index.md` | Series landing pages |
| `content/kb/` | Multi-page knowledge-base articles (own layouts in `layouts/kb`, metadata in `data/kb/*.yaml`) |
| `content/pages/`, `content/eigrp/` | Standalone pages, EIGRP section |
| `content/archm/`, `content/archy/` | Monthly/yearly archive stub pages |
| `content/draft/` | Local drafts (ignored by Git) |
| `static/YYYY/MM/` | Images and other assets for posts, referenced as `/YYYY/MM/file.png` |
| `comments/YYYY/MM/<post>.html` | Pre-rendered comments, included in posts by `post-comments.html`. Generated outside this repository -- don't edit by hand |
| `data/` | Generated data (`archive.json`, `comment_count.json`, `popular.json`, tags) and KB metadata |
| `templates/*.j2`, `snippets/` | Jinja2 templates and generated sidebar snippets used by the `tools/create-*.py` scripts |
| `layouts/` | Site-level overrides (KB, archives, EIGRP, feeds, `plushy`/`toc`/`explain`/`kb-*` shortcodes) |
| `themes/ipspace/layouts/` | Main templates, partials, and most shortcodes |
| `tools/` | Authoring and publishing scripts |
| `styles/` | Vale styles and the `Blog` vocabulary (`styles/Vocab/Blog`) |

## Blog post format

```markdown
---
title: "Post Title"
date: 2026-12-07 07:49:00+0100
tags: [ evpn ]
evpn_tag: tshoot
---
**TL&DR:** One-paragraph summary...

Intro paragraph(s)
<!--more-->
Rest of the post
```

* The file must live in `content/posts/YYYY/MM/` matching its `date`.
* Only one post per publication date within a month directory. Posts are scheduled in advance, normally in the morning (CET, `+0100`/`+0200`).
* `<!--more-->` marks the end of the summary shown on list pages.
* Optional front-matter fields: `series` (string or list), `summary`, `intro` + `intro_expires`, `redirect`, `media`, `series_weight`, `draft`.
* Use existing tags (`data/tags.yaml`); introducing a new tag needs a very good reason.
* New content should be Markdown. Legacy HTML posts can be converted with `tools/migrate-post.py` (ask the author first).

### Tag sub-categories

If a tag has a landing page directory in `content/tags/<tag>/`, every post using that tag must also have a `<tag>_tag: <section>` front-matter field (for example `evpn_tag: tshoot`). The landing page groups posts with `{{<series-listing tag="<section>">}}`, which filters on `Params.<term>_tag`. Look at the landing page to find valid section names. Series use the same mechanism.

### Commonly used shortcodes

`figure`, `note`, `tldr`, `quote`, `long-quote`, `series-listing`, `next-in-series`, `jump`, `ascii`, `code`, `video`, `plushy`, `toc`. Check `themes/ipspace/layouts/shortcodes/` and `layouts/shortcodes/` for parameters.

Raw HTML is allowed in Markdown (`goldmark.renderer.unsafe: true`), as are block attributes.

## Checks

Pre-commit (`.pre-commit-config.yaml`) runs:

* `yamllint` (except `styles/`)
* `tools/md-check.py` -- verifies front matter (title, date, tags as a list, `<tag>_tag` fields), path/date consistency and duplicate publication dates (posts only), links to the local Hugo server or the internal site, potentially empty links, missing `<!--more-->` summary break in Markdown posts longer than `summaryLength` words; warns about posts scheduled after 10:00
  * `<tag>_tag` fields are not needed on posts belonging to a series whose landing page uses the same tag.
  * Drafts are ignored when checking for duplicate publication dates.
  * Warnings are displayed only when the check finds errors (pre-commit hides the output of passing hooks), so anything that must be fixed has to be an error.
  * Tags must match the spelling used in the rest of the content: tags that map to the same URL (`/tag/<slug>/`, lowercase with spaces replaced by hyphens) but are spelled differently are errors, because Hugo would generate conflicting pages. Brand-new tags trigger a warning.
  * Every shortcode used in a Markdown file must have a Markdown variant (`<name>.markdown.txt`, see *Markdown versions of pages*).
  * Tag and series landing pages (`_index.md`) without a `description:` (used in `<meta name="description">` and link previews) trigger a warning.
* `vale` -- spelling/grammar (Vale, Microsoft, Readability styles; errors only). Inline code, bold text (CLI commands), `{{<printout>}}` blocks, and front matter are skipped
* `vale --config=.vale-frontmatter.ini` -- spelling of the human-readable front matter fields (title, description, summary...; `styles/Blog/FrontMatterSpelling.yml`)

Run them manually on changed files, for example:

```bash
tools/md-check.py content/posts/2026/12/some-post.md
vale content/posts/2026/12/some-post.md
vale --config=.vale-frontmatter.ini content/posts/2026/12/some-post.md
```

Python tool dependencies are in `tools/requirements.txt`.

## Building and previewing

```bash
hugo server            # local preview at http://localhost:1313/
hugo                   # full build into /public (ignored by Git)
```

## Markdown versions of pages

Pages written in Markdown get a Markdown copy at `<page URL>index.md.txt` (custom `markdown` output format in `config.yaml`), advertised in the HTML `<head>` with `<link rel="alternate" type="text/markdown">`. The home page also produces `/llms.txt` (`themes/ipspace/layouts/index.llms.txt`).

* `themes/ipspace/layouts/partials/markdown/enabled.code` decides which pages get a Markdown copy: Markdown posts, KB, pages and EIGRP pages, KB sections, and tag/series pages. Legacy HTML posts, archive stubs, and pages whose `url:` names a file (like `/p/foo.html`) are skipped -- the Markdown templates render nothing and Hugo doesn't write an empty file.
* Page templates: `themes/ipspace/layouts/_default/{single,list}.markdown.txt`; front matter, title, and body come from `themes/ipspace/layouts/partials/markdown/page.code` and `body.code`.
* Every shortcode used in content needs a Markdown variant (`<name>.markdown.txt`) next to the HTML one (in `themes/ipspace/layouts/shortcodes/` or `layouts/shortcodes/`); without it, the HTML output is embedded in the Markdown copy. When you add or change a shortcode, update both.
* `series-listing.html` and `series-listing.markdown.txt` share the page selection logic in `themes/ipspace/layouts/partials/series-listing-pages.code` (parameters are documented there) and `series-listing-term.code`.
* Partials used by the Markdown templates must *return* strings instead of rendering output (and use the `.code` extension, see *Agent guidelines*). Hugo may HTML-escape rendered partial output, and string functions like `replace` or `truncate` escape `template.HTML` values.

## Publishing workflow (author-only)

* Work is committed to `master`, typically one post (plus its images) per commit with the post title as the commit message.
* `tools/publish` merges `master` into the `publish` branch, regenerates `data/` (archive, comment counts, popular posts) with `tools/create-*.py`, commits, and pushes; CI/CD builds and deploys from there.
* Agents should not run `tools/publish`, push, or regenerate `data/` files unless explicitly asked.

## Agent guidelines

* Don't edit generated files (`data/*.json`, `snippets/`, `comments/`, `content/archm|archy`) by hand.
* Keep changes to existing posts minimal; preserve the author's voice and formatting.
* Before changing a shortcode or partial, check how widely it is used across `content/` -- thousands of pages depend on them.
* Theme files (`themes/ipspace/layouts/`) must never depend on site-level files (`layouts/`); put partials used by theme templates into the theme. Site-level files may use theme files.
* Partials used as functions (they `return` a value instead of rendering output) use the `.code` extension, for example `partial "markdown/url.code" .`. Partials that render output keep the extension of the output format (`.html`, `.txt`).
* Put templates for other output formats (like `*.markdown.txt`) next to their HTML counterparts.
* When you add a shortcode, add its Markdown variant (`<name>.markdown.txt`) in the same change; when you change a shortcode, check whether the Markdown variant needs the same change (see *Markdown versions of pages*).
