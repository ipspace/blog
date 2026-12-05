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

def check_duplicate_date(path,date):
  prefix = os.path.dirname(path)
#  if VERBOSE:
#    print("Checking duplicate date for %s in %s" % (path,prefix))

  for entry in glob.glob(prefix + "/*"):
    if entry != path:
#      if VERBOSE:
#        print("Inspecting %s " % entry)
      if os.path.isfile(entry):
        (pfront,ptext) = common.read_blog_post(entry)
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

  if "()" in lc_text:
    reportError("Potentially empty link",path)

  if path.endswith('.md'):              # Legacy HTML posts have no Markdown copy
    check_shortcodes(text,path)

  if frontmatter is None:
    reportError("Cannot find usable frontmatter",path)
    return

  draft = frontmatter.get('draft')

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
        if f'{t}_tag' not in frontmatter:
          reportError(f'{t}_tag frontmatter field is missing',path)

args = parseCLI()
#LOGGING = args.logging or args.verbose
#VERBOSE = args.verbose

for entry in args.files:
  listing = 'series' in entry or 'tags' in entry
  post = '/posts/' in entry
  check_file(entry,listing,post)

if ERRORS:
  sys.exit(1)
