#!/usr/bin/env bash
# Render every gallery piece into build/. Run scripts/bootstrap.sh once first.
set -euo pipefail
cd "$(dirname "$0")/.."
B=.tools/bin; mkdir -p build
for f in wet-paint inkwell-sheet ballyhoo; do $B/pscat --png build/$f.png --dpi 96 gallery/$f.ps; done
$B/psanim render - -o build/wet-paint.mp4 < gallery/wet-paint-film.ps
(echo '/filmprint false def'; cat gallery/wet-paint-film.ps) | $B/psanim frame - --at 10.95 -o build/take-clean.png
$B/psanim frame - --at 10.95 -o build/take-film.png < gallery/wet-paint-film.ps
$B/psanim sheet - --from 0.2 --to 15.6 --count 48 --cols 6 --thumb 320 -o build/film-sheet.png < gallery/wet-paint-film.ps
$B/psanim sheet - --from 10.2 --to 11.7 --count 18 --cols 6 --thumb 320 -o build/take-twos.png < gallery/wet-paint-film.ps
