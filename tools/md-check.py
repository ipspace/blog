#!/usr/bin/env python3
#
# Scan the blog posts and create metadata and template files
#
# - blog archive data files
# - tag cloud (TBD)
#

import sys
import os
import re
import argparse
import yaml
import json
import glob
from collections import Counter
from datetime import date, datetime, timezone
from termcolor import colored
import common
import tag_filter

LOGGING=False
VERBOSE=True
ERRORS=False

def parseCLI():
  parser = argparse.ArgumentParser(description='Check Markdown files (blog posts)')
  parser.add_argument('files', nargs='+',action='store',help='Files to check')
  parser.add_argument('--log', dest='logging', action='store_true',help='Enable basic logging')
  parser.add_argument('--verbose', dest='verbose', action='store_true',help='Enable more verbose logging')
  return parser.parse_args()

def reportError(err,path):
  global ERRORS
  print("%s in %s" % (err,path))
  ERRORS=True

#
# Tag spelling check
#
# Hugo maps tags to URLs (/tag/<slug>/) by lowercasing them and replacing spaces
# with hyphens. Tags with the same slug but different spelling ('EVPN' and 'evpn',
# or 'high availability' and 'high-availability') become separate terms writing
# into the same directory, so we compare the tags in the checked files with the
# tags used in the rest of the content (excluding the checked files, so a batch
# of files using a new spelling cannot outvote the existing one)
#
TAG_INDEX = None

def tag_slug(tag: str) -> str:
  return re.sub(r'[\s_-]+', '-', tag.strip().lower())

def build_tag_index(exclude: set) -> dict:
  index = {}                            # slug => Counter(spelling => number of files)
  for root, _, files in os.walk('content'):
    for f in files:
      path = os.path.join(root,f)
      if not f.endswith(('.md','.html')) or os.path.realpath(path) in exclude:
        continue
      try:
        (frontmatter,_) = common.read_blog_post(path)
      except Exception:
        continue
      if not isinstance(frontmatter,dict) or not isinstance(frontmatter.get('tags'),list):
        continue
      for t in frontmatter['tags']:
        if isinstance(t,str):
          index.setdefault(tag_slug(t),Counter())[t] += 1
  return index

def check_tag_spelling(tag: str, path: str) -> None:
  global TAG_INDEX
  if TAG_INDEX is None:
    TAG_INDEX = build_tag_index({ os.path.realpath(f) for f in args.files })
  known = TAG_INDEX.get(tag_slug(tag))
  if not known:
    print(f"Warning: new tag {tag!r} in {path} (try to use existing tags)")
    return
  (best,count) = known.most_common(1)[0]
  if tag != best:
    reportError(f"Tag {tag!r} should be spelled {best!r} (used in {count} files)",path)

#
# Markdown shortcode variants
#
# Hugo renders a Markdown copy of every Markdown page (index.md.txt). A shortcode
# without a Markdown variant (<name>.markdown.txt) next to its HTML template would
# embed its HTML output in that copy.
#
SHORTCODE_DIRS = [ 'layouts/shortcodes', 'themes/ipspace/layouts/shortcodes' ]
SHORTCODE_RE = re.compile(r'\{\{[<%]-?\s*([\w-]+)')  # Skips closing tags and {{</* comments */>}}
SHORTCODES = None

def read_shortcodes() -> dict:
  shortcodes = {}                       # name => has a Markdown variant
  for d in SHORTCODE_DIRS:
    if not os.path.isdir(d):
      continue
    for f in os.listdir(d):
      name = f.split('.')[0]
      shortcodes[name] = shortcodes.get(name,False) or f.endswith('.markdown.txt')
  return shortcodes

def check_shortcodes(text: str, path: str) -> None:
  global SHORTCODES
  if SHORTCODES is None:
    SHORTCODES = read_shortcodes()
  for name in sorted(set(SHORTCODE_RE.findall(text))):
    if SHORTCODES.get(name) is False:   # Ignore unknown (Hugo built-in) shortcodes
      reportError(f"Shortcode {name!r} has no Markdown variant ({name}.markdown.txt)",path)

#
# Summary break check
#
# Without the <!--more--> marker (or 'summary' front matter), Hugo generates the
# summary displayed on list pages from the first paragraphs of the post that
# contain at least summaryLength words. Posts longer than that should have an
# explicit summary break.
#
# The word count is an approximation: we split the text into blocks separated by
# blank lines, remove the markup that Hugo doesn't render as text (or renders
# elsewhere), and count whitespace-separated words like Hugo does. Hugo ends the
# auto-summary at a block boundary, so the post needs a summary break if:
#
# * There's anything (including figures or shortcodes) after the block in which
#   the word count reaches summaryLength, or
# * That block is a blockquote (the summary would end within the quote)
#
# The check errs on the side of caution: Hugo counts words in the rendered HTML,
# and sometimes includes trailing non-paragraph elements in the summary. Adding a
# <!--more--> to the end of a post is always safe.
#
SUMMARY_LENGTH = None                   # summaryLength from config.yaml (read on first use)

