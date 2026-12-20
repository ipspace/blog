#!/usr/bin/env python3
"""Convert an old Word (.doc/.docx/.rtf) article into blog-flavored Markdown.

    doc2md.py <article.doc> <image-url-prefix> > draft.md

<image-url-prefix> is the URL prefix of the images, for example /kb/Internet/BFD/

The script uses macOS textutil to convert the document to HTML, cleans up the
Word field codes, and converts the result with pandoc. It handles:

* HYPERLINK fields -> Markdown links
* "Figure N" captions + INCLUDEPICTURE fields -> {{<figure>}} with a "Figure N: caption" caption
* "Listing N" captions + Courier New paragraphs -> {{<cc>}}Listing N: caption{{</cc>}} + code fence,
  with the column alignment preserved (pandoc would collapse the &nbsp; runs)
* REF fields (cross-references) -> plain text ("Figure 2")
* Tables -> pipe tables followed by {.fmtTable}; "Table N" captions -> {{<cc table>}}Table N: caption{{</cc>}}
* Note/Warning boxes (a bold "Note" or "Warning" paragraph followed by the text) -> {{<note>}};
  "Technical detail", "Design tip", "Debugging hint", "Definitions" boxes -> {{<note info>}} and "Rule"
  boxes -> {{<note>}}, starting with the bold label
* The "by Ivan Pepelnjak" byline, the author bio ("Ivan Pepelnjak, CCIE#1354, ..."), the "Links to be
  inserted..." note, and page footers ("Chapter 1, PAGE n", "© Copyright ... Page PAGE n") are removed

It can't recover bulleted and numbered lists: textutil gives list items the same
paragraph style as body text. Rebuild them by hand (see SKILL.md).
"""
import html
import re
import subprocess
import sys

doc, prefix = sys.argv[1], sys.argv[2]
s = subprocess.run(['textutil', '-convert', 'html', '-stdout', doc],
                   capture_output=True, text=True, check=True).stdout

# Paragraph classes using a monospaced font are code
style = re.search(r'(?s)<style[^>]*>(.*?)</style>', s)
CODE = set(re.findall(r'p\.(p\d+) \{[^}]*(?:Courier|Consolas|Lucida Console|monospace)', style.group(1) if style else ''))

s = s.replace('\xa0', ' ')
s = re.sub(r'<span class="Apple-converted-space">( *)</span>', r'\1', s)
# Word fields
s = re.sub(r'HYPERLINK "([^"]+)" \\l "([^"]+)" *', r'HYPERLINK "\1#\2" ', s)   # link to an anchor
s = re.sub(r'(HYPERLINK "[^"]+" *)</span>', r'</span>\1', s)   # field inside a span, link text in the next one
s = re.sub(r'HYPERLINK "([^"]+)" *((?:</?[bi]>)*)<span[^>]*>(.*?)</span>', r'\2<a href="\1">\3</a>', s)
# hyperlink text without a span: the rest of the paragraph is the link text
s = re.sub(r'HYPERLINK "([^"]+)" *([^<]+)</p>', r'<a href="\1">\2</a></p>', s)
s = re.sub(r'HYPERLINK \\?"([^"\\]+)\\?" *', r'@@LINK \1@@', s)
s = re.sub(r' *REF _Ref\d+ \\h *(?:\\\* MERGEFORMAT *)?', ' ', s)
# author bio and editorial notes at the end of the article
s = re.sub(r'(?s)<p class="p\d+">(?:(?!</p>).)*CCIE#1354(?:(?!</p>).)*</p>', '', s)
s = re.sub(r'(?s)<p class="p\d+">Links to be inserted after the article is published</p>', '', s)
s = re.sub(r'(?s)<p class="p\d+">\s*by\s+(<a[^>]*>)?\s*Ivan Pepelnjak.*?</p>', '', s, count=1)
s = re.sub(r'(?s)<p class="p\d+">[^<]*(?:<span[^>]*>[^<]*</span>[^<]*)*PAGE \d+</p>', '', s)   # page footers

# Tables -> placeholder paragraphs (rendered as Markdown pipe tables after pandoc)
TABLES = []
def table(m):
  rows = []
  for tr in re.findall(r'(?s)<tr\b[^>]*>(.*?)</tr>', m.group(0)):
    cells = []
    for td in re.findall(r'(?s)<td\b[^>]*>(.*?)</td>', tr):
      inner = ' '.join(re.findall(r'(?s)<p\b[^>]*>(.*?)</p>', td)) or td
      md = subprocess.run(['pandoc', '-f', 'html', '-t', 'commonmark_x-raw_html', '--wrap=none'],
                          input=inner, capture_output=True, text=True).stdout.strip()
      cells.append(md.replace('|', '\\|').replace('\n', ' '))
    rows.append('| ' + ' | '.join(cells) + ' |')
  if rows:
    rows[0] = rows[0].replace('**', '')   # header cells are bold anyway
    rows.insert(1, '|' + ' --- |' * (rows[0].count(' | ') + 1))
  TABLES.append('\n'.join(rows))
  return '<p class="p0">@@TABLE%d@@</p>' % (len(TABLES) - 1)
s = re.sub(r'(?s)<table\b.*?</table>', table, s)

