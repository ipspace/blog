#!/usr/bin/env python3
"""Find archive.org snapshots of dead links (step 5.4 of SKILL.md).

Usage: archive.py <file>     # lines with "<url> <YYYYMMDD>" (the post's publication date)
       archive.py <url> <YYYYMMDD>

For every URL, ask the Wayback Machine availability API for the snapshot closest to the date and fall
back to the CDX API (finds more captures; picks the 200-status capture closest to the date). Prints

  <url> || <snapshot URL> | <snapshot page title>       or       <url> || NONE

Check every title: the snapshot must show the original content, not an error, redirect, or login page.
"""
import json, re, sys, time, urllib.parse, urllib.request

UA = {'User-Agent': 'Mozilla/5.0 (blog link check)'}

def get(url, timeout=30):
  for attempt in range(3):
    try:
      with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read().decode('utf-8', 'replace')
    except Exception as e:
      err = e
      time.sleep(2 * (attempt + 1))
  raise err

def closest(url, date):
  q = urllib.parse.urlencode({'url': url, 'timestamp': date})
  try:
    snap = json.loads(get(f'https://archive.org/wayback/available?{q}')).get('archived_snapshots', {}).get('closest')
    if snap and snap.get('status') == '200':
      return snap['timestamp']
  except Exception:
    pass
  q = urllib.parse.urlencode({'url': url, 'filter': 'statuscode:200', 'fl': 'timestamp', 'output': 'json'})
  try:
    rows = json.loads(get(f'https://web.archive.org/cdx/search/cdx?{q}') or '[]')[1:]
  except Exception:
    return None
  if not rows:
    return None
  return min((r[0] for r in rows), key=lambda ts: abs(int(ts[:8]) - int(date)))

def title(snapshot):
  try:
    html = get(snapshot, timeout=45)
  except Exception as e:
    return f'(fetch failed: {e})'
  m = re.search(r'<title[^>]*>([^<]*)', html, re.I)
  return re.sub(r'\s+', ' ', m.group(1)).strip()[:80] if m else '(no title)'

def main():
  if len(sys.argv) == 3:
    pairs = [sys.argv[1:]]
  else:
    pairs = [l.split() for l in open(sys.argv[1]) if l.strip()]
  for url, date in pairs:
    ts = closest(url, date)
    if not ts:
      print(f'{url} || NONE', flush=True)
      continue
    snap = f'https://web.archive.org/web/{ts}/{url}'
    print(f'{url} || {snap} | {title(snap)}', flush=True)

main()
