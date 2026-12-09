#!/usr/bin/env python3
#
# Apply a series (or category) tag to blog posts, migrating legacy HTML posts
# to Markdown on the way. Called by 'blog sertag'.
#
# Uses these environment variables:
#
# * BLOG_SERIES or BLOG_CATEGORY: the series (or tag) to apply. With BLOG_CATEGORY,
#   posts without that tag are skipped. When neither is set, the category is taken
#   from the post tags that have a landing page (you're asked to choose if there's
#   more than one)
# * BLOG_SERIES_TAG: the intra-series tag (<series>_tag front-matter value). When
#   it's not set, you're asked to choose one of the sub-categories listed on the
#   series or category landing page. For a category, you can also select a
#   series tagged with that category (and then its sub-category). Posts are added
#   to a series without sub-categories without a series tag
# * BLOG_SERIES_WEIGHT: optional series weight
# * BLOG_SERTAG_CLI: don't open the edited posts in the editor and browser
#
import os
import argparse
import subprocess
import common

def parseCLI():
  parser = argparse.ArgumentParser(description='Apply series tag to blog posts')
  parser.add_argument('files', nargs='+', action='store',
                      help='Blog post files or URLs (blog.ipspace.net or local Hugo server)')
  parser.add_argument('--noedit', dest='edit', action='store_false',
                      help='Do not open the tagged Markdown posts in editor and browser')
  return parser.parse_args()

def select_category(name,post):
  """Find the category in post tags, asking the user if there's more than one"""
  categories = common.post_categories(post)
  if not categories:
    print(f"{name} has no tags with a landing page, skipping")
    return None
  if len(categories) == 1:
    return categories[0]
  return common.choose_option(f"Select the category for {name}:",categories)

SERIES_PREFIX = 'series:'

def select_series_tag(name,post,kind,term,extra_options=[]):
  """
  Ask the user which sub-category of a series or category (kind = 'series' or 'tags')
  to use, offering extra options after the sub-categories. Returns None if the user
  skipped the post
  """
  current = post.get(common.urlize_term(term)+'_tag')
  what = 'sub-category or series' if extra_options else 'sub-category'
  prompt = f"Select the {term} {what} for {name}" + (f" (currently {current})" if current else '') + ':'
  return common.choose_option(prompt,common.landing_page_sections(kind,term) + extra_options)

def select_series_subcategory(name,post,series):
  """
  Select the sub-category of a series. Returns (True,tag) when the post should be
  tagged (tag is None for a series without sub-categories), (False,None) when the
  user skipped the post
  """
  if not common.landing_page_sections('series',series):
    print(f"Series {series} has no sub-categories, adding {name} to the series without a series tag")
    return (True,None)
  tag = select_series_tag(name,post,'series',series)
  return (tag is not None,tag)

def select_category_subcategory(name,post,category):
  """
  Select a category sub-category or a series in that category (and its sub-category).
  Returns (series,tag) -- series is None for a category sub-category -- or None
  when there's nothing to choose from or the user skipped the post
  """
  series_options = [ (SERIES_PREFIX+s,title) for (s,title) in common.category_series(category) ]
  if not common.landing_page_sections('tags',category) and not series_options:
    print(f"Category {category} has no sub-categories or series, skipping {name}")
    return None
  choice = select_series_tag(name,post,'tags',category,series_options)
  if choice is None:
    return None
  if not choice.startswith(SERIES_PREFIX):
    return (None,choice)
  series = choice.removeprefix(SERIES_PREFIX)
  (ok,tag) = select_series_subcategory(name,post,series)
  return (series,tag) if ok else None

def sertag_post(name,edit):
  name = common.blog_find_file(common.blog_skip_url(name))
  if not os.path.isfile(name):
    print(f"Cannot find {name}, skipping")
    return

  series = os.environ.get('BLOG_SERIES')
  category = os.environ.get('BLOG_CATEGORY')
  tag = os.environ.get('BLOG_SERIES_TAG')
  if not (series and tag):
    (post,_) = common.read_blog_post(name)
    if post is None:
      print(f"Cannot read front matter of {name}, skipping")
      return
    if not series and not category:
      category = select_category(name,post)
      if not category:
        return
    if not tag and series:
      (ok,tag) = select_series_subcategory(name,post,series)
      if not ok:
        return
    elif not tag:
      if category not in (post.get('tags') or []):
        print(f"File {name} not in category {category}, skipping")
        return
      selected = select_category_subcategory(name,post,category)
      if not selected:
        return
      (series,tag) = selected

  print(f"Applying {series or category} tag {tag or '(none)'} to {name}")
  if name.endswith('.html'):
    subprocess.run([ 'open', f'https://blog.ipspace.net/{name}' ])
    md_file = common.blog_html_to_md(name)
    print(f"Migrating {name} to {md_file}")
    migrate = common.import_script('migrate-post')
    ofile = migrate.migrateToMarkdown(name,series or category,tag)
    if ofile:
      print(f"Migrated to {ofile}")
      os.remove(name)
    name = md_file
    edit = True                                   # Always check the migrated post
  else:
    tagger = common.import_script('series-tag-post')
    args = argparse.Namespace(
      category=category, remove=None, quiet=False,
      series=series, tag=tag)
    if tagger.series_tag_file(name,args):
      print(f"... tagged {name}")

  if edit:
    common.blog_edit_post(name)
    common.blog_view_post(name)

def main():
  args = parseCLI()
  edit = args.edit and not os.environ.get('BLOG_SERTAG_CLI')
  for name in args.files:
    sertag_post(name,edit)

if __name__ == "__main__":
  main()
