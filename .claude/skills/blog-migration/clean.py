#!/usr/bin/env python3
"""Generic cleanup of tools/migrate-post.py output.

Usage: clean.py <repo or worktree> <post> ...
       <post> = YYYY/MM/slug, content/posts/YYYY/MM/slug[.md|.html]
       The original HTML is read from git (BASE environment variable, default HEAD).


* front matter: original HTML front matter with tags rewritten as one line
* boxes: paragraphs that had class note/info/more/warn/update/important in the HTML
* images: separator blocks and linked thumbnails -> figure shortcodes (largest variant)
* spans/attributes, corrections, superscripts, #### headings, needless escapes
Prints what it couldn't handle. Review every file afterwards.
"""
import os, re, subprocess, sys

W = sys.argv[1]
os.chdir(W)
BASE = os.environ.get('BASE', 'HEAD')
BOX = { 'note': 'note', 'info': 'note info', 'more': 'note info', 'warn': 'note warn', 'update': 'note update', 'important': 'note' }

def norm(s):
  s = re.sub(r'\{\{<[^>]*>\}\}|<!--more-->', '', s)
  s = re.sub(r'[^a-z0-9]+', '', s.lower())
  return s

def md_of(html):
  return subprocess.run(['pandoc', '-f', 'html', '-t', 'markdown', '--wrap=none', '--column=9999'], input=html, capture_output=True, text=True).stdout.strip()

def largest(src, href):
  for cand in (href, src):
    if cand and cand.startswith('/'):
      for v in ('s1600-', 's2000-', 's1200-', 's800-', 's640-', 's400-'):
        c = re.sub(r'/s\d+-', '/' + v, cand)
        if os.path.exists('static' + c):
          return c
      if os.path.exists('static' + cand):
        return cand
  return href or src

