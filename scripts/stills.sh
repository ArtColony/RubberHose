#!/usr/bin/env bash
# Fixed pictures for comparing before and after a change that should alter nothing:
#   scripts/stills.sh DIR        then   diff <(cd A; md5 -r *) <(cd B; md5 -r *)
set -euo pipefail
cd "$(dirname "$0")/.."; B=.tools/bin; D=$1; mkdir -p "$D"; pids=()
for f in wet-paint inkwell-sheet ballyhoo classics; do $B/pscat --no-meta --png "$D/$f.png" gallery/$f.ps 2>/dev/null & pids+=($!); done
for t in 5.2 9.6 12.85 17.1; do $B/psanim frame - --at $t -o "$D/film-$t.png" < gallery/wet-paint-film.ps >/dev/null 2>&1 & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
