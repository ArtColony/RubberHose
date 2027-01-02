#!/usr/bin/env bash
# Stack and range checks, determinism (the same picture made twice is the same bytes), and the film check.
# The parts do not depend on each other, so they run together; any failure fails the run.
set -euo pipefail
cd "$(dirname "$0")/.."; B=.tools/bin; F=gallery/wet-paint-film.ps; mkdir -p build
words() { local out; out=$($B/pscat --headless tests/words.ps); echo "$out"; grep -q '^words: ok$' <<<"$out"; }
still() { for i in 1 2; do $B/pscat --no-meta --png build/det$i.png gallery/wet-paint.ps 2>/dev/null; done; cmp build/det1.png build/det2.png && echo "still repeats: ok"; }
frame() { for i in 1 2; do $B/psanim frame - --at 12.85 -o build/detf$i.png < $F >/dev/null 2>&1; done; cmp build/detf1.png build/detf2.png && echo "frame repeats: ok"; }
film()  { $B/psanim check - < gallery/$1-film.ps > build/check-$1.txt && ! grep -E 'error|no glyph' build/check-$1.txt && echo "$1: ok"; }
filma() { film wet-paint; }
filmb() { film sure-thing; }
filmc() { film motion-lab; }
filmd() { film type-reel; }
filme() { film two-os; }
filmf() { film one-red-cent; }
# a score that stops at an error still prints what came before it, so ask pscat
score() { local p=() s; for s in wet-paint sure-thing motion-lab type-reel den two-os one-red-cent; do   # written without an error, and the band can play it
    { $B/pscat --headless score/$s.ps > build/$s.notes && ! grep Error build/$s.notes && python3 scripts/band.py - build/test-$s.wav < build/$s.notes >/dev/null; } & p+=($!); done
  for s in "${p[@]}"; do wait $s || return 1; done; echo "scores: ok (${#p[@]})"; }
band()  { python3 tests/band.py; }
# every character, packed on its own, draws from inside its own folder
packages() { local d r=0; d=$(mktemp -d build/pack.XXXXXX); python3 scripts/package.py all "$d/all" >/dev/null && python3 tests/install.py "$d" || r=1; rm -rf "$d"; [ $r = 0 ] && echo "packages: ok"; }
# every page of the gallery draws without an error
page() { local out; out=$($B/pscat --headless gallery/$1.ps 2>&1) && ! grep Error <<<"$out"; }
pages() { local p=() f; for f in $(grep -L '>> animation' gallery/*.ps | xargs grep -l setpagedevice | xargs -n1 basename | sed 's/\.ps$//'); do page $f & p+=($!); done
  for f in "${p[@]}"; do wait $f || return 1; done; echo "pages: ok (${#p[@]})"; }
# our two in GamingDen's room; only where scripts/den.py setup has fetched it, for that needs the network
den() { [ -d build/gamingden ] || { echo "den: SKIPPED (run: python3 scripts/den.py setup)"; return; }
  python3 scripts/den.py check >/dev/null && (cd build/gamingden && sed 's/(orbit)/(orbit) (lucky) (hoot)/' tests/personas/check.ps | "$OLDPWD/$B/pscat" --read-root . --headless - | grep "personas: 8 passed, 0 failed" >/dev/null) && echo "den: ok"; }
colour() { python3 tests/colour.py; }
alone() { local out; out=$($B/pscat --headless tests/alone.ps 2>&1); echo "$out" | tail -3; grep -q '^alone: ok$' <<<"$out"; }
penny() { local out; out=$($B/pscat --headless tests/penny.ps 2>&1); echo "$out" | tail -3; grep -q '^penny: ok$' <<<"$out"; }
sunday() { python3 tests/sunday.py; }
guides() { python3 scripts/check_guides.py; }
pids=(); for t in words still frame filma filmb filmc filmd filme filmf score band packages pages guides den colour alone penny sunday; do $t & pids+=($!); done
bad=0; for p in "${pids[@]}"; do wait "$p" || bad=1; done
[ $bad = 0 ] && echo "all: ok"; exit $bad
