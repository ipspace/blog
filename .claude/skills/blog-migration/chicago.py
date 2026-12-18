#!/usr/bin/env python3
"""Chicago Manual of Style (18th edition) title case for blog titles and headings.

Applies to the front-matter `title`, Markdown headings (outside code blocks),
and HTML <h1>-<h6> elements. Only ever changes the case of the first letter of
a word, so the result differs from the input in letter case only.

* Lowercase: articles, and/but/for/or/nor, to/as, prepositions of four letters
  or fewer (with, from, into, over...).
* Capitalize: everything else, including longer prepositions (About, Between,
  Through), prepositions used adverbially in common phrasal verbs (Set Up,
  Turn Off, Log In), both parts of hyphenated compounds, and the first and
  last word of titles and subtitles (after a colon, question mark, or dash).
* Leave alone: words with their own casing (iBGP, IPv6, vCloud), words with
  digits or without vowels (Gbps, Tcl), quoted or backticked text, code,
  links, shortcodes, file/domain names, and known lowercase product names
  (netlab, netsim-tools...).

Usage: chicago.py [-n] file...

  -n  dry run: print the changes without writing the files

Prints one line per change (file, kind, old, new) and "review:" lines for
phrasal verbs and short prepositions that might be used adverbially; check
those by hand. Exit status is 1 when a file needs (dry run) or got changes.
"""
import re
import sys

import yaml

ARTICLES = {'a', 'an', 'the'}
CONJ = {'and', 'but', 'for', 'or', 'nor'}
TO_AS = {'to', 'as'}
SHORT_PREP = {'at', 'by', 'in', 'of', 'on', 'off', 'up', 'via', 'per', 'with',
              'from', 'into', 'onto', 'over', 'upon', 'near', 'vs', 'vs.', 'v.'}
LOWER = ARTICLES | CONJ | TO_AS | SHORT_PREP
# short prepositions that are often adverbs/particles (Set Up, Log In): report
AMBIGUOUS = {'up', 'off', 'on', 'in', 'over', 'by'}

PROTECT_LOWER = {
  'netlab', 'netsim-tools', 'containerlab', 'vrnetlab', 'clab', 'netbox',
  'ifconfig', 'tcpdump', 'iptables', 'nftables', 'ip', 'tclsh', 'cron', 'git',
  'pip', 'vagrant-libvirt', 'libvirt', 'bash', 'ssh', 'scp', 'sftp', 'telnet',
  'wemulate', 'bgpipe', 'sysctl', 'vtysh', 'debug', 'show', 'sh', 'netconf',
  'restconf', 'gnmi', 'grpc', 'jinja2', 'yaml', 'json', 'e.g.', 'i.e.', 'etc.',
  'et', 'al.', 'de', 'van', 'von', 'der', 'la', 'le', 'du', 'nbsp',
  'x86', 'macos', 'aka', 'a.k.a.', 'ios', 'nx-os', 'junos', 'eos',
}
VERBS_UP = {
  'set', 'turn', 'shut', 'log', 'sign', 'scale', 'back', 'look', 'roll', 'fall',
  'break', 'start', 'power', 'clean', 'speed', 'build', 'spin', 'wrap', 'mix',
  'give', 'take', 'bring', 'line', 'pick', 'fill', 'mess', 'check', 'count',
  'hand', 'hold', 'keep', 'kick', 'open', 'pay', 'phase', 'plug', 'pull', 'push',
  'put', 'slow', 'sort', 'split', 'stand', 'step', 'tear', 'tie', 'warm', 'write',
  'carry', 'figure', 'point', 'rule', 'sum', 'round', 'follow', 'boot', 'dial',
  'opt', 'weigh', 'spell', 'blow', 'trade', 'wind', 'drill', 'hook', 'cut', 'drop',
  'fire', 'free', 'hang', 'lock', 'burn', 'call', 'come', 'go', 'get', 'make',
  'work', 'show', 'throw', 'clear', 'wipe', 'bail', 'buy', 'sell', 'cool', 'calm',
  'shake', 'stay', 'rip', 'zero', 'bring', 'tune', 'switch', 'phase', 'filter',
  'tease', 'beef', 'gear', 'ramp', 'mop', 'type', 'lay', 'cash', 'max', 'level',
  'stack', 'pile', 'catch', 'grow', 'sneak', 'leave', 'leak', 'reach', 'run', 'try',
}
VERBS_IN = {'log', 'sign', 'plug', 'opt', 'turn', 'fail', 'hand', 'roll',
            'carry', 'move', 'fill', 'check', 'tune', 'power', 'cut', 'hang'}
