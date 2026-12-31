#!/usr/bin/env bash
# Render every gallery piece into build/. Run scripts/bootstrap.sh once first.
# Stills, the band and the sheets are independent, so they run together; the film uses every core, so it runs alone.
set -euo pipefail
cd "$(dirname "$0")/.."
B=.tools/bin; F=gallery/wet-paint-film.ps; mkdir -p build
pids=()
for f in wet-paint inkwell-sheet lucky-sheet ballyhoo classics brushes film-lab lettering; do $B/pscat --png build/$f.png --dpi 96 gallery/$f.ps & pids+=($!); done
(echo '/filmprint false def'; cat $F) | $B/psanim frame - --at 12.85 -o build/take-clean.png & pids+=($!)
$B/psanim frame - --at 12.85 -o build/take-film.png < $F & pids+=($!)
($B/pscat --headless score/wet-paint.ps | python3 scripts/band.py - build/wet-paint.wav --seconds 22) & pids+=($!)
for p in "${pids[@]}"; do wait "$p"; done
$B/psanim sheet - --from 0.2 --to 21.5 --count 66 --cols 6 --thumb 320 -o build/film-sheet.png < $F & a=$!
$B/psanim sheet - --from 11.6 --to 14.1 --count 30 --cols 6 --thumb 320 -o build/take-twos.png < $F & b=$!
wait $a; wait $b
$B/psanim render - -o build/wet-paint.mp4 --audio build/wet-paint.wav < $F
