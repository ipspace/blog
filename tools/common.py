from __future__ import print_function
import sys
import os
import yaml
import re
import subprocess
import time
import importlib.util
from datetime import date, datetime, timezone
import dateutil.parser
import dateutil.tz

YAML_DELIMITER="---\n"
YAML_LOADER=getattr(yaml,'CSafeLoader',yaml.SafeLoader)   # C loader is ~3x faster

def findRootConfig(dir='.',config='config.yaml'):
  while True:
    try:
      cfile = open(config)
    except:
      print("Cannot file config file in %s, retrying..." % os.getcwd())
      os.chdir("../")
      continue

    cdata = yaml.safe_load(cfile)
    cfile.close()
    return cdata

def read_blog_post(path):
  with open(path, 'r') as stream:
    content = re.split(YAML_DELIMITER,stream.read())
    if len(content) < 2:
      return (None,None)
    frontmatter = content[1]
    text = YAML_DELIMITER.join(content[2:])
    stream.close()

  try:
    doc = yaml.load(frontmatter,Loader=YAML_LOADER)
  except yaml.YAMLError as exc:
    raise Exception("Error parsing YAML header in %s: %s" % (path,exc))

  # Parsing the publication date is weird
  #
  # * YAML might already have generated the datetime timestamp, so we have to go to string first
  # * We have to use dateutil.parser so we can parse 'meaningful' and ISO timestamps
  # * The result might or might not have a timezone, so we have to adjust that as well
  #
  date = doc.get('date')
  if date:
    try:
      pubdate = dateutil.parser.parse(str(date))
    except:
      raise Exception("Date %s parsing error %s in %s" % (date,sys.exc_info()[0],path))

    if pubdate.tzinfo is None:
      pubdate = pubdate.replace(tzinfo=timezone.utc)
    doc['date'] = pubdate

  return(doc,text)

def set_series_tag(post,series=None,s_tag=None):
  if not series:
    series = os.environ.get('BLOG_SERIES') or os.environ.get('BLOG_CATEGORY')

  if not series:
    print("Cannot tag a post without series/category value")
    return

  modified = False

  if series and not series in post.get('tags',[]):
    c_value = post.get('series',None)
    if c_value and isinstance(c_value,str):
      post['series'] = [ c_value ]
      modified = True
    elif c_value is None:
      post['series'] = []

    if not series in post['series']:
      post['series'].append(series)
      modified = True

  if not s_tag:
    s_tag = os.environ.get('BLOG_SERIES_TAG')
  if s_tag and series:
    series = series.lower().replace(' ','-')
    post[series+"_tag"] = s_tag
    modified = True
    if os.environ.get('BLOG_SERIES_WEIGHT'):
      if not post.get("series_weight"):
        post["series_weight"] = int(os.environ.get('BLOG_SERIES_WEIGHT'))

  if modified and not 'series_title' in post and ': ' in post.get('title',''):
    post['series_title'] = post.get('title').split(': ')[-1]

#
# Helper functions used by blog-util.py (the 'blog' command) and other tools
#
BLOG_URL_PREFIXES = [ 'https://blog.ipspace.net/', 'http://localhost:1313/' ]
HUGO_START_DELAY = 10       # Seconds to wait for a freshly started Hugo server

def import_script(name):
  """Import a tool script with a dash in its name (for example, 'migrate-post') as a module"""
  path = os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '.py')
  spec = importlib.util.spec_from_file_location(name.replace('-','_'), path)
  module = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(module)
  return module

def blog_skip_url(name):
  """Strip the blog or local Hugo server URL prefix from a file name"""
  for prefix in BLOG_URL_PREFIXES:
    name = name.removeprefix(prefix)
  return name

def blog_html_to_md(name):
  return re.sub(r'\.html$','.md',name)

def blog_find_file(name):
  """Map a blog URL path (ending with '/') to an existing .html file or a .md file"""
  fname = re.sub(r'/$','.html',name)
  return fname if os.path.isfile(fname) else blog_html_to_md(fname)

def blog_edit_post(name):
  subprocess.run([ 'open', '-a', 'IA Writer', name ])

def blog_start_hugo(*hugo_args,change_delay=0):
  """Start the local Hugo server unless it's already running"""
  if subprocess.run([ 'pgrep', 'hugo' ],capture_output=True).returncode != 0:
    print("Starting Hugo (output redirected to /dev/null)")
    subprocess.Popen(
      [ 'hugo', 'server', '-F', '-D', '--destination', '/tmp/blog.public', *hugo_args ],
      cwd=os.environ.get('BLOG_HOME'),
      stdout=subprocess.DEVNULL,
      start_new_session=True)
    print(f"... waiting {HUGO_START_DELAY} seconds for Hugo to start")
    time.sleep(HUGO_START_DELAY)
  elif change_delay:
    time.sleep(change_delay)

