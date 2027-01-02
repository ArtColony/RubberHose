#!/usr/bin/env bash
# The Sunday page, drawn by us and printed by Newsprint (scripts/bootstrap.sh fetches it; needs Pillow):
#   scripts/sunday.sh print -o build/longest-throw.png --dpi 200            about 25 seconds
#   scripts/sunday.sh proof -o build/proof.png --dpi 120                    as drawn, with no press: a second
#   scripts/sunday.sh print -o build/x.png --dpi 600 --crop 32,90,200,120   a loupe: x,y from the top left, in points
# A balloon or a line of type that does not fit is an error.
set -euo pipefail
cd "$(dirname "$0")/.."; how=$1; shift
PSCAT=$PWD/.tools/bin/pscat exec python3 .tools/newsprint/scripts/newsprint.py "$how" "$PWD/gallery/longest-throw.ps" --strict "$@"
