#!/bin/bash
#
# Verify migrated blog posts (see SKILL.md, step 5)
#
# Usage: [BASE=<git-ref>] verify.sh <scratch-dir> <post>...
#
# <post> is a post path with or without the .md/.html extension, for example
# content/posts/2008/06/display-locally-originated-bgp-routes. The original
# HTML is read from git (BASE, default HEAD). After the migration has been
# committed, set BASE to the commit before it (for example BASE=HEAD~1).
#
# Reports (per post): leftover conversion artifacts, md-check findings,
# vale findings other than spelling, text differences between the original
# HTML and the Markdown (ignoring shortcode braces and quote/ellipsis
# typography), and the number of boxes/figures in the rendered page compared
# with the original HTML.
#
set -u
if [ $# -lt 2 ]; then
  echo "Usage: $0 <scratch-dir> <post>..." >&2
  exit 1
fi
SKILL_DIR=$(cd "$(dirname "$0")" && pwd)
S=$1; shift
BASE=${BASE:-HEAD}
mkdir -p "$S"
cd "$(git rev-parse --show-toplevel)" || exit 1

POSTS=()
for p in "$@"; do
  p="${p%.md}"; p="${p%.html}"
  if [ -f "$p.md" ]; then
    POSTS+=("$p")
  else
    echo "$p.md does not exist (wrong branch or not migrated yet), skipping" >&2
  fi
done
[ ${#POSTS[@]} -eq 0 ] && exit 1

MD=()
for p in "${POSTS[@]}"; do MD+=("$p.md"); done

echo "== titles"
grep -H '^title:' "${MD[@]}"

echo "== title case (titles and headings that don't follow Chicago style)"
python3 "$SKILL_DIR/chicago.py" -n "${MD[@]}" | grep -v '^review:'

echo "== leftover artifacts"
grep -nE ':::|\{[.#][^}]*\}|\]\{|\\['"'"'.@$]|\*\*\*\*|<(span|div|p|br|font|a) |^#### |^ *-{5,} |\^[a-z]+\^' "${MD[@]}"

echo "== md-check (errors)"
tools/md-check.py "${MD[@]}" | grep -v '^Reading'

echo "== vale (without spelling)"
vale --output=line "${MD[@]}" | grep -v 'Vale.Spelling'

echo "== text differences"
for p in "${POSTS[@]}"; do
  git show "$BASE:$p.html" | awk 'n>=2; /^---$/{n++}' | pandoc --sandbox -f html -t plain --wrap=none > "$S/old.txt"
  awk 'n>=2; /^---$/{n++}' "$p.md" | pandoc --sandbox -f markdown -t plain --wrap=none > "$S/new.txt"
  # Ignore: shortcode braces, quote/ellipsis typography, image placeholders,
  # and -/+ pairs that are identical once those are removed
  git diff --no-index --word-diff=porcelain "$S/old.txt" "$S/new.txt" |
    grep -E '^[-+][^-+]' |
    sed -E 's/\{\{|\}\}//g' | grep -vE '^[-+]$|^-\[\]$' |
    grep -vE "^[-+].*[’'“”\"…]|^-\.\.\.\)?$" |
    awk '/^-/ { if (prev != "") print prev; prev = $0; next }
         /^\+/ { if (prev != "" && substr(prev,2) == substr($0,2)) { prev = ""; next }
                 if (prev != "") print prev; prev = ""; print; next }
         END { if (prev != "") print prev }' |
    sed "s#^#$(basename "$p"): #"
done

echo "== rendered pages"
rm -rf "$S/public"
hugo --quiet -d "$S/public" 2>&1 | tail -5
for p in "${POSTS[@]}"; do
  u=$(grep '^url:' "$p.md" | sed 's/url: *//')
  f="$S/public${u}"
  [[ "$f" == */ ]] && f="${f}index.html"
  if [ ! -f "$f" ]; then
    echo "$p: rendered page $f not found"
    continue
  fi
  html=$(git show "$BASE:$p.html")
  page=$(sed '/id="comments"/,$d' "$f")        # ignore reader comments
  o_box=$(echo "$html" | grep -oE 'class="(note|info|warn|more|update|important)"' | wc -l | tr -d ' ')
  o_img=$(echo "$html" | grep -o '<img ' | wc -l | tr -d ' ')
  n_box=$(echo "$page" | grep -oE 'class="(note|info|warn|update|important)"' | wc -l | tr -d ' ')
  n_img=$(echo "$page" | grep -o '<figure' | wc -l | tr -d ' ')
  left=$(echo "$page" | grep -cE '\{\{<|:::|\{\.|\]\{')
  echo "$u: boxes $n_box (HTML $o_box), figures $n_img (HTML images $o_img), leftover lines $left"
done
