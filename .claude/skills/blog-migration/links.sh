#!/bin/bash
# Check the external links in migrated posts (step 5.4 of SKILL.md).
#
# Usage: links.sh <scratchpad> <post.md> ...
#
# Writes <scratchpad>/urls.txt (unique external links, web.archive.org links skipped) and prints
# one line per link:
#
#   <url> || <status> <effective URL> | <page title> [|| http: <status> <effective URL> | <title>]
#
# The https:// variant is tried first, with a browser user agent and then with curl's (some sites
# reject one or the other). The plain http:// result is added only when https:// fails.
# A 200 status alone doesn't mean the link works: compare the effective URL and the title with
# the link (redirects to home or search pages are dead links).
S=${1:?scratchpad directory}; shift
mkdir -p "$S"
grep -ohE 'https?://[^] )"<>]+' "$@" </dev/null | grep -v 'web\.archive\.org' | sed 's/[.,;:]*$//' | sort -u > "$S/urls.txt"
TMP="$S/links.$$"
BROWSER='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'
check() {
  r=$(curl -sL -m 20 -o "$TMP" -w '%{http_code} %{url_effective}' -A "$2" "$1" 2>/dev/null)
  t=$(tr -s '\r\n\t' ' ' < "$TMP" 2>/dev/null | grep -io '<title[^>]*>[^<]*' | head -1 | sed 's/<title[^>]*>//' | cut -c1-70)
  echo "$r | $t"
}
while read -r u; do
  h=${u/http:/https:}
  a=$(check "$h" "$BROWSER")
  if [ "${a%% *}" != 200 ]; then b=$(check "$h" 'curl/8.0'); [ "${b%% *}" = 200 ] && a="$b"; fi
  c=""
  if [ "${a%% *}" != 200 ] && [ "$h" != "$u" ]; then c=" || http: $(check "$u" "$BROWSER")"; fi
  echo "$u || $a$c"
done < "$S/urls.txt"
rm -f "$TMP"