paras = re.findall(r'(?s)<p class="(p\d+)">(.*?)</p>', s)
out, code, pending = [], [], None

def text(body):
  return html.unescape(re.sub(r'<[^>]+>', '', body)).strip()

def flush():
  global code
  if code:
    out.append('<p>@@CODE%d@@</p>' % len(CODES))
    CODES.append('\n'.join(code).strip('\n'))
    code = []

CODES = []
# Sidebar boxes: a bold label paragraph followed by the box text -> (note type, label kept in the text)
BOXES = {'Note': ('', ''), 'Warning': (' warn', ''), 'Info': (' info', ''),
         'Technical detail': (' info', 'Technical detail'), 'Design tip': (' info', 'Design tip'),
         'Debugging hint': (' info', 'Debugging hint'), 'Definitions': (' info', 'Definitions'),
         'Rule': ('', 'Rule'), 'Important': ('', '')}
i = 0
while i < len(paras):
  cls, body = paras[i]
  t = text(body)
  if cls in CODE:
    code.append(html.unescape(re.sub(r'<(?!br)[^>]+>', '', body).replace('<br>', '')).rstrip())
    i += 1
    continue
  flush()
  m = re.match(r'(Figure|Listing|Table)\s+SEQ \w+ \\\* MERGEFORMAT (\d+)$', t)
  if m:
    kind, num = m.groups()
    cap = text(paras[i + 1][1]) if i + 1 < len(paras) else ''
    i += 2
    if kind == 'Figure':
      pic = ''
      if i < len(paras):
        p = re.search(r'INCLUDEPICTURE (?:"([^"]+)"|([^"\s\\]+))', paras[i][1])
        if p:
          # web-friendly file name: copy the image as <name with underscores> (see SKILL.md)
          pic = (p.group(1) or p.group(2)).rsplit('/', 1)[-1].replace('%20', ' ').replace(' ', '_')
          i += 1
      out.append('<p>@@FIGURE %s%s @@CAPTION Figure %s: %s@@</p>' % (prefix, pic, num, cap))
    else:
      out.append('<p>@@CC %s %s: %s@@</p>' % (kind, num, cap))
    continue
  if t in BOXES and i + 1 < len(paras):
    kind, label = BOXES[t]
    lead = '<b>%s:</b> ' % label if label else ''
    out.append('<p>@@NOTE%s@@</p><p>%s%s</p><p>@@/NOTE@@</p>' % (kind, lead, paras[i + 1][1]))
    i += 2
    continue
  if t:
    out.append('<p>%s</p>' % body)
  i += 1
flush()

md = subprocess.run(['pandoc', '-f', 'html', '-t',
                     'commonmark_x-raw_html-attributes-bracketed_spans-fenced_divs', '--wrap=none'],
                    input='\n'.join(out), capture_output=True, text=True, check=True).stdout
md = re.sub(r'@@FIGURE (\S+) @@CAPTION (.*?)@@',
            lambda m: '{{<figure src="%s" caption="%s">}}' % (m.group(1), m.group(2).replace('"', '&quot;')), md)
md = re.sub(r'@@CC (.*?)@@', r'{{<cc>}}\1{{</cc>}}', md)
md = re.sub(r'@@NOTE( \w+)?@@', lambda m: '{{<note%s>}}' % (m.group(1) or ''), md).replace('@@/NOTE@@', '{{</note>}}')
md = re.sub(r'@@CODE(\d+)@@', lambda m: '```\n%s\n```' % CODES[int(m.group(1))], md)
md = re.sub(r'@@TABLE(\d+)@@', lambda m: TABLES[int(m.group(1))] + '\n{.fmtTable}', md)
md = md.replace('{{<cc>}}Table ', '{{<cc table>}}Table ')   # table captions have no negative bottom margin
# a caption followed by its code block: no blank line in between
md = re.sub(r'(\{\{</cc>\}\})\n\n(```|\|)', r'\1\n\2', md)
# italic-only paragraphs are section headings (bold-only ones are subsections)
md = re.sub(r'(?m)^\*([^*\n]+)\*$', r'## \1', md)
md = re.sub(r'(?m)^\*\*([^*\n]+)\*\*$', r'### \1', md)
# unfilled NIL template headings ("Related learning solutions/products:" followed by INSERT or Please insert ...)
md = re.sub(r'(?m)^#+ Related learning \w+:\n+(?:[^\n]*INSERT|#+ Please insert \.\.\.)[^\n]*\n', '', md)
md = md.replace("\\'", "'")   # pandoc escapes straight apostrophes (code blocks are inserted later)
md = re.sub(r'(?<=\S)---(?=\S)', ' -- ', md).replace('\\\n', '\n')
md = re.sub(r'\( +', '(', md)
# the first heading is the article title
md = re.sub(r'^## ', '# ', md.lstrip(), count=1)
md = re.sub(r'\n{3,}', '\n\n', md).strip() + '\n'
print(md, end='')
if '@@' in md or re.search(r'HYPERLINK|MERGEFORMAT|INCLUDEPICTURE|_Ref\d', md):
  print('WARNING: leftover field codes or placeholders in the output', file=sys.stderr)
