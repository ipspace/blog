---
name: word-article-migration
description: Republish an old article the author wrote in Microsoft Word (NIL IP Corner and similar 2006-2010 articles) as a multi-page knowledge-base article in content/kb/Internet/ (or another KB section). Use when the author drops a .doc/.docx file and its diagrams into .git/xfer and asks to migrate, convert, or republish it, or asks to migrate one of the remaining articles listed in /Users/Shared/sv-pipi/nil-articles.md. Also covers the 2016/2017 automation.ipspace.net articles (a different Word template), which go into blog posts instead of the KB.
---

# Migrating Word articles into the knowledge base

In 2006-2009 the author wrote a monthly "IP Corner" article for NIL. The NIL website published
them as PDF attachments that are no longer available; the author still has the Word originals.
They're republished as multi-page KB articles in `content/kb/Internet/<Name>/`, next to the ones
migrated earlier (PMTUD, EventDampening, OSPF_DV, NTP, MH_SOHO, BFD...). The inventory with the
migration status is in `/Users/Shared/sv-pipi/nil-articles.md`.

## Ground rules

* Follow the global branch/commit rules: new branch, never commit, commit message in
  `.git/CLAUDE_COMMIT_MSG` + `pbcopy`. The author's commit messages look like
  `Migrated: <article title>`.
* **Preserve the author's text.** Convert, don't edit. The article will say "as of October 2008"
  and mention IOS 12.4 and 2800-series routers; the author updates the content himself. Report
  typos (including typos in command syntax) instead of fixing them.
* Keep the original title; the author adjusts it (the Word titles tend to be long).
* Input files are in `.git/xfer` (ignored by Git): the Word document and the diagrams as PNG files.

## 1. Convert the document

```bash
mkdir -p <scratchpad>/<name>
python3 .claude/skills/word-article-migration/doc2md.py ".git/xfer/<file>.doc" /kb/Internet/<Name>/ > <scratchpad>/<name>/draft.md
```

`doc2md.py` uses macOS `textutil` (Word → HTML) and `pandoc` (HTML → Markdown) and fixes what
these tools get wrong with the old documents (based on the "Electronic Article Template"):

* Word fields leak into the text as literal codes: `HYPERLINK "url" text`, `SEQ Figure \* MERGEFORMAT 1`,
  `REF _Ref209950282 \h Figure 2`, `INCLUDEPICTURE "../../Local Settings/Temp/.../x.png"`,
  `PAGE 3`. The script turns hyperlinks into Markdown links, cross-references into plain text,
  and Figure captions + INCLUDEPICTURE into `{{<figure src="<prefix><file name>" caption="Figure N: ...">}}`.
  The figure and listing numbers are Word SEQ fields; keep them -- the text refers to them.
  **Check the numbering**: Word stores the last computed values, and some documents were saved without
  updating them (captions read Listing 1, 2, 3, 3, 3, 5, 7 or Table 1, 1, 1). Renumber the captions in
  order and fix the text references (REF fields have the same stale values) -- tell the author.
* **Code listings:** paragraphs using a monospaced font (`'Courier New'` in the `textutil` CSS)
  become code fences. The script takes them from the HTML because pandoc collapses the `&nbsp;`
  runs that keep printout columns aligned. "Listing N" captions become
  `{{<cc>}}Listing N: <caption>{{</cc>}}` directly above the fence. Bold commands inside the
  printouts are lost (accepted, like in the blog-migration skill).
* Tables become pipe tables followed by `{.fmtTable}` (the CSS class used for tables); tables with code
  in their cells (side-by-side configuration comparisons) become HTML `<table class="fmtTable">` tables with
  `<pre><code>` cells and highlighted lines in `<strong>`; "Table N"
  captions become `{{<cc table>}}Table N: <caption>{{</cc>}}` above the table (the `table` variant
  drops the negative bottom margin that printout captions need).
* A bold `Note`/`Warning` paragraph followed by text becomes `{{<note>}}`/`{{<note warn>}}`; the
  "Technical detail", "Design tip", "Debugging hint", "Definitions", and "Hint" boxes become `{{<note info>}}`
  starting with the bold label (`**Design tip:** ...`); "Rule" and "Important" boxes become `{{<note>}}`.
  Remove the NIL professional services plugs ("NIL's professional services team can help you...")
  from the boxes and tell the author. Add new box labels to `BOXES` in the script.
