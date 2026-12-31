#!/usr/bin/env bash
# Stack and range checks, then determinism: the same frame alone, twice, must be the same bytes.
set -euo pipefail
cd "$(dirname "$0")/.."; B=.tools/bin; mkdir -p build
out=$($B/pscat --headless tests/words.ps); echo "$out"; grep -q '^words: ok$' <<<"$out"
for i in 1 2; do $B/pscat --no-meta --png build/det$i.png gallery/wet-paint.ps 2>/dev/null; $B/psanim frame - --at 10.9 -o build/detf$i.png < gallery/wet-paint-film.ps >/dev/null; done
cmp build/det1.png build/det2.png; cmp build/detf1.png build/detf2.png; echo "determinism: ok"
$B/psanim check - < gallery/wet-paint-film.ps > build/check.txt; ! grep -E 'error|no glyph' build/check.txt; echo "film: ok"
