---
name: blog-migration
description: Migrate legacy HTML blog posts (mostly Blogger imports in content/posts/YYYY/MM/*.html) to Markdown, the agent equivalent of the author's "blog migrate" command. Use when asked to migrate, convert an old blog post or a set of them, when a task (series tagging, link fixes, edits) requires converting an HTML post first, or when the user gives a blog.ipspace.net URL of a post that's still in HTML and asks for it to be migrated.
---

# Migrating legacy HTML blog posts to Markdown

About 1,900 posts in `content/posts/` are still HTML files with YAML front matter
(Blogger imports). The author migrates them one at a time with `blog migrate <file>`
(`tools/blog-util.sh`), which:

1. strips a `https://blog.ipspace.net/` or `http://localhost:1313/` prefix from the argument,
2. runs `tools/migrate-post.py <file>.html`, which
   * splits the HTML body on `<!--more-->` and converts each part with
     `pandoc --from=html --to=markdown+definition_lists --column=9999 --wrap=none`,
   * maps `pandoc` `:::` blocks to shortcodes: `jump-link` → `{{<jump>}}`, `note` → `{{<note>}}`,
     `info` → `{{<note info>}}`, `warn` → `{{<note warn>}}`,
   * title-cases the `title` (Python `titlecase`),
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
(images, code printouts, tables, `<p class=...>` boxes, updates).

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
  converter wrote them. Check that the title-cased `title` didn't mangle acronyms or
  product names (`titlecase` handles most, but compare with the original title).
* **Tag sub-categories:** for every tag that has a landing page
  (`content/tags/<tag-slug>/_index.md`), the post needs a `<tag-slug>_tag: <section>`
  field (see AGENTS.md). The HTML post never needed it, so a migrated post is the place
  where `md-check.py` starts complaining. Pick the section from the landing page's
  `series-listing tag="..."` values based on the post content; if it's not obvious, ask
  the user (list the candidate sections) rather than guess.
* Leave any existing `series`, `*_tag`, or `needs_fix` fields alone.

### 4. Clean up the body

Compare the Markdown with the original HTML and fix these known converter artifacts:

| Artifact in the Markdown | Fix |
|---|---|
| `<!--more-->` splitting a sentence or paragraph (the HTML had it inside a `<p>`) | Rejoin the text; put `<!--more-->` on its own line after the paragraph it ended |
| Lost box classes: `pandoc` drops the class of `<p class="note/info/warn/more/update">`, so those paragraphs become plain text | Wrap them: `note` → `{{<note>}}…{{</note>}}`, `info` and `more` → `{{<note info>}}`, `warn` → `{{<note warn>}}`, `update` → `{{<note update>}}`. Single paragraphs go on one line (`{{<note info>}}text{{</note>}}`) |
| `::: update`, `::: more`, other leftover `:::` fences | Same mapping as above; no `:::` may remain |
| Images: `::: separator` / `::: {.separator ...}` blocks with `[![](/YYYY/MM/s400-x.png){border="0" ...}](/YYYY/MM/s1600-x.png){imageanchor="1" ...}` | `{{<figure src="/YYYY/MM/s1600-x.png">}}` -- use the largest variant that exists in `static/YYYY/MM/`. Text under the image in the same `separator` div becomes `caption="..."` (escape `"` in it). Images not in a `separator` div get the same treatment |
| Inline `pandoc` attributes and spans: `{border="0"}`, `{.high}`, `[text]{.corr}`, `{#id}` on headings | Remove the attributes; `[text]{.high}` → `**text**`, other spans → plain `text` |
| `#### Heading` (Blogger used `<h4>`) | `### Heading`, in Title Case like the post title (`titlecase` gives a good start) |
| `` ``` code `` / `` ``` {.code} `` fences | Leave them -- they're common in Markdown posts. Bold/highlight inside `<pre>` printouts is lost; that's accepted, but mention it if the highlighting carried meaning the text now lacks |
| `pandoc` simple/grid tables (columns aligned with spaces and `----` rules) | Hugo's Markdown renderer doesn't render them: convert to a pipe table (`\| a \| b \|` with a `\|---\|` separator) |
| Unneeded backslash escapes: `\'`, `\"`, `\...`, `\@`, `\$` | Remove the backslash. Keep escapes that matter in Markdown (`\*`, `\_`, `\[`, `\|` in tables, `\<`) |
| Empty or split emphasis: `****`, `**foo** **bar**` | Remove empty markers; merge adjacent bold runs |
| `-   item` lists with extra spaces | Fine as is; don't reformat |
| Raw HTML that survived (`<span>`, `<div>`, `<br>`, `<iframe>`, embedded tweets, `<script>`) | Replace with Markdown or a shortcode (`video`, `figure`, `quote`) where one fits; otherwise keep the raw HTML (unsafe rendering is enabled) and mention it |
| `<blockquote class="cite">` | Already a `>` quote; nothing to do (use `{{<long-quote>}}` only for longer texts) |

Then search the result for leftovers:

```bash
grep -nE ':::|\{[.#][^}]*\}|\]\{|\\['"'"'".@$]|\*\*\*\*|<(span|div|p|br|font|a) |^#### |^ *-{5,} ' content/posts/YYYY/MM/post.md
```

### 5. Verify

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
2. **Checks:** `tools/md-check.py <file>.md` must report no errors (missing `<tag>_tag`
   is an error). Run `vale <file>.md`; old posts often trigger spelling errors -- add
   legitimate technical terms only if the user agrees, and report (don't silently fix)
   real typos.
3. **Rendering:** build into the scratchpad and inspect the generated page:

   ```bash
   hugo --quiet -d <scratchpad>/public     # ~10 seconds
   ```

   The page is at `<scratchpad>/public/<url path>` (from the `url` field, for example
   `2011/08/post-name/index.html` or `2011/08/post-name.html`). Grep it for leftover
   `{{<`, `:::`, `{.`, and `\` characters, check that figures point to existing files
   in `static/`, and that the summary (the text before `<!--more-->`) is a complete
   paragraph. Posts whose `url` ends in `.html` don't get an `index.md.txt` Markdown copy
   (expected).

### 6. Report

Tell the user which post(s) you migrated, on which branch, what you changed beyond the
converter output, which `<tag>_tag` sections you chose (and why), and anything you
couldn't resolve (lost highlighting, raw HTML you kept, suspected typos, vale findings).
Offer the published URL (`https://blog.ipspace.net/<url path>`) so the author can compare
it with the local preview (`hugo server`, then the same path on `http://localhost:1313/`).

## Batches

For several posts, migrate and clean them one by one (the artifacts differ per post), run
`md-check.py` on all of them, build once, and report per post. Keep a batch to a size the
author can review in one sitting (around 10 posts) unless asked otherwise.
