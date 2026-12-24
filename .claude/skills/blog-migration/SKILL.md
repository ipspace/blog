---
name: blog-migration
description: Migrate legacy HTML blog posts (mostly Blogger imports in content/posts/YYYY/MM/*.html) to Markdown, the agent equivalent of the author's "blog migrate" command. Use when asked to migrate, convert an old blog post or a set of them, when a task (series tagging, link fixes, edits) requires converting an HTML post first, or when the user gives a blog.ipspace.net URL of a post that's still in HTML and asks for it to be migrated.
---

# Migrating legacy HTML blog posts to Markdown

About 1,900 posts in `content/posts/` are still HTML files with YAML front matter
(Blogger imports). The author migrates them one at a time with `blog migrate <file>`
(`tools/blog-util.py`), which:

1. strips a `https://blog.ipspace.net/` or `http://localhost:1313/` prefix from the argument,
2. runs `tools/migrate-post.py <file>.html`, which
   * splits the HTML body on `<!--more-->` and converts each part with
     `pandoc --from=html --to=markdown+definition_lists --column=9999 --wrap=none`,
   * maps `pandoc` `:::` blocks to shortcodes: `jump-link` → `{{<jump>}}`, `note` → `{{<note>}}`,
     `info` → `{{<note info>}}`, `warn` → `{{<note warn>}}`,
   * title-cases the `title` (Python `titlecase` -- which doesn't follow the blog's
     Chicago style, see step 3),
   * adds a series/category tag when `BLOG_SERIES`/`BLOG_CATEGORY` (+ `BLOG_SERIES_TAG`,
     `BLOG_SERIES_WEIGHT`) are set in the environment,
   * writes `<file>.md` (front matter via `yaml.dump`: keys sorted, block-style lists)
     and **deletes the `.html` file**,
3. opens the Markdown file in iA Writer, the local Hugo preview, and the published post, so
   the author can fix what the converter got wrong.

`blog sertag` (`tools/blog-sertag.py`) does the same migration when it has to tag an HTML post.

The skill replaces step 3 (the manual review) with the checklist below. The converter
gets the text right but routinely leaves conversion artifacts that Hugo renders as
garbage, so **the cleanup isn't optional**.

## Ground rules

* Follow the global branch/commit rules: work on a new branch, never commit; write the
  commit message to `.git/CLAUDE_COMMIT_MSG` and copy it with `pbcopy` when done.
  The author's commit messages look like `Migrated: <post title>` (or
  `Migrating old blog posts` for a batch).
* **Preserve the author's text.** Fix conversion artifacts only. The author sometimes
  copy-edits old posts while migrating them; that's his call, not yours. If you spot an
  obvious typo or a sentence that no longer makes sense, list it in your report instead
  of rewriting it.
* Keep most links as they are. Rewrite 'http://' into 'https://' where the HTTPS link works, and replace absolute `https://blog.ipspace.net/...` links with in-site absolute links (without the `https://blog.ipspace.net` prefix).
* Don't touch `comments/`, `data/`, or other generated files. Comments are matched by the
  post's base file name, so they keep working after the extension change.
* Don't rename or move the file and don't change `date` or `url` -- the `url` field keeps
  the legacy permalink (sometimes ending in `.html`) and must stay.

## Procedure

### 1. Resolve the file

Accept a file path, a `content/posts/...` path, or a post URL. For a URL, strip
`https://blog.ipspace.net/` (or `http://localhost:1313/`), turn a trailing `/` into
`.html`, and prefix `content/posts/`. If the post is already a `.md` file, there's nothing
to migrate -- say so. Look at the HTML source before converting so you know what to expect
(images, code printouts, tables, `<p class=...>` boxes, updates). In particular, list the
embedded content (`grep -o '<iframe[^>]*>\|<script[^>]*>\|<object[^>]*>'`): the converter
mangles it (see the `<iframe>` row in step 4), so you have to restore it by hand.

When asked to pick posts (for example "10 posts tagged BGP"), find HTML posts with that tag
in either tag format (`tags: [ BGP, ... ]` or a `- BGP` block list), and prefer posts that
already belong to a series (`series:` plus `<series>_tag`), so they keep their place on the
landing pages. Migrating a whole series sub-section at a time makes the review easier.

Use `bash` (or a `bash <<'EOF'` here document) for loops over lists of posts: the user's shell
is `zsh`, which doesn't split `$VAR` into words, so `for p in $LIST` silently runs once
with the whole list. Redirect `stdin` from `/dev/null` in such loops: a `grep` that ends
up with an empty file list reads `stdin` and hangs until the command times out.

### 2. Run the converter

Clear the series variables so a value left in the author's environment doesn't tag the
post by accident (pass them explicitly only when the task asks for a series/category tag):

```bash
env -u BLOG_SERIES -u BLOG_CATEGORY -u BLOG_SERIES_TAG -u BLOG_SERIES_WEIGHT \
  tools/migrate-post.py content/posts/YYYY/MM/post.html
```

Ignore the `Cannot tag a post without series/category value` message. Don't use `blog
migrate` or `blog sertag` themselves; they open GUI applications. The original HTML stays
available as `git show HEAD:content/posts/YYYY/MM/post.html` -- use it as the reference
for every fix below.

### 3. Fix the front matter

* Rewrite `tags` as a single line without duplicates: `tags: [ BGP, IP routing ]`.
* Keep the other fields (`date`, `title`, `url`, `series`, `*_tag`, `media`...) as the
  converter wrote them -- including Blogger dates with milliseconds
  (`07:33:00.003000+01:00`) and block-style `series` lists.
* **Titles use Chicago Manual of Style (18th edition) title case**, and so do headings
  (step 4). Don't keep the converter's `titlecase` result -- it capitalizes `With`,
  `From`, `Into`, `Over`, lowercases `If`, and mangles acronyms (`Local AS` →
  `Local As`). Instead, **restore the `title` from the original HTML front matter**
  (`git show HEAD:<post>.html`) and let `chicago.py` (next to this file) apply the rules
  at the end of step 4. The rules:
  * lowercase articles (`a`, `an`, `the`), `and`/`but`/`for`/`or`/`nor`, `to`/`as`, and
    prepositions of four letters or fewer (`at`, `by`, `in`, `of`, `on`, `off`, `up`,
    `via`, `per`, `with`, `from`, `into`, `onto`, `over`, `upon`, `near`):
    `Deploy BGP Routing with YANG`;
  * capitalize everything else, including prepositions of five letters or more
    (`About`, `Between`, `Through`, `Toward`, `Without` -- the 18th-edition change),
    prepositions used adverbially (`Set Up`, `Turn Off`, `Game Over`), both parts of
    hyphenated compounds (`Multi-Pod`, `Hands-On`, `AS-Path`), and the first and last
    word of the title and of a subtitle (after a colon: `Railroads and Cars: A Fairy Tale`);
  * leave product names and tokens with their own casing (`netlab`, `netsim-tools`,
    `iBGP`, `IPv6`, `Gbps`, `Tcl`) and quoted commands or keywords
    (`Use the Explicit "address-family ipv4" in BGP Configurations`) as they are.
* `yaml.dump` mangles multi-line values: a `short_summary: |` block becomes a quoted,
  folded string with an extra newline. Restore such fields from the original front matter
  (`git show HEAD:<post>.html`).
* **Tag sub-categories:** for every tag that has a landing page
  (`content/tags/<tag-slug>/_index.md`), the post needs a `<tag-slug>_tag: <section>`
  field (see AGENTS.md). The HTML post never needed it, so a migrated post is the place
  where `md-check.py` starts complaining. Pick the section from the landing page's
  `series-listing tag="..."` values based on the post content; if it's not obvious, ask
  the user (list the candidate sections) rather than guess. Check *every* tag: a post
  picked for its BGP series can also carry `OSPF` (or another tag with a section-based
  landing page) and need an `ospf_tag` too.
* **Exception -- series-based landing pages:** some landing pages (for example
  `content/tags/bgp/`) list *series* (`series-listing ... section_only="yes"`) instead of
  posts. Their posts are classified with `series:` and `<series>_tag:`, and `md-check.py`
  reports a false `<tag>_tag frontmatter field is missing` error for every such post
  (all Markdown BGP posts have it). Don't add a `<tag>_tag` field to silence it; mention
  the error in your report.
* Leave any existing `series`, `*_tag`, or `needs_fix` fields alone.

### 4. Clean up the body

Compare the Markdown with the original HTML and fix these known converter artifacts:

| Artifact in the Markdown | Fix |
|---|---|
| `<!--more-->` splitting a sentence or paragraph (the HTML had it inside a `<p>`) | Rejoin the text; put `<!--more-->` on its own line after the paragraph it ended |
| Lost box classes: `pandoc` drops the class of `<p class="note/info/warn/more/update/important">`, so those paragraphs become plain text | Wrap them: `note` → `{{<note>}}…{{</note>}}`, `info` and `more` → `{{<note info>}}` (`.more` and `.info` share the same style and icon, and earlier migrations used `info`), `warn` → `{{<note warn>}}`, `update` → `{{<note update>}}`. For other classes (`important`...) pick the box by content -- an `important` paragraph starting with "Update" is a `{{<note update>}}`. Single paragraphs go on one line (`{{<note info>}}text{{</note>}}`). Boxes in the summary (before `<!--more-->`) are fine |
| `::: update`, `::: more`, other leftover `:::` fences | Same mapping as above; no `:::` may remain |
| Images: `::: separator` / `::: {.separator ...}` blocks with `[![](/YYYY/MM/s400-x.png){border="0" ...}](/YYYY/MM/s1600-x.png){imageanchor="1" ...}` | `{{<figure src="/YYYY/MM/s1600-x.png">}}` -- use the largest variant that exists in `static/YYYY/MM/`. Text under the image in the same `separator` div becomes `caption="..."` (escape `"` in it). Images not in a `separator` div get the same treatment. **Remote images** (`upload.wikimedia.org`, `i.imgur.com`...) have no local copy: keep the remote URL in `src` (switch to `https://` only if it works), and tell the user if it no longer loads -- never point `src` at a local file that doesn't exist |
| Inline `pandoc` attributes and spans: `{border="0"}`, `{.high}`, `[text]{.corr}`, `{#id}` on headings | Remove the attributes; `[text]{.high}` → `**text**`, other spans → plain `text` |
| A span wrapping a whole paragraph or post (Word/Outlook leftovers like `<span class="987010308-23102006"><font size="2">`): `[In Cisco IOS ... parameters.]{.987010308-23102006}` | Remove the brackets and the attribute; the text is a plain paragraph |
| Superscripts: `2[nd]{style="vertical-align: super; ..."}` (styled `<span>`) or `2^nd^` (the `pandoc` syntax for `<sup>`, which Hugo doesn't render) | `2{{<sup>}}nd{{</sup>}}` -- also inside link text |
| `#### Heading` (Blogger used `<h4>` for top-level sections) | Shift heading levels so the post's highest-level heading becomes `###` and keep the relative nesting: in most posts `<h4>` is the only level (`####` → `###`); a post using both `<h3>` and `<h4>` keeps `###` and `####`. Capitalization is handled by `chicago.py` (below) |
| `` ``` code `` / `` ``` {.code} `` fences | Leave them -- they're common in Markdown posts. Bold/highlight inside `<pre>` printouts is lost; that's accepted, but mention it if the highlighting carried meaning the text now lacks |
| `pandoc` simple/grid tables (columns aligned with spaces and `----` rules) | Hugo's Markdown renderer doesn't render them: convert to a pipe table (`\| a \| b \|` with a `\|---\|` separator) |
| Unneeded backslash escapes: `\'`, `\"`, `\...`, `\@`, `\$` | Remove the backslash. Keep escapes that matter in Markdown (`\*`, `\_`, `\[`, `\|` in tables, `\<`) -- `\*\*\*\*` is usually the author censoring a word (`the dismal **** called MPLS-TE`), not an artifact. **Keep `\"` in CLI commands and other literal strings** (`**show ip bgp quote-regexp \"^$\"**`): Hugo's typographer turns straight quotes without a backslash into curly quotes, which break copy-paste. Remove `\"` only around ordinary prose quotes |
| Empty or split emphasis: `****`, `**foo** **bar**`, commands split around italic arguments (`**neighbor** ***a.b.c.d*** **soft in**`, `**alias exec** **mybgp** **show** ...`) | Remove empty markers; merge into one bold run with the italic argument inside it: `**neighbor *a.b.c.d* soft in**` |
| Command-line options in prose: `**--c**`, `**--connection=local**`, or an en dash (`–c`) that Word/Blogger autocorrected | Hugo's typographer turns `--` into an en dash even inside bold text, so `**--c**` renders as **–c**. Check the option against the code printouts (`-c paramiko` means the option is `-c`): fix single-dash options to `**-c**`, and put double-dash options in a code span (`` `--connection=local` ``), which the typographer leaves alone |
| Author corrections: `<del class="error">old</del><ins class="corr">new</ins>` become `~~old~~[new]{.underline}` | `~~old~~ new` -- the format Markdown posts use for corrections |
| `-   item` lists with extra spaces | Fine as is; don't reformat |
| `<script>` elements (embedded tweets load `platform.twitter.com/widgets.js`) | **Remove them** -- Hugo renders raw HTML as is (`goldmark.renderer.unsafe`), so a kept script runs third-party code on the page. Keep the tweet's text as a `>` quote with a link to the tweet, and mention it in your report |
| Embedded videos: `pandoc` *downloads* the `<iframe>` source and inserts what it gets (for YouTube: nested `:::` fences, `{#player}`, and an `# An error occurred.` heading from the player's error page) | Replace the whole block with the original `<iframe>` element from the HTML (check the video still exists: `https://www.youtube.com/oembed?url=<watch URL>&format=json`). Don't use Hugo's built-in `youtube` shortcode: it has no Markdown variant, so `md-check.py` rejects it. `pandoc --sandbox` stops the download, but still drops the `<iframe>` |
| Other raw HTML that survived (`<span>`, `<div>`, `<br>`) | Replace with Markdown or a shortcode (`video`, `figure`, `quote`) where one fits; otherwise keep the raw HTML and mention it. Never keep `<script>`, event-handler attributes (`onclick=`...), or iframes from unknown sources without asking |
| `<blockquote class="cite">` | Already a `>` quote; nothing to do (use `{{<long-quote>}}` only for longer texts) |

Then search the result for leftovers:

```bash
grep -nE ':::|\{[.#][^}]*\}|\]\{|\\['"'"'".@$]|\*\*\*\*|<(span|div|p|br|font|a) |^#### |^ *-{5,} |\^[a-z]+\^' content/posts/YYYY/MM/post.md
```

Finally, apply Chicago title case to the title and the headings:

```bash
python3 .claude/skills/blog-migration/chicago.py content/posts/YYYY/MM/post.md
```

It changes only letter case and prints every change, so check them against the rules in
step 3. **Commands, identifiers, and tool names keep their spelling** -- title case
applies to the prose around them (`Enhanced show interfaces Command`, `Fix Bugs in EEM
action cli Implementation`, `Growing Beyond Ansible host_vars and group_vars`,
`Testing bgpipe with netlab`). The script keeps words with underscores, lowercase
phrases the post formats as commands (backticks, bold, `<code>`), and hyphenated keywords
that appear in commands or code blocks (`running-config`, `next-hop-self`); ordinary
words used as nouns are capitalized (`Why Is the First Ping Lost?`). `review:` lines flag
what it can't decide reliably:

* `phrasal`: phrasal verbs it capitalized (`Set Up`; wrong when the word is a
  preposition, as in `Switching over VXLAN`);
* `ambiguous`: short prepositions it lowercased that might be adverbs;
* `after-command`: a word it capitalized after a command word (`show`, `git`, `ip`...)
  -- restore the lowercase spelling when the two words are a literal command
  (`git config`, `show interfaces`), keep the capital when it's prose (`show Commands`).

It also can't recognize a lowercase acronym (`ospf` becomes `Ospf`), a command the post
never formats as one, or a product name it doesn't know -- fix those by hand and, for
product names, add them to `PROTECT_LOWER` in the script.

### 5. Verify

`verify.sh` (next to this file) runs all the checks below for a list of posts:

```bash
bash .claude/skills/blog-migration/verify.sh <scratchpad>/verify content/posts/YYYY/MM/post ...
```

It reads the original HTML from `HEAD`; after the migration has been committed, set `BASE`
to the commit before it (`BASE=HEAD~1 bash .claude/skills/blog-migration/verify.sh ...`).
It prints titles, titles and headings that don't follow the Chicago style (should be
empty after step 4), leftover artifacts, `md-check.py` errors,
non-spelling `vale` findings, text differences (shortcode braces, typographic quotes,
ellipses, and image placeholders filtered out), and per-page box/figure counts compared
with the HTML original. Investigate every remaining text difference and count mismatch.
Known false alarm: `pandoc` joins the paragraph after a `<!--more-->` line to the previous
one in its plain-text output, so the first paragraphs of the post look reordered (Hugo
renders them correctly).

The individual checks:

1. **No text lost or added** -- compare the plain text of the original and the migration:

   ```bash
   S=<scratchpad>; P=content/posts/YYYY/MM/post
   # awk 'n>=2; /^---$/{n++}' drops the front matter
   git show HEAD:$P.html | awk 'n>=2; /^---$/{n++}' | pandoc -f html -t plain --wrap=none > $S/old.txt
   awk 'n>=2; /^---$/{n++}' $P.md | pandoc -f markdown -t plain --wrap=none > $S/new.txt
   git diff --no-index --word-diff=plain $S/old.txt $S/new.txt
   ```

   Expect only differences caused by shortcodes, figure captions, headings, and escapes.
   Anything else means the conversion (or your cleanup) changed the content.
2. **Checks:** `tools/md-check.py <file>.md` must report no errors other than the
   series-based landing page false positive (see step 3). Old posts can also trigger
   warnings you shouldn't fix: afternoon publication times and publication dates shared
   with another (HTML) post. Run `vale <file>.md`; old posts trigger many spelling errors
   (command words like `ip`/`bgp`, names, technical terms) -- add legitimate terms only if
   the user agrees, and report (don't silently fix) real typos.
3. **Rendering:** build into the scratchpad and inspect the generated page:

   ```bash
   hugo --quiet -d <scratchpad>/public     # ~10 seconds
   ```

   The page is at `<scratchpad>/public/<url path>` (from the `url` field, for example
   `2011/08/post-name/index.html` or `2011/08/post-name.html`). Grep it for leftover
   `{{<`, `:::`, `{.`, and `\` characters, check that figures point to existing files
   in `static/`, and that the summary (the text before `<!--more-->`) is a complete
   paragraph. Posts whose `url` ends in `.html` don't get an `index.md.txt` Markdown copy
   (expected). Check that CLI commands in the text kept straight quotes.
4. **Links:** `links.sh` (next to this file) collects the external links of the migrated posts and
   checks them as described below (`https://` first, two user agents, effective URL and page title):
   `bash .claude/skills/blog-migration/links.sh <scratchpad>/links content/posts/YYYY/MM/*.md > <scratchpad>/linkres.txt`.
   Review every line: a `200` that ends on a different URL or a generic title is a dead link.
   For every `http://` link, try the `https://` variant (`curl -sL -m 15`) and
   switch only if it returns 200 *and* lands on the same content -- a redirect to a search
   or home page (Cisco documentation does that) isn't a working link. Check the existing
   `https://` links too; they can be dead as well. Skip URLs embedded in `web.archive.org`
   links; they're archive targets, not links. Some sites reject curl's default user agent
   (403) and others reject browser-like ones, so try both before calling a link dead.

   **Dead links and links that return generic pages** (checked over both `http://` and
   `https://`; a page title is a quick way to spot generic pages) get replaced with an
   archive.org copy from the time the post was published:

   * `archive.py` (next to this file) does the next two steps for a list of `<url> <YYYYMMDD>`
     lines (the date is the post's publication date) and prints each snapshot with its page title:
     `python3 .claude/skills/blog-migration/archive.py <scratchpad>/arch.txt`. The manual way:
   * Find the snapshot closest to the post date with
     `https://archive.org/wayback/available?url=<url>&timestamp=<YYYYMMDD>`. When it
     returns nothing, try the CDX API, which finds more captures:
     `https://web.archive.org/cdx/search/cdx?url=<url-encoded url>&filter=statuscode:200&fl=timestamp,original`.
   * Open the snapshot and check its title: it must show the original content, not an
     error page, a redirect, or a login page.
   * Use the format the blog already uses -- the archived URL plus an `(archived)` marker
     after the link: `[text](https://web.archive.org/web/<timestamp>/<original url>) (archived)`.
   * When there's no usable snapshot, remove the link and keep its text (the policy agreed
     with the author), and list it in the report. That includes WebCite
     (`webcitation.org`) links: WebCite served its archives through session-based frames,
     so neither the site nor its archive.org copies contain the archived pages.
   * Sites that block automated checks (LinkedIn returns 999) can't be verified; leave
     those links alone and mention them.

### 6. Report

Tell the user which post(s) you migrated, on which branch, what you changed beyond the
converter output, which `<tag>_tag` sections you chose (and why), and anything you
couldn't resolve (lost highlighting, raw HTML you kept, suspected typos, vale findings).
Offer the published URL (`https://blog.ipspace.net/<url path>`) so the author can compare
it with the local preview (`hugo server`, then the same path on `http://localhost:1313/`).

## Batches

For several posts, run the converter on all of them, then run `clean.py` (next to this
file) on the whole batch:

```bash
python3 .claude/skills/blog-migration/clean.py . content/posts/YYYY/MM/post ...
```

It applies the mechanical fixes from steps 3 and 4: it restores the original front matter
(with single-line, deduplicated `tags`, so the title and multi-line fields come back
unmangled), wraps the paragraphs that had a box class in the HTML, maps leftover `:::`
blocks, turns images into `figure` shortcodes (largest local variant), removes spans and
attributes, fixes corrections and superscripts, shifts `####` headings when the post has
no `###`, and removes needless escapes (keeping `\"` in bold and code). It prints what it
couldn't handle: boxes it couldn't place, unknown `:::` classes, and `separator` divs with
text (possible figure captions). **It doesn't replace the review:** afterwards, go
through every post against the HTML (the remaining artifacts differ per post; a small
Python script that applies exact, count-checked replacements per file works well), add
`<tag>_tag` fields, run `chicago.py`, then `verify.sh` on the whole batch, `links.sh`
and `archive.py` for the links, and report per post.

Run `md-check.py` on the whole batch: a migrated post that shares its publication date with another post is an error the HTML version never triggered. The author accepts these overlaps for old posts; mention them in the report instead of changing the date.

To prepare several batches for review at once, give each batch its own branch and
worktree (`git worktree add -b <branch> /tmp/<dir> master`) and keep the commit message
in that worktree's git directory (`$(git rev-parse --git-dir)/CLAUDE_COMMIT_MSG`), so the
author can review, commit, and merge them one at a time. Keep a batch to a size the author can review in one sitting
(around 10 posts) unless asked otherwise.

The author may delete some of the migrated posts as irrelevant. After that, check that
nothing links to them (`grep -rn <slug> content layouts themes`, plus a Hugo build to
catch links rendered in list pages through post summaries) and that no series or landing
page section became empty. Leave generated files (`data/*.json`, `comments/`) alone;
`tools/publish` regenerates `data/`.
