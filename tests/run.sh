#!/usr/bin/env bash
# Stack and range checks, determinism (the same picture made twice is the same bytes), and the film check.
# The parts do not depend on each other, so they run together; any failure fails the run.
set -euo pipefail
cd "$(dirname "$0")/.."; B=.tools/bin; F=gallery/wet-paint-film.ps; mkdir -p build
words() { local out; out=$($B/pscat --headless tests/words.ps); echo "$out"; grep -q '^words: ok$' <<<"$out"; }
still() { for i in 1 2; do $B/pscat --no-meta --png build/det$i.png gallery/wet-paint.ps 2>/dev/null; done; cmp build/det1.png build/det2.png && echo "still repeats: ok"; }
frame() { for i in 1 2; do $B/psanim frame - --at 12.85 -o build/detf$i.png < $F >/dev/null 2>&1; done; cmp build/detf1.png build/detf2.png && echo "frame repeats: ok"; }
film()  { $B/psanim check - < $F > build/check.txt && ! grep -E 'error|no glyph' build/check.txt && echo "film: ok"; }
band()  { python3 tests/band.py; }
pids=(); for t in words still frame film band; do $t & pids+=($!); done
bad=0; for p in "${pids[@]}"; do wait "$p" || bad=1; done
[ $bad = 0 ] && echo "all: ok"; exit $bad