MARKUP_RE = re.compile(r"""
    \{\{ [<%] .*? [>%] \}\}             # Shortcode tags like {{<figure ...>}} or {{%/note%}}
                                        # (non-greedy, can span lines; content between
                                        # opening and closing tags is kept)
  | \] \( [^)]* \)                      # Link target: the '](url)' part of [text](url),
                                        # keeping the link text
  | < [^>]+ >                           # HTML tags and comments (up to the first '>')
  | ^ \[\^ [^\]]+ \]: [^\n]*            # Footnote definitions ([^id]: text) -- Hugo
                                        # moves them to the end of the page. Not using
                                        # '.*' because '.' matches newlines (re.S)
  """, re.M | re.S | re.X)              # ^ matches at line starts, '.' matches newlines,
                                        # whitespace and comments in the pattern are ignored

def check_summary_break(text: str, path: str) -> None:
  global SUMMARY_LENGTH
  if SUMMARY_LENGTH is None:
    SUMMARY_LENGTH = common.findRootConfig().get('summaryLength',70)
  words = 0
  # Blocks (paragraphs, lists, code blocks, figures...) are separated by blank lines
  blocks = [ b.strip('\n') for b in re.split(r'\n\s*\n',text) if b.strip() ]
  for (idx,block) in enumerate(blocks):
    words += len(MARKUP_RE.sub(' ',block).split())
    if words < SUMMARY_LENGTH:
      continue
    if idx < len(blocks) - 1:
      reportError(f"Missing <!--more--> summary break (auto-summary would use the first {words} words)",path)
    elif block.startswith('>'):
      reportError("Missing <!--more--> summary break (auto-summary would end within the final blockquote)",path)
    return

#
# Tag landing page sub-categories
#
# A post using a tag with a landing page (content/tags/<tag>/_index.md) needs a
# '<tag>_tag' front matter field, unless it belongs to a series whose landing
# page uses the same tag (the tag landing page lists the series, not individual
# posts) or to a series the tag landing page links to (/series/<name>/). Tags
# whose landing page has no sub-categories (no series-listing shortcode with a
# 'tag' parameter, for example /tag/lisp/) don't need the field at all
#
LANDING_CACHE = {}

def read_landing_page(path: str) -> tuple:
  if path not in LANDING_CACHE:
    try:
      LANDING_CACHE[path] = common.read_blog_post(path)
    except Exception:
      LANDING_CACHE[path] = (None,None)
  return LANDING_CACHE[path]

def series_tag_slugs(series: str) -> set:
  (fm,_) = read_landing_page(f'content/series/{series}/_index.md')
  if fm is None:
    (fm,_) = read_landing_page(f'content/series/{tag_slug(series)}/_index.md')
  tags = fm.get('tags') if isinstance(fm,dict) else None
  return { tag_slug(t) for t in tags if isinstance(t,str) } if isinstance(tags,list) else set()

def tag_linked_series(slug: str) -> set:
  """Series linked from the tag landing page (for example, a hand-made list of series)"""
  (_,text) = read_landing_page(f'content/tags/{slug}/_index.md')
  return { tag_slug(s) for s in re.findall(r'\(/series/([^/)#]+)/?\)',text or '') }

def tag_has_sections(slug: str) -> bool:
  """Does the tag landing page list its posts in sub-categories (series-listing with a 'tag' parameter)?"""
  (_,text) = read_landing_page(f'content/tags/{slug}/_index.md')
  for params in re.findall(r'\{\{<\s*series-listing\s+(.*?)/?>\}\}',text or ''):
    params = dict(re.findall(r'(\w+)="([^"]*)"',params))
    if params.get('tag') and not any(k in params for k in ('series','source_series','source_tag')):
      return True
  return False

def check_tag_category(slug: str, frontmatter: dict, path: str) -> None:
  if f'{slug}_tag' in frontmatter or not tag_has_sections(slug):
    return
  series = frontmatter.get('series') or []
  if isinstance(series,str):
    series = [ series ]
  if any(isinstance(s,str) and slug in series_tag_slugs(s) for s in series):
    return
  if any(isinstance(s,str) and tag_slug(s) in tag_linked_series(slug) for s in series):
    return
  reportError(f'{slug}_tag frontmatter field is missing',path)

