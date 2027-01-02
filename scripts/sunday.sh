#!/usr/bin/env bash
# The Sunday page, drawn by us and printed by Newsprint (scripts/bootstrap.sh fetches it; needs Pillow):
#   scripts/sunday.sh gallery                                               build/longest-throw.png, about 25 seconds
#   scripts/sunday.sh proof -o build/proof.png --dpi 120                    as drawn, with no press: a second
#   scripts/sunday.sh print -o build/x.png --dpi 600 --crop 32,90,200,120   a loupe: x,y from the top left, in points
# A balloon or a sound that leaves its panel is an error.
set -euo pipefail
cd "$(dirname "$0")/.."; N=.tools/newsprint; how=${1:?gallery, print or proof}; shift
[[ $(git -C $N rev-parse HEAD 2>/dev/null) == "$(cat scripts/newsprint.rev)" && $N/.tools/rubberhose -ef . ]] ||
  { echo "Newsprint in .tools is missing, or is not the version in scripts/newsprint.rev: run scripts/bootstrap.sh" >&2; exit 1; }
if [[ $how == gallery ]]; then how=print; set -- -o build/longest-throw.png --dpi 200
else
  for a in "$@"; do       # by name in any case, and by whatever other name or link leads to the same file
    if [[ $(tr A-Z a-z <<< "$a") == *longest-throw.png* || $a -ef build/longest-throw.png || ${a#*=} -ef build/longest-throw.png || ${a#-o} -ef build/longest-throw.png ]]; then
      echo "only 'gallery' writes longest-throw.png: the site would publish this in its place" >&2; exit 1; fi
  done
fi
PSCAT=$PWD/.tools/bin/pscat exec python3 $N/scripts/newsprint.py "$how" "$PWD/gallery/longest-throw.ps" --strict "$@"
