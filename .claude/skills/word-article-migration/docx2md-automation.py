#!/usr/bin/env python3
"""Convert an automation-site Word article (2016/2017 template) to blog Markdown.

    docx2md.py <article.docx> <media-dir> > article.md

Spaces in "code" paragraphs are turned into non-breaking spaces before pandoc sees them
(pandoc collapses runs of spaces), automation-styles.lua maps the paragraph styles and turns them back.
"""
import os, re, subprocess, sys, tempfile, zipfile

src, media = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))

def protect(xml):
  def para(m):
    p = m.group(0)
    if '<w:pStyle w:val="code"/>' not in p:
      return p
    p = re.sub(r'(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)', lambda t: t.group(1) + t.group(2).replace(' ', '\u00a0') + t.group(3), p)
    return p.replace('<w:tab/>', '<w:t xml:space="preserve">\u00a0\u00a0\u00a0\u00a0</w:t>')
  return re.sub(r'<w:p[ >].*?</w:p>', para, xml, flags=re.S)

with tempfile.TemporaryDirectory() as tmp:
  out = os.path.join(tmp, 'a.docx')
  with zipfile.ZipFile(src) as zi, zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zo:
    for item in zi.infolist():
      data = zi.read(item.filename)
      if item.filename == 'word/document.xml':
        data = protect(data.decode('utf-8')).encode('utf-8')
      zo.writestr(item, data)
  md = subprocess.run(['pandoc', '-f', 'docx+styles', '-t', 'markdown-smart', '--wrap=none',
                       f'--lua-filter={here}/automation-styles.lua', f'--extract-media={media}', out],
                      capture_output=True, text=True, check=True).stdout

# pandoc escapes in Markdown that the blog doesn't need
md = re.sub(r"\\(['\"@$])", r'\1', md)
md = md.replace('\\...', '...')
md = re.sub(r'(?m)^``` *$', '```', md)
md = re.sub(r'\{\{&lt;|\{\{\\<', '{{<', md)

# straight quotes outside code blocks (the blog's typographer renders them)
parts = re.split(r'(?ms)(^```.*?^```$)', md)
for i in range(0, len(parts), 2):
  parts[i] = parts[i].replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
for i in range(2, len(parts), 2):
  if parts[i] and not parts[i].startswith('\n\n'):
    parts[i] = '\n' + parts[i].lstrip('\n') if parts[i].startswith('\n') else parts[i]
    parts[i] = '\n' + parts[i] if not parts[i].startswith('\n\n') else parts[i]
for i in range(1, len(parts), 2):
  if parts[i-1] and not parts[i-1].endswith('\n\n'):
    parts[i-1] = parts[i-1].rstrip('\n') + '\n\n'
md = ''.join(parts)
# single-paragraph boxes on one line, multi-paragraph boxes without blank lines around the shortcodes
def box(m):
  inner = m.group(2).strip()
  if '\n' not in inner:
    return '%s%s{{</note>}}' % (m.group(1), inner)
  return '%s\n%s\n{{</note>}}' % (m.group(1), inner)
md = re.sub(r'(?s)(\{\{<note[^>]*>\}\})\n\n(.*?)\n\n\{\{</note>\}\}', box, md)
sys.stdout.write(md)
