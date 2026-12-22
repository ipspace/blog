#!/usr/bin/env python3
#
# macOS blog utilities (the 'blog' command)
#
import os
import re
import sys
import time
import subprocess
from datetime import date

import common

TOOLS = os.path.dirname(os.path.abspath(__file__))
HUGO_CHANGE_DELAY = 3       # Seconds to wait for a running Hugo server to pick up a change
LOCAL_URL = 'http://localhost:1313'
BLOG_URL = 'https://blog.ipspace.net'

USAGE = """Usage:

  blog home   - go to blog directory
  blog posts  - go to blog posts directory

  blog open   - open a local blog post
  blog search - search for blog posts matching a regex within files matching a second regex
                (example: blog search 'API|CLI' '201[5-9]')

  blog fix    - fix a blog post
  blog new    - new blog post
  blog kb     - KB article management
  blog migrate- migrate an old HTML blog post into Markdown
  blog sertag - applies series tag to a Markdown blog post
  blog draft  - new draft
  blog ls     - list blog posts
  blog worth  - create a 'Worth Reading' blog post

  blog tag    - list tags
  blog series - series management
  blog title  - get a title of a published blog post. Use URL to print title on STDOUT,
                'clip' for clipboard-to-clipboard operation, or 'md' for Markdown
                clipboard-to-clipboard operation.
  blog table  - transform tab-separated table on clipboard into Markdown table

  blog diff   - start 'git diff --word-diff'
  blog commit - add content to commit staging area, commit with message

  blog server - go to blog directory, start hugo, open link in browser
  blog kill   - kill the hugo server"""

def home():
  return os.environ['BLOG_HOME']

def need_argument(args,cmd):
  if not args:
    print(f"Missing argument to blog {cmd}")
    sys.exit(1)

def open_url(url):
  subprocess.run([ 'open', url ])

def run_tool(name,*args):
  """Run another script from the tools directory, exit with its exit code if it fails"""
  result = subprocess.run([ os.path.join(TOOLS,name), *args ])
  if result.returncode:
    sys.exit(result.returncode)

def pbpaste():
  return subprocess.run([ 'pbpaste' ],capture_output=True,text=True).stdout

def pbcopy(text):
  subprocess.run([ 'pbcopy' ],input=text,text=True)

def md_file(name):
  """Add the .md extension to a file name unless it's already there"""
  return re.sub(r'\.md$','',name) + '.md'

def md_to_url_path(name):
  return re.sub(r'\.md$','/',name)

#
# Commands
#
def cmd_fix(args):
  for name in args:
    name = common.blog_find_file(common.blog_skip_url(name))
    common.blog_edit_post(name)
    common.blog_view_post(name)

def cmd_open(args):
  for name in args:
    common.blog_view_post(common.blog_find_file(common.blog_skip_url(name)))

def cmd_migrate(args):
  need_argument(args,'migrate')
  infile = common.blog_skip_url(args[0])
  if not os.path.isfile(infile):
    print(f"Failed: cannot find {infile}")
    return
  mdfile = common.blog_html_to_md(infile)
  print(f"Migrating {infile} to {mdfile}")
  run_tool('migrate-post.py',infile)
  common.blog_edit_post(mdfile)
  common.blog_view_post(mdfile,change_delay=HUGO_CHANGE_DELAY)
  open_url(f'{BLOG_URL}/{infile}')

def cmd_sertag(args):
  run_tool('blog-sertag.py',*args)

def cmd_diff(args):
  subprocess.run([ 'git', 'diff', '--patience', '--word-diff=color', '--word-diff-regex=[^ "]+' ])

def cmd_ls(args):
  what = args[0] if args else ''
  if what.startswith('draft'):
    subprocess.run([ 'hugo', 'list', 'drafts' ],cwd=home())
  elif what.startswith('future'):
    subprocess.run([ 'hugo', 'list', 'future' ],cwd=home())
  elif what.startswith('series'):
    run_tool('list-posts.py','--series',*args[1:])
  elif what.startswith('tag'):
    run_tool('list-posts.py','--tags',*args[1:])
  elif not what:                        # This month and the next one
    today = date.today()
    (year,month) = (today.year + 1,1) if today.month == 12 else (today.year,today.month + 1)
    run_tool('list-posts.py',today.strftime('%Y/%m'),f'{year}/{month:02d}')
  else:
    run_tool('list-posts.py',*args)

def cmd_new(args):
  need_argument(args,'new')
  path = md_file(args[0])
  common.blog_new_file(path)
  common.blog_edit_post(path)
  common.blog_start_hugo(change_delay=HUGO_CHANGE_DELAY)
  open_url(f'{LOCAL_URL}/{md_to_url_path(path)}')

def cmd_kb(args):
  run_tool('kb-actions.py',*args)

def cmd_search(args):
  if len(args) < 2:
    print('Usage: blog search <regex> <files>')
    return
  (text_re,file_re) = (re.compile(args[0]),re.compile(args[1]))
  matches = []
  for (root,dirs,files) in os.walk('.'):
    dirs[:] = [ d for d in dirs if not d.startswith('.') ]
    for fname in files:
      path = os.path.relpath(os.path.join(root,fname))
      if fname.startswith('.') or not file_re.search(path):
        continue
      try:
        with open(path,'rb') as stream:
          data = stream.read()
        if b'\0' in data[:1024]:         # Skip binary files (images...)
          continue
        if text_re.search(data.decode('utf-8',errors='replace')):
          matches.append(path)
      except OSError:
        continue
  for path in sorted(matches):
    print(path)
    open_url(f"{BLOG_URL}/{re.sub(r'\.(md|html)$','/',path)}")

