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
* Note/Warning boxes (a bold "Note" or "Warning" paragraph followed by the text) -> {{<note>}}
* The "by Ivan Pepelnjak" byline and the "Chapter 1, PAGE n" footer are removed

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
s = re.sub(r'HYPERLINK "([^"]+)" *<span[^>]*>(.*?)</span>', r'<a href="\1">\2</a>', s)
s = re.sub(r'HYPERLINK \\?"([^"\\]+)\\?" *', r'@@LINK \1@@', s)
s = re.sub(r' *REF _Ref\d+ \\h *', ' ', s)
s = re.sub(r'(?s)<p class="p\d+">\s*by\s+(<a[^>]*>)?\s*Ivan Pepelnjak.*?</p>', '', s, count=1)
s = re.sub(r'(?s)<p class="p\d+">Chapter \d+, *PAGE \d+</p>', '', s)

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
i = 0
while i < len(paras):
  cls, body = paras[i]
  t = text(body)
  if cls in CODE:
    code.append(html.unescape(re.sub(r'<(?!br)[^>]+>', '', body).replace('<br>', '')).rstrip())
    i += 1
    continue
  flush()
  m = re.match(r'(Figure|Listing)\s+SEQ \w+ \\\* MERGEFORMAT (\d+)$', t)
  if m:
    kind, num = m.groups()
    cap = text(paras[i + 1][1]) if i + 1 < len(paras) else ''
    i += 2
    if kind == 'Figure':
      pic = ''
      if i < len(paras):
        p = re.search(r'INCLUDEPICTURE "([^"]+)"', paras[i][1])
        if p:
          pic = p.group(1).rsplit('/', 1)[-1].replace('%20', ' ')
          i += 1
      out.append('<p>@@FIGURE %s%s @@CAPTION Figure %s: %s@@</p>' % (prefix, pic, num, cap))
    else:
      out.append('<p>@@CC Listing %s: %s@@</p>' % (num, cap))
    continue
  if t in ('Note', 'Warning', 'Info') and i + 1 < len(paras):
    kind = {'Note': '', 'Warning': ' warn', 'Info': ' info'}[t]
    out.append('<p>@@NOTE%s@@</p><p>%s</p><p>@@/NOTE@@</p>' % (kind, paras[i + 1][1]))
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
# a caption followed by its code block: no blank line in between
md = re.sub(r'(\{\{</cc>\}\})\n\n```', r'\1\n```', md)
# italic-only paragraphs are section headings (bold-only ones are subsections)
md = re.sub(r'(?m)^\*([^*\n]+)\*$', r'## \1', md)
md = re.sub(r'(?m)^\*\*([^*\n]+)\*\*$', r'### \1', md)
md = md.replace('---', ' -- ').replace('\\\n', '\n')
md = re.sub(r'\( +', '(', md)
# the first heading is the article title
md = re.sub(r'^## ', '# ', md.lstrip(), count=1)
md = re.sub(r'\n{3,}', '\n\n', md).strip() + '\n'
print(md, end='')
if '@@' in md or re.search(r'HYPERLINK|MERGEFORMAT|INCLUDEPICTURE|_Ref\d', md):
  print('WARNING: leftover field codes or placeholders in the output', file=sys.stderr)