ADVERB_PHRASES = {('game', 'over'), ('all', 'over'), ('it', 'over'), ('is', 'over'), ('are', 'over')}
PARTICLE_UP = {'up', 'off', 'out', 'down'}
PARTICLE_IN = {'in', 'on', 'over'}

def verb_base(w):
  w = w.lower()
  for suf in ('ing', 'ed', 's', 'es'):
    if w.endswith(suf) and len(w) - len(suf) >= 2:
      b = w[:-len(suf)]
      for cand in (b, b + 'e', b[:-1] if len(b) > 2 and b[-1] == b[-2] else b):
        if cand in VERBS_UP or cand in VERBS_IN:
          return cand
  return w

# a lowercase word after these might be part of a command (show interfaces,
# git config): capitalized, but reported for review
COMMAND_WORDS = {'show', 'debug', 'ip', 'ipv6', 'no', 'git', 'ssh', 'tclsh', 'vtysh',
                 'sysctl', 'clear', 'copy', 'sh', 'conf', 'event', 'action'}

VOWEL = re.compile(r'[aeiouyAEIOUY]')
WORD = re.compile(r"[A-Za-z][\w'’\-\.()]*")
SEP = re.compile(r'[:?!—–]|\s-\s')

report = []

def protected(w):
  core = w.strip(".'’")
  if not core:
    return True
  if core.lower() in PROTECT_LOWER or w.lower() in PROTECT_LOWER:
    return True
  if any(c.isdigit() for c in w) or '_' in w:
    return True
  if any(c.isupper() for c in core[1:].replace('-', '')):   # iBGP, IPv6, VMware, EVPN
    # but plain hyphenated Title-Case (Multi-Pod) is fine to process
    parts = core.split('-')
    if not all(p[:1].isupper() and (p[1:].islower() or not p[1:]) for p in parts if p):
      return True
  if not VOWEL.search(core):
    return True
  if '.' in core.strip('.'):       # file names, domains, e.g.
    return True
  return False

def protected_hyphen(w):
  """Hyphenated tokens left alone as a whole (product names, mixed case)."""
  core = w.strip(".'’")
  if core.lower() in PROTECT_LOWER:
    return True
  return '.' in core.strip('.')

def cap(s):
  return s[:1].upper() + s[1:]

def low(s):
  return s[:1].lower() + s[1:]

def fix_word(w, first, last, ctx, prev=None):
  """Return new spelling of word w (only first letters may change)."""
  if '-' in w.strip('-') and not protected_hyphen(w):
    parts = w.split('-')
    out = []
    for i, p in enumerate(parts):
      if not p:
        out.append(p)
        continue
      if protected(p):
        out.append(p)
      elif 0 < i < len(parts) - 1 and p.lower() in LOWER:
        out.append(low(p))
      else:
        out.append(cap(p))
    return '-'.join(out)
  if protected(w):
    return w
  lw = w.lower().rstrip('.')
  if first or last:
    return cap(w)
  if prev and (prev.lower(), lw) in ADVERB_PHRASES:
    return cap(w)
  if prev and prev in COMMAND_WORDS and w[:1].islower():   # commands are lowercase (ip, not IP)
    report.append(('after-command', ctx, prev + ' ' + w))
  if prev:
    vb = verb_base(prev)
    if (lw in PARTICLE_UP and vb in VERBS_UP) or (lw in PARTICLE_IN and vb in VERBS_IN):
      report.append(('phrasal', ctx, prev + ' ' + w))
      return cap(w)
  if lw == 'like':
    if prev and prev.lower() in ('i', 'you', 'we', 'they', 'would', 'do', 'does', 'did', "don't", 'don’t', 'will', 'might', 'should'):
      return cap(w)
    return low(w)
  if lw in LOWER or w.lower() in LOWER:
    if lw in AMBIGUOUS and w[:1].isupper():
      report.append(('ambiguous', ctx, w))
    return low(w)
  return cap(w)