def cmd_draft(args):
  if not args:
    print('Need the filename of the draft post')
    return
  name = os.path.basename(args[0])
  path = md_file(os.path.join(home(),'content','draft',name))
  common.blog_new_file(path,draft=True)
  common.blog_edit_post(path)
  common.blog_start_hugo(change_delay=HUGO_CHANGE_DELAY)
  open_url(f'{LOCAL_URL}/draft/{md_to_url_path(os.path.basename(path))}')

def cmd_table(args):
  table = subprocess.run([ os.path.join(TOOLS,'paste-table.py') ],input=pbpaste(),capture_output=True,text=True).stdout
  pbcopy(table)

def cmd_title(args):
  url = pbpaste().strip()
  fixurl = re.sub(r'^https?://(localhost:1313|blog\.ipspace\.net)','',url)
  mode = args[0] if args else 'link'
  if mode == 'clip':
    pbcopy(common.url_to_title(url) + '\n')
  elif mode == 'link':
    pbcopy(f'[{common.url_to_title(url)}]({fixurl})')
  elif mode == 'url':
    pbcopy(fixurl + '\n')
    print(f'{fixurl} copied to clipboard')
  elif mode == 'md':
    pbcopy(f'* [{common.url_to_title(url)}]({fixurl})\n')
  elif mode == 'em':
    pbcopy(f'_[{common.url_to_title(url)}]({fixurl})_\n')
  elif mode == 'wiki':
    pbcopy(f'* [{fixurl} {common.url_to_title(url)}]\n')
  elif mode == 'next':
    page = re.sub(r'/$','.html',fixurl)
    pbcopy('{{<next-in-series page="/posts' + page + '" />}}\n')
  elif mode == 'yaml':
    pbcopy(f'  - link: {url}\n    title: "{common.url_to_title(url)}"\n')
  elif mode.startswith('http'):
    pbcopy(common.url_to_title(mode) + '\n')
  else:
    print('Usage: blog title url|clip|md|em|wiki|next|yaml|<url>')

def cmd_series(args):
  if not args or args[0] != 'new':
    print('Usage: blog series new <tag>')
    return
  if len(args) < 2:
    print('Need series tag')
    return
  path = os.path.join(home(),'content','series',args[1],'_index.md')
  os.makedirs(os.path.dirname(path),exist_ok=True)
  open(path,'a').close()
  common.blog_edit_post(path)

def cmd_kill(args):
  subprocess.run('ps -ef | grep [h]ugo',shell=True)
  subprocess.run([ 'pkill', 'hugo' ])

def cmd_server(args):
  os.chdir(home())
  if subprocess.run([ 'pgrep', 'hugo' ],capture_output=True).returncode == 0:
    print('Killing old Hugo instance')
    subprocess.run([ 'pkill', 'hugo' ])
    time.sleep(1)
  theme = [ '--theme', 'minimal,ipspace' ] if args and args[0] == 'minimal' else []
  common.blog_start_hugo(*theme)
  open_url(LOCAL_URL)

def cmd_worth(args):
  print('Generate "Worth Reading" blog posts. Starting within the content directory.\n')
  os.chdir(os.path.join(home(),'content','posts'))
  if args:
    url = args[0]
    print(f'URL set to {url}')
  else:
    url = input('URL: ').strip()
  title = common.url_to_title(url)
  if not title:
    print('Warning: Could not get page title')
    title = 'WTF'
  print(f'\nGot page title: {title}\n')
  while True:
    directory = input('Directory: ').strip()
    if os.path.isdir(directory):
      break
    print('... not found')
  fname = 'worth-reading-' + input('Filename: ').strip() + '.md'
  path = os.path.join(directory,fname)
  if os.path.exists(path):
    print('File already exists, fixing...')
  else:
    common.blog_new_file(path,title=f'Worth Reading: {title}',text=f'[{title}]({url})',tags='worth reading')
  common.blog_edit_post(path)
  common.blog_view_post(path,change_delay=HUGO_CHANGE_DELAY)
  open_url(url)

def cmd_commit(args):
  os.chdir(home())
  subprocess.run([ 'git', 'add', 'static', 'content/posts' ])
  subprocess.run([ 'git', 'commit', '-m', args[0] ] if args else [ 'git', 'commit' ])
  subprocess.run([ 'git', 'push' ])

def cmd_tag(args):
  pattern = re.compile(args[0] if args else '',re.I)
  with open(os.path.join(home(),'data','tags.yaml')) as stream:
    lines = [ line.rstrip('\n') for line in stream if pattern.search(line) ]
  for line in lines:
    print(line)
  pbcopy(''.join(line.replace('- ','',1) + '\n' for line in lines))

COMMANDS = {
  'fix': cmd_fix, 'migrate': cmd_migrate, 'sertag': cmd_sertag, 'open': cmd_open, 'diff': cmd_diff,
  'ls': cmd_ls, 'new': cmd_new, 'kb': cmd_kb, 'search': cmd_search, 'draft': cmd_draft,
  'table': cmd_table, 'title': cmd_title, 'series': cmd_series, 'kill': cmd_kill,
  'server': cmd_server, 'worth': cmd_worth, 'commit': cmd_commit,
}

def main():
  sys.stdout.reconfigure(line_buffering=True)    # Keep our output in order with the output of other tools
  if not os.environ.get('BLOG_HOME'):
    print('BLOG_HOME environment variable not set, aborting...')
    sys.exit(1)
  if len(sys.argv) < 2:
    print(USAGE)
    return
  (cmd,args) = (sys.argv[1],sys.argv[2:])
  if cmd in COMMANDS:
    COMMANDS[cmd](args)
  elif cmd.startswith('tag'):           # 'tag', 'tags', ...
    cmd_tag(args)
  else:
    print(USAGE)

if __name__ == '__main__':
  try:
    main()
  except KeyboardInterrupt:
    print()
    sys.exit(130)