def blog_post_url_path(name):
  """URL path of a blog post on the local Hugo server"""
  path = re.sub(r'.*/posts','',os.path.abspath(name))
  return os.path.splitext(path)[0] + '/'

def blog_view_post(name,change_delay=0):
  blog_start_hugo(change_delay=change_delay)
  subprocess.run([ 'open', 'http://localhost:1313' + blog_post_url_path(name) ])

def blog_new_file(path,title='X',tags='',text='',draft=False):
  """Create a new blog post with minimal front matter (does nothing if the file exists)"""
  if os.path.exists(path):
    print(f"{path} already exists...")
    return
  pubdate = 'date: ' + datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:00%z')
  lines = [ '---', f'title: "{title}"', ('# ' + pubdate) if draft else pubdate, f'tags: [ {tags} ]' ]
  if draft:
    lines.append('draft: True')
  lines.append('---')
  if text:
    lines.append(text)
  with open(path,'w') as output:
    output.write('\n'.join(lines) + '\n')

def url_to_title(url):
  """Title of a web page (without the ' « blog name' or ' - www.ipSpace.net' suffix), '' on failure"""
  import html
  import urllib.request
  try:
    request = urllib.request.Request(url,headers={ 'User-Agent': 'Mozilla/5.0' })
    with urllib.request.urlopen(request,timeout=30) as response:
      page = response.read().decode(response.headers.get_content_charset() or 'utf-8',errors='replace')
  except Exception as exc:
    print(f"Cannot fetch {url}: {exc}",file=sys.stderr)
    return ''
  match = re.search(r'<title[^>]*>(.*?)</title>',page,re.S | re.I)
  if not match:
    return ''
  title = ' '.join(html.unescape(match.group(1)).split())
  return re.sub(r'(\s+«.*| - www\.ipSpace\.net)$','',title,flags=re.I | re.S)

#
# Tag/series landing pages and their sub-categories (see "Tag sub-categories" in AGENTS.md)
#
def blog_home():
  return os.environ.get('BLOG_HOME') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def urlize_term(term):
  return term.lower().replace(' ','-')

def landing_page(kind,term):
  """Path of the landing page of a tag or series (kind = 'tags' or 'series'), None if there's none"""
  path = os.path.join(blog_home(),'content',kind,urlize_term(term),'_index.md')
  return path if os.path.isfile(path) else None

def post_categories(post):
  """Post tags that have a landing page (and thus need a <tag>_tag front-matter field)"""
  return [ t for t in (post.get('tags') or []) if landing_page('tags',t) ]

def landing_page_sections(kind,term):
  """
  Sub-categories of a tag or series: list of (tag,heading) tuples, one for every
  series-listing shortcode with a 'tag' parameter that lists pages of this term
  """
  path = landing_page(kind,term)
  if not path:
    return []
  sections = []
  heading = ''
  with open(path) as stream:
    for line in stream:
      if line.startswith('#'):
        heading = re.sub(r'\{\{<.*?>\}\}|\{#.*?\}','',line).strip('# \n')
        continue
      for params in re.findall(r'\{\{<\s*series-listing\s+(.*?)/?>\}\}',line):
        params = dict(re.findall(r'(\w+)="([^"]*)"',params))
        if not params.get('tag') or any(k in params for k in ('series','source_series','source_tag')):
          continue
        if params['tag'] not in [ s[0] for s in sections ]:
          sections.append((params['tag'],heading))
  return sections

def choose_option(prompt,options):
  """
  Ask the user to choose one of the options (list of values or (value,description) tuples).
  Returns the selected value or None if the user made no choice
  """
  options = [ o if isinstance(o,tuple) else (o,'') for o in options ]
  print(prompt)
  for idx,(value,desc) in enumerate(options,1):
    print(f"  {idx:2d}: {value}" + (f" ({desc})" if desc else ''))
  while True:
    try:
      answer = input(f"Select 1-{len(options)} (Enter to skip): ").strip()
    except EOFError:
      print()
      return None
    if not answer:
      return None
    if answer.isdigit() and 1 <= int(answer) <= len(options):
      return options[int(answer)-1][0]
    if answer in [ o[0] for o in options ]:
      return answer
    print(f"Invalid choice: {answer}")

def category_series(category):
  """Series whose landing page is tagged with the category: list of (series,title) tuples"""
  result = []
  series_dir = os.path.join(blog_home(),'content','series')
  for series in sorted(os.listdir(series_dir)):
    path = os.path.join(series_dir,series,'_index.md')
    if not os.path.isfile(path):
      continue
    (page,_) = read_blog_post(path)
    if page and urlize_term(category) in [ urlize_term(t) for t in (page.get('tags') or []) ]:
      result.append((series,page.get('title','')))
  return result