KEEP = []    # per-file lowercase phrases formatted as commands in the body

def command_phrases(body):
  """All-lowercase phrases the post formats as commands/code (backticks, bold,
  <code>, <strong>, <b>): titles and headings keep them as written."""
  # single words aren't kept: "interface" or "logging" in bold are still
  # ordinary title words
  spans = re.findall(r'`([^`\n]+)`|\*\*([^*\n]+)\*\*|<(?:code|strong|b|kbd)>([^<]+)</', body)
  out = set()
  for sp in spans:
    sp = next(x for x in sp if x).strip()
    if sp and sp == sp.lower() and re.search(r'[a-z]', sp) and len(sp) <= 40:
      out.add(sp)
  # hyphenated/underscore keywords anywhere in commands or code blocks
  # (ip default-gateway, no ip next-hop-self eigrp, archive download-sw)
  code = ' '.join(next(x for x in sp if x) for sp in spans)
  code += ' ' + ' '.join(re.findall(r'(?s)```.*?```|<pre\b.*?</pre>', body))
  out.update(re.findall(r'(?<![\w-])([a-z][a-z0-9]*(?:[-_][a-z0-9]+)+)(?![\w-])', code))
  return sorted(out, key=len, reverse=True)

def keep_phrases(old, new):
  """Restore the original spelling of command phrases (same length: case only)."""
  for ph in KEEP:
    for m in re.finditer(r'(?<![\w-])' + re.escape(ph) + r'(?![\w-])', old):
      if ' ' in ph or '-' in ph or '_' in ph:
        new = new[:m.start()] + old[m.start():m.end()] + new[m.end():]
  return new

def chicago(text, ctx=''):
  """Apply title case to a plain-text title (no markup)."""
  # split into segments at subtitle separators; quoted/backticked spans protected
  tokens = re.split(r'([A-Za-z]\w*\(\w+\)\w*|`[^`]*`|"[^"]*"|“[^”]*”|\'[^\'\s][^\']*\'(?=\W|$)|https?://\S+|\s+|[:?!—–()\[\]/,;])', text)
  words = [i for i, t in enumerate(tokens) if t and WORD.fullmatch(t.strip(".'’\"“”")) and WORD.match(t)]
  # identify first/last word of each segment; any content token counts
  seg_first, seg_last = set(), set()
  prev_sep = True
  last_tok = None
  wset = set(words)
  for i, t in enumerate(tokens):
    if not t or t.isspace():
      continue
    if t.strip() in (':', '?', '!', '—', '–'):
      if last_tok is not None and last_tok in wset:
        seg_last.add(last_tok)
      last_tok = None
      prev_sep = True
      continue
    if t in ('(', ')', '[', ']', ',', ';', '/'):
      continue
    if prev_sep and i in wset:
      seg_first.add(i)
    prev_sep = False
    last_tok = i
  if last_tok is not None and last_tok in wset:
    seg_last.add(last_tok)
  prev = None
  for i in words:
    t = tokens[i]
    m = re.match(r"^([\"“']?)(.*?)([.,'’\"”]*)$", t)
    pre, core, post = m.group(1), m.group(2), m.group(3)
    if not core or not core[0].isalpha():
      continue
    tokens[i] = pre + fix_word(core, i in seg_first, i in seg_last, ctx, None if i in seg_first else prev) + post
    prev = core
  return keep_phrases(text, ''.join(tokens))

def apply_case(raw, old, new):
  """Map case changes old->new onto raw (raw has same letters, maybe escapes)."""
  if old == new:
    return raw
  la = [c for c in old if c.isalpha()]
  lb = [c for c in new if c.isalpha()]
  lr = [c for c in raw if c.isalpha()]
  if len(la) != len(lb) or [c.lower() for c in la] != [c.lower() for c in lr]:
    return None
  out, k = [], 0
  for c in raw:
    if c.isalpha():
      out.append(lb[k])
      k += 1
    else:
      out.append(c)
  return ''.join(out)