#
# Empty link check
#
# Look for Markdown links with an empty target ('[text]()'), ignoring code
# blocks, code shortcodes and inline code (they could contain function calls)
#
CODE_RE = re.compile(r"""
    ^ [ \t]{0,3} (?P<fence> (?P<fc>[`~]) (?P=fc){2,} ) [^\n]* \n
                                        # Fenced code block: opening fence (three or more
                                        # backticks or tildes, optional info string) ...
    .*?                                 # ... code (non-greedy, can span lines) ...
    (?: ^ [ \t]{0,3} (?P=fence) (?P=fc)* [ \t]* $ | \Z )
                                        # ... up to a closing fence using the same character,
                                        # at least as long as the opening one, and nothing
                                        # else on the line (or the end of the document)
  | \{\{[<%] \s* (?P<sc>ascii|printout|code) \b
    .*? \{\{[<%] \s* / \s* (?P=sc) \s* [>%]\}\}
                                        # Code shortcodes ({{<ascii>}}, {{<printout>}},
                                        # {{<code>}}) up to their closing tag
  | (?<!`) (?P<bt>`+) (?!`)             # Inline code: a backtick string ...
    (?: [^`\n]                          # ... followed by anything but backticks,
      | \n (?![ \t]*\n)                  # line breaks within the paragraph,
      | (?!(?P=bt)(?!`)) `+             # or backtick strings of a different length ...
    )+?
    (?P=bt) (?!`)                       # ... up to a backtick string of the same length
  """, re.M | re.S | re.X)              # ^/$ match at line starts/ends, '.' matches newlines,
                                        # whitespace and comments in the pattern are ignored
EMPTY_LINK_RE = re.compile(r'\]\(\s*\)')   # The '()' part of '[text]()'

def check_duplicate_date(path,date):
  prefix = os.path.dirname(path)
#  if VERBOSE:
#    print("Checking duplicate date for %s in %s" % (path,prefix))

  for entry in glob.glob(prefix + "/*"):
    if entry != path:
#      if VERBOSE:
#        print("Inspecting %s " % entry)
      if not os.path.isfile(entry):
        continue
      (pfront,ptext) = common.read_blog_post(entry)
      if not isinstance(pfront,dict) or pfront.get("draft"):   # Drafts can be rescheduled
        continue
      pdate = pfront.get("date")
      if pdate and pdate.date() == date.date():
        reportError("Publication date %s overlaps with %s" % (date.date(),entry),path)

def check_file(path: str,listing: bool, post: bool):
  if VERBOSE:
    print("Reading file %s" % path)

  (frontmatter,text) = common.read_blog_post(path)

  if text is None:
    reportError("Markdown file is probably missing frontmatter",path)
    return

  lc_text = text.lower()
  if "localhost:1313" in lc_text:
    reportError("Localhost link",path)

  if "wwwint.ipspace.net" in lc_text:
    reportError("Link to internal web site",path)

  if EMPTY_LINK_RE.search(CODE_RE.sub(' ',text)):
    reportError("Potentially empty link",path)

  if path.endswith('.md'):              # Legacy HTML posts have no Markdown copy
    check_shortcodes(text,path)

  if frontmatter is None:
    reportError("Cannot find usable frontmatter",path)
    return

  draft = frontmatter.get('draft')

  if post and not draft and path.endswith('.md') and '<!--more-->' not in text and not frontmatter.get('summary'):
    check_summary_break(text,path)

  if not(draft):
    if not(frontmatter.get('title')):
      reportError("Title is missing",path)

    if listing:                         # No further check on series or tags index pages
      if re.search(r'(^|/)(tags|series)/([^/]+/)?_index\.md$',path) and \
         not frontmatter.get('description') and not frontmatter.get('redirect'):
        print(f"Warning: landing page {path} has no description (used in search results and link previews)")
      return

    date = frontmatter.get('date')
    if not(date):
      if post:                          # Report missing date only on posts
        reportError("Date or Draft field missing",path)
    elif post:                          # Publication schedule and path checks make sense only for posts
      if date.hour > 10:
        print("Warning: %s scheduled for afternoon publication on %s" % (path,date.strftime("%c")))
      pathprefix = "%02i/%02i/" % (date.year,date.month)
      if path.find(pathprefix) == 0 or path.find("/"+pathprefix) >= 0:
        check_duplicate_date(path,date)
      else:
        reportError("Expected path prefix %s" % pathprefix,path)

    tags = frontmatter.get('tags',None)
    if tags is None and not post:       # It's OK not to have tags on non-posts markdown files
      return

    if not isinstance(tags,list):
      reportError("Tags are missing or not a list",path)
      return
    
    for t in tags:
      if not isinstance(t,str):
        reportError(f'Tag {t!r} is not a string',path)
        continue
      if t != t.strip():                # str.strip() also removes non-breaking spaces
        reportError(f'Tag {t!r} has leading or trailing whitespace (non-breaking space?)',path)
      else:
        check_tag_spelling(t,path)
      t = tag_slug(t)                   # Landing page directories use tag URL slugs
      if os.path.isdir(f'content/tags/{t}'):
        check_tag_category(t,frontmatter,path)

args = parseCLI()
#LOGGING = args.logging or args.verbose
#VERBOSE = args.verbose

for entry in args.files:
  listing = 'series' in entry or 'tags' in entry
  post = '/posts/' in entry
  check_file(entry,listing,post)

if ERRORS:
  sys.exit(1)