* The "by Ivan Pepelnjak" byline and the page footers ("Chapter 1, PAGE n", "© Copyright NIL Data
  Communications 2007 Page PAGE n") are removed. Picture names in INCLUDEPICTURE fields can be quoted
  paths or bare file names; both work.
* Italic-only paragraphs become `##` headings and bold-only paragraphs `###` headings; the first
  one (`#`) is the article title.

The script prints a warning on stderr when field codes or placeholders survive.

**What it can't fix -- do it by hand:**

* **Lists are lost.** `textutil` gives bulleted and numbered list items the same paragraph style as
  body text. Look for a sentence ending with a colon followed by a run of short paragraphs
  ("...with a few significant differences:", "Configuring BFD is a two-step process:") and turn
  them into `*` or `1.` lists (numbered when the items are steps in a sequence). When in doubt, ask
  the author.
* **Inline command syntax:** the script merges command syntax that pandoc split into bold and
  bold-italic runs (`**bfd interval** ***send-timer***` -> `**bfd interval *send-timer***`); check the
  remaining bold text for splits it missed.
* Em dashes come out as `--`, which matches the existing kb/Internet articles.
* **Unfinished template text:** the script removes the unfilled "Related learning solutions:" or
  "Related learning products:" heading (followed by "Please insert ..." or a Wingdings arrow + "INSERT");
  check that nothing similar survived. Placeholder captions ("Listing 10: Caption") need a real
  caption -- write one based on the printout and tell the author. Turn the "More to explore:" link paragraphs into a
  `## More to Explore` list on the summary page (fix the links, see below) and mention it to the
  author -- the earlier migrations (EventDampening, OSPF_DV) don't have these lists, so he might drop it.
* **Editor's comments** sometimes survive at the end of the document ("Should this be ...?"): remove
  them, apply the obvious fix if there is one, and tell the author.
* **Highlighted lines in printouts** are lost with the rest of the formatting; when the text refers to
  them ("the triggering event (highlighted in Listing 6)"), tell the author.

## 2. Build the KB article

Split the article on its top-level sections: the introduction plus the first section on the
first page, each remaining section on its own page, and the summary last. Use the existing
articles as the template (`content/kb/Internet/EventDampening/`, `content/kb/Internet/BFD/`).

`00-intro.md`:

```yaml
---
kb_section: <Name>            # unique, also the data/kb/<Name>.yaml key if one is ever needed
kb_parent: Internet           # listed on the Internetworking Articles page, not on /kb/
minimal_sidebar: true
title: <original article title>   # quote it if it contains a colon
toc_title: Introduction
tags: [ IP routing ]          # use existing tags only; protocol-specific articles get the protocol tag
                              # (OSPF + ospf_tag: details for the graceful shutdown article);
                              # BGP pages need a BGP series + <series>_tag instead of bgp_tag
                              # (bgp-config / session for the fast-converging BGP article)
date: <original publication date>
alt_section: posts
index: true
url: /kb/Internet/<Name>/
---
<first paragraph>
<!--more-->
<rest of the introduction>

{{<note migrated>}}
This article was written in <year> and republished on ipSpace.net in <month year>.
{{</note>}}

## <first section>
```

Subpages (`10-<slug>.md`, `20-<slug>.md`, ..., `NN-summary.md`) have only `kb_section`,
`minimal_sidebar: true`, `pre_scroll: true`, `title` (the section heading, which then disappears
from the text), and `date`. Their headings start at `##`. **Only `00-intro.md` has
`index: true`** -- subpages with `index: true` show up as separate articles on `/kb/`.

* **Date:** use the date of the original publication, or the date of the blog post that announced
  it (more precise; the NIL pages show only the first day of the month). All pages get the same date.
* **Images:** copy the image files (PNG or JPG) from `.git/xfer` into the article directory and reference them with
  absolute paths (`/kb/Internet/<Name>/<file>.png`). The script replaces spaces in picture names with
  underscores (`Network Diagram.jpg` -> `Network_Diagram.jpg`); copy the files the same way:
  `for f in .git/xfer/*.jpg; do b=$(basename "$f"); cp "$f" "<dir>/${b// /_}"; done`. Figure captions start with "Figure N:" and
  listing captions with "Listing N:" (the numbers are Word SEQ fields), matching the references in the text.
  **Compare the picture names in the figures with the files you got**: the document's names might differ
  in case (`rrProblem.jpg` vs. `RRProblem.jpg`) or be missing altogether. Fix the case; for a missing
  picture, put a `{{<note info>}}The diagram that was included here in the original article (*Figure N:
  caption*) is missing.{{</note>}}` placeholder and ask the author for the file. Look at every diagram; mention any that
  don't match the text.
* Run `python3 .claude/skills/blog-migration/chicago.py content/kb/Internet/<Name>/*.md` for the
  headings (titles and headings use Chicago title case). Check its changes: it capitalizes command keywords in
  headings when the text uses them only in multi-word bold commands (`Use next-hop-self` became
  `Use Next-Hop-Self`); restore those.

## 3. Links

* Old blog links (`blog.ioshints.info/YYYY/MM/slug.html`) → in-site links (`/YYYY/MM/slug/`); check
  that the post exists (it might have been deleted -- then remove the link and keep the text).
* External links: keep working ones (http → https only), replace dead ones with an archive.org copy
  marked "(archived)" -- or, for IETF drafts, the datatracker copy of the same draft version
  (`https://datatracker.ietf.org/doc/html/draft-...-NN`).
* Links to other NIL IP Corner articles: point to the migrated KB article if there is one,
  otherwise to the archive.org copy of the NIL page (the live learning.nil.com URLs redirect to a
  generic "knowledge library" page).

## 4. Update the rest of the site

* `content/kb/Internet/00-index.md` (hand-written list): point the article's entry to `<Name>/`.
* The author sometimes announced the IP Corner article with a short **teaser blog post** (search the
  posts from the publication month and the month before for the article title or topic; a full blog
  post on the same topic isn't a teaser). Ask whether
  to delete it (the BFD teaser was deleted). Before deleting one:
  * check its comments (`comments/YYYY/MM/<post>.html`) and tell the author if they're valuable;
  * find links to it (search `content/` for the post URL) and point them to the KB article.
* Check whether the article's topic is covered in the lab exercises (search the sitemaps:
  `curl -s https://bgplabs.net/sitemap.xml`, `https://isis.bgplabs.net/sitemap.xml`; blog posts announcing
  them link to `bgplabs.net` or `isis.bgplabs.net`). There are no OSPF labs, but the BGP and IS-IS
  labs often cover the same concept (BFD, draining traffic before maintenance). If they do, end the
  summary page with a
  `## Get Hands-On Experience` section listing the exercises (see `content/kb/Internet/BFD/30-summary.md`).
* Update the status in `/Users/Shared/sv-pipi/nil-articles.md` (move the row to "Already migrated").

## 5. Verify

```bash
tools/md-check.py content/kb/Internet/<Name>/*.md content/kb/Internet/00-index.md
vale content/kb/Internet/<Name>/*.md      # command words (bfd, ip, ospf) are expected
hugo --quiet -d <scratchpad>/public
```

In the build, check every page of the article for leftovers (`{{<`, `@@`, `HYPERLINK`,
`MERGEFORMAT`), the figures, the breadcrumbs ("Articles » Internetworking Articles » <title> »
<page>"), the sidebar table of contents, the "Next" links (they follow the file names), the
migration note, and that the article does **not** appear in the "Other Articles" list on `/kb/`.

## 6. Report

Tell the author the branch, the page split, the dates, the link changes, the changes to other
pages (index, deleted teaser post and its comments), typos you noticed, and anything you weren't
sure about (lists you rebuilt, diagrams that don't match the text).

## Automation-site articles (2016/2017 template)

The author's automation.ipspace.net wiki articles (links like `automation.ipspace.net/Example:...`, which now
redirect to a course start page) also survive only as Word documents. They use a different template, so
`doc2md.py` doesn't apply. Convert them with `docx2md-automation.py` (next to this file):

```bash
python3 .claude/skills/word-article-migration/docx2md-automation.py ".git/xfer/<Article>.docx" <scratchpad>/media > <scratchpad>/article.md
```

The template uses Word paragraph styles, which the script maps with `automation-styles.lua`: `code` paragraphs
become one fenced code block (indentation preserved: the script turns spaces into non-breaking spaces before
`pandoc` collapses them), `Info`/`More` become `{{<note info>}}`, `Note` becomes `{{<note>}}`, `Warn` becomes
`{{<note warn>}}`, Heading 1 (the article title) is dropped, and Heading 2/3 become `###`/`####`. It also drops
the decorative box icons (`LAMP.png`), tightens lists, and writes straight quotes outside code. Review the
output anyway: Word autocorrected some command-line options into en dashes (`–a`, `–m`), and lists that
continue after a code block become two lists.

Where they go (agreed with the author in December 2026):

* Insert each article into the blog post that most obviously is just a pointer to it. Keep the post's
  intro, add `<!--more-->`, then a `{{<note warn>}}` saying which tool versions the article describes
  (for example *written in January 2017 for Ansible release 2.2*), then the article without its title and
  without intro sentences the post already has. Remove the "Read more on automation.ipspace.net" jump link
  and unlink the pointers to the article. Migrate the post to Markdown first if it's still HTML (see the
  `blog-migration` skill).
* Articles that no post points to become new back-dated posts (dated close to the Word document, on a
  free publication date, in the morning), linked from a related post if one exists.
* Point other links to the article (`automation.ipspace.net/Example:...`) to the blog post that now
  contains it. Links to course-structure pages (`Public:1-Getting_Started`, `Description#...`) stay as
  they are.
* Shift `####` headings to `###` when the article has no `###`, run `chicago.py` (in the
  `blog-migration` skill) on the result, and check the links: files in the author's GitHub repositories
  have often moved (look for them in the repository, or link to the version in an old commit) before
  falling back to archive.org.