# --- headings -------------------------------------------------------------
PROT_MD = re.compile(r'(`[^`]*`|\{\{[<%].*?[>%]\}\}|\]\([^)]*\)|\{[#.][^}]*\}|<[^>]+>|&\w+;|&#\d+;|\[\^[^\]]*\])')
PROT_HTML = re.compile(r'(<[^>]+>|&\w+;|&#\d+;|\{\{[<%].*?[>%]\}\})')

def fix_mixed(s, prot, ctx):
  """Title-case text chunks of s, keeping protected chunks; first/last over whole."""
  parts = prot.split(s)
  # transform the text-only string, then map case changes back chunk by chunk
  plain = ''.join(p for i, p in enumerate(parts) if i % 2 == 0)
  new_plain = chicago(plain, ctx)
  if new_plain == plain:
    return s
  # map letters back into even parts
  lb = [c for c in new_plain if c.isalpha()]
  k = 0
  for i in range(0, len(parts), 2):
    chunk = []
    for c in parts[i]:
      if c.isalpha():
        chunk.append(lb[k]); k += 1
      else:
        chunk.append(c)
    parts[i] = ''.join(chunk)
  return ''.join(parts)

def process(path, dry):
  global KEEP
  t = open(path, encoding='utf-8').read()
  orig = t
  KEEP = command_phrases(re.sub(r'\A---\n.*?\n---\n', '', t, flags=re.S))
  changes = []
  m = re.match(r'---\n(.*?\n)---\n', t, re.S)
  if m:
    fm_text = m.group(1)
    try:
      fm = yaml.safe_load(fm_text) or {}
    except Exception:
      fm = {}
    title = fm.get('title')
    if isinstance(title, str):
      new = chicago(title, path)
      if new != title:
        lm = re.search(r'^title:[ \t]*(.*)$', fm_text, re.M)
        raw = lm.group(1) if lm else None
        newraw = apply_case(raw, title, new) if raw is not None else None
        if newraw is None or yaml.safe_load('t: ' + newraw)['t'] != new:
          report.append(('skip-title', path, title))
        else:
          fm_text = fm_text[:lm.start(1)] + newraw + fm_text[lm.end(1):]
          changes.append(('title', title, new))
      t = '---\n' + fm_text + '---\n' + t[m.end():]
    body_start = len('---\n' + fm_text + '---\n')
  else:
    body_start = 0
  head, body = t[:body_start], t[body_start:]
  if path.endswith('.md'):
    lines = body.split('\n')
    fence = None
    for i, line in enumerate(lines):
      fm_ = re.match(r'^\s*(```+|~~~+)', line)
      if fm_:
        if fence is None:
          fence = fm_.group(1)[:3]
        elif line.strip().startswith(fence):
          fence = None
        continue
      if fence:
        continue
      hm = re.match(r'^(#{1,6}\s+)(.*?)(\s*#*\s*)$', line)
      if hm and hm.group(2):
        new = fix_mixed(hm.group(2), PROT_MD, path)
        if new != hm.group(2):
          changes.append(('heading', hm.group(2), new))
          lines[i] = hm.group(1) + new + hm.group(3)
    body = '\n'.join(lines)
  # HTML headings (in .html files and raw HTML inside .md)
  def h(mm):
    inner = mm.group(3)
    new = fix_mixed(inner, PROT_HTML, path)
    if new != inner:
      changes.append(('heading', inner, new))
    return mm.group(1) + new + mm.group(4)
  body = re.sub(r'(<h([1-6])\b[^>]*>)(.*?)(</h\2>)', h, body, flags=re.S | re.I)
  t = head + body
  if t != orig and not dry:
    open(path, 'w', encoding='utf-8').write(t)
  return changes

if __name__ == '__main__':
  args = sys.argv[1:]
  dry = '-n' in args
  files = [a for a in args if a != '-n']
  if not files:
    print(__doc__, file=sys.stderr)
    sys.exit(2)
  changed = False
  for f in files:
    report.clear()
    for kind, old, new in process(f, dry):
      changed = True
      print(f'{f}\t{kind}\t{old}\t{new}')
    for kind, _, what in report:
      print(f'review: {f}: {kind} "{what}"')
  sys.exit(1 if changed else 0)