for post in sys.argv[2:]:
  post = re.sub(r'^(.*/)?content/posts/', '', post)
  post = re.sub(r'\.(md|html)$', '', post)
  p = f'content/posts/{post}.md'
  html = subprocess.run(['git', 'show', f'{BASE}:content/posts/{post}.html'], capture_output=True, text=True).stdout
  ofm, obody = re.match(r'---\n(.*?)\n---\n(.*)', html, re.S).groups()
  t = open(p).read()
  nfm, body = re.match(r'---\n(.*?)\n---\n(.*)', t, re.S).groups()
  issues = []

  # --- front matter: keep the original, rewrite tags as a single line
  m = re.search(r'(?m)^tags:[ \t]*\[(.*?)\][ \t]*$', ofm)
  if m:
    tags = [x.strip().strip('"\'') for x in m.group(1).split(',') if x.strip()]
  else:
    m = re.search(r'(?m)^tags:[ \t]*\n((?:[ \t]*- .*\n?)*)', ofm + '\n')
    tags = [re.sub(r'^\s*- ', '', x).strip().strip('"\'') for x in m.group(1).splitlines() if x.strip()] if m else []
  seen = []
  for x in tags:
    if x and x not in seen: seen.append(x)
  fm = ofm
  if m:
    fm = fm[:m.start()] + 'tags: [ ' + ', '.join(seen) + ' ]' + ('\n' if fm[m.start():m.end()].endswith('\n') else '') + fm[m.end():]
  fm = fm.rstrip('\n')

  # --- ::: blocks produced by pandoc for divs the converter didn't map
  def fence(m):
    cls, inner = m.group(1), m.group(2).strip()
    c = re.search(r'\.?([a-z]+)', cls).group(1)
    if c == 'separator':
      return inner
    if c in BOX:
      return '{{<%s>}}\n%s\n{{</%s>}}' % (BOX[c], inner, BOX[c].split()[0])
    issues.append(f'::: {cls}')
    return m.group(0)
  body = re.sub(r'(?ms)^:::+ *(\{[^}\n]*\}|[a-z]+)\s*\n(.*?)\n:::+ *$', fence, body)

  # --- images
  def img(m):
    src, href = m.group('src'), m.group('href')
    s = largest(src, href)
    return '{{<figure src="%s">}}' % s
  body = re.sub(r'\[!\[[^\]]*\]\((?P<src>[^) ]+)[^)]*\)(?:\{[^}]*\})?\]\((?P<href>[^) ]+)[^)]*\)(?:\{[^}]*\})?', img, body)
  body = re.sub(r'!\[[^\]]*\]\((?P<src>[^) ]+)[^)]*\)(?:\{[^}]*\})?(?P<href>)', img, body)
  # caption = a line right after a figure inside the former separator (only when the HTML had text in the separator div)
  for sep in re.findall(r'(?s)<div class="separator"[^>]*>(.*?)</div>', obody):
    txt = re.sub(r'<[^>]+>', ' ', sep).strip()
    if txt:
      issues.append(f'separator caption? "{txt[:60]}"')

  # --- boxes from <p class=...> / <div class=...>
  # (the converter writes <!--more--> between two paragraphs without blank lines: split them for the matching)
  body = body.replace('\n<!--more-->\n', '\n\n<!--more-->\n')
  for tag, cls, inner in re.findall(r'(?s)<(p|div) class="(note|info|more|warn|update|important)"[^>]*>(.*?)</\1>', obody):
    md = md_of(inner)
    key = norm(md)[:80]
    paras = body.split('\n\n')
    hit = [i for i, x in enumerate(paras) if key and norm(x).startswith(key[:60])]
    if len(hit) == 1:
      i = hit[0]
      x = paras[i]
      if x.lstrip().startswith('{{<note'):
        continue
      lead = ''
      if x.startswith('<!--more-->\n'):
        lead, x = '<!--more-->\n', x[len('<!--more-->\n'):]
      sc = BOX[cls]
      if '\n' in x.strip():
        paras[i] = lead + '{{<%s>}}\n%s\n{{</%s>}}' % (sc, x.strip(), sc.split()[0])
      else:
        paras[i] = lead + '{{<%s>}}%s{{</%s>}}' % (sc, x.strip(), sc.split()[0])
      body = '\n\n'.join(paras)
    else:
      issues.append(f'box {cls} not placed ({len(hit)} matches): {md[:60]}')

  body = body.replace('\n\n<!--more-->\n', '\n<!--more-->\n')

  # --- spans and attributes
  body = re.sub(r'\[([^\]]+)\]\{\.high\}', r'**\1**', body)
  body = re.sub(r'~~([^~]+)~~\s*\[([^\]]+)\]\{\.(?:underline|corr)\}', r'~~\1~~ \2', body)
  body = re.sub(r'\[([^\]]+)\]\{\.(?:corr|underline)\}', r'\1', body)
  body = re.sub(r'([0-9])\[(st|nd|rd|th)\]\{style="vertical-align: super[^"]*"\}', r'\1{{<sup>}}\2{{</sup>}}', body)
  body = re.sub(r'([0-9])\^(st|nd|rd|th)\^', r'\1{{<sup>}}\2{{</sup>}}', body)
  body = re.sub(r'\{(?:border|height|width|style|imageanchor)=[^}]*\}', '', body)
  body = re.sub(r'(?m)^(#+ .*?)\s*\{#[^}]*\}\s*$', r'\1', body)

  # --- headings
  if re.search(r'(?m)^#### ', body) and not re.search(r'(?m)^### ', body):
    body = re.sub(r'(?m)^#### ', '### ', body)

  # --- escapes (keep \" inside bold/code)
  body = re.sub(r"\\(['@$])", r'\1', body)
  body = body.replace('\\...', '...')
  def unq(seg):
    return seg.replace('\\"', '"')
  parts = re.split(r'(\*\*[^*\n]+\*\*|`[^`\n]+`|```.*?```)', body, flags=re.S)
  body = ''.join(x if i % 2 else unq(x) for i, x in enumerate(parts))

  # --- empty emphasis, split bold runs
  body = body.replace('****', '')
  body = re.sub(r'\*\*([^*\n\[\]]+)\*\* \*\*([^*\n\[\]]+)\*\*', r'**\1 \2**', body)
  body = re.sub(r'\*\*\[([^\]]*?)\*\*\]\(', r'[**\1**](', body)   # bold link text split across the bracket

  open(p, 'w').write('---\n' + fm + '\n---\n' + body)
  left = re.findall(r':::|\{[.#][^}]*\}|\]\{|\\[\'".@$]|<(?:span|div|p|br|font|a) |^#### |\^[a-z]+\^', body, re.M)
  print(post, 'issues:', issues, 'leftovers:', left[:5])
