#!/usr/bin/env bash
# Render every gallery piece into build/. Run scripts/bootstrap.sh once first.
# FILMS="wet-paint" renders only that film.
# Stills, the band and the sheets are independent, so they run together; a film uses every core, so each runs alone.
set -euo pipefail
cd "$(dirname "$0")/.."
B=.tools/bin; F=gallery/wet-paint-film.ps; mkdir -p build
NOW=$(python3 scripts/inputs.py); rm -f build/stills.src      # what these are drawn from: scripts/site.py will not publish anything older
pids=()
for f in wet-paint inkwell-sheet lucky-sheet hoot-sheet ballyhoo classics brushes film-lab lettering motion-strips moods colour-sheet one-red-cent borrowed-blue spillproof; do $B/pscat --png build/$f.png --dpi 96 gallery/$f.ps & pids+=($!); done
(echo '/filmprint false def'; cat $F) | $B/psanim frame - --at 12.85 -o build/take-clean.png & pids+=($!)
$B/psanim frame - --at 12.85 -o build/take-film.png < $F & pids+=($!)
($B/pscat --headless score/wet-paint.ps | python3 scripts/band.py - build/wet-paint.wav --seconds 22) & pids+=($!)
($B/pscat --headless score/type-reel.ps | python3 scripts/band.py - build/type-reel.wav --seconds 30) & pids+=($!)
($B/pscat --headless score/two-os.ps | python3 scripts/band.py - build/two-os.wav --seconds 20) & pids+=($!)
($B/pscat --headless score/one-red-cent.ps | python3 scripts/band.py - build/one-red-cent.wav --seconds 25) & pids+=($!)
($B/pscat --headless score/den.ps | python3 scripts/band.py - build/den.wav --seconds 50.5) & pids+=($!)
($B/pscat --headless score/motion-lab.ps | python3 scripts/band.py - build/motion-lab.wav --seconds 50) & pids+=($!)
($B/pscat --headless score/sure-thing.ps | python3 scripts/band.py - build/sure-thing.wav --seconds 57) & pids+=($!)
for p in "${pids[@]}"; do wait "$p"; done
scripts/sunday.sh print -o build/longest-throw.png --dpi 200 > /dev/null
echo "$NOW" > build/stills.src
$B/psanim sheet - --from 0.2 --to 21.5 --count 66 --cols 6 --thumb 320 -o build/film-sheet.png < $F & a=$!
$B/psanim sheet - --from 11.6 --to 14.1 --count 30 --cols 6 --thumb 320 -o build/take-twos.png < $F & b=$!
$B/psanim sheet - --at $(python3 -c 'print(",".join(f"{t:.2f}" for t in sorted([.3 + i * 55.8 / 101 for i in range(102)] + [43.9, 44.5, 51.1, 51.6, 52.2, 53.0])))') --cols 9 --thumb 240 -o build/sure-thing-sheet.png < gallery/sure-thing-film.ps & c=$!
$B/psanim sheet - --from 0.6 --to 49.5 --count 72 --cols 8 --thumb 280 -o build/motion-lab-sheet.png < gallery/motion-lab-film.ps & d=$!
$B/psanim sheet - --from .1 --to 19.3 --count 48 --cols 8 --thumb 280 -o build/two-os-sheet.png < gallery/two-os-film.ps & e=$!
$B/psanim sheet - --from .1 --to 24.1 --count 63 --cols 9 --thumb 240 -o build/one-red-cent-sheet.png < gallery/one-red-cent-film.ps & g=$!
wait $g; wait $e; wait $a; wait $b; wait $c; wait $d
D=; for f in ${FILMS:-den wet-paint sure-thing motion-lab type-reel two-os one-red-cent}; do rm -f build/$f.src
  # the backgammon film remembers its board, so it has one core to itself while the others use the rest
  if [ $f = den ]; then python3 scripts/den.py render -o build/den.mp4 --audio build/den.wav & D=$!      # fetches GamingDen the first time
  else $B/psanim render - -o build/$f.mp4 --audio build/$f.wav < gallery/$f-film.ps; echo "$NOW" > build/$f.src; fi; done
[ -z "$D" ] || { wait $D; echo "$NOW" > build/den.src; }
