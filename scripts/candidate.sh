#!/usr/bin/env bash
# Collect what a reviewer looks at:  scripts/candidate.sh NN   makes reviews/candidates/NN after scripts/render.sh and
# scripts/site.py. Page captures are added when tests/gallery.cjs has left them in build/.
set -euo pipefail
cd "$(dirname "$0")/.."; C=reviews/candidates/$1; B=.tools/bin/psanim; mkdir "$C"
A=gallery/sure-thing-film.ps; W=gallery/wet-paint-film.ps; M=gallery/motion-lab-film.ps; p=()
one() { $B frame - --at $2 -o $C/$3.png < $1 >/dev/null & p+=($!); }
row() { $B sheet - --at $(python3 -c "print(','.join(f'{x/24+.001:.3f}' for x in range($2,$3,${5:-1})))") --cols 6 --thumb 380 -o $C/$4.png < $1 >/dev/null & p+=($!); }   # neighbouring frames, first to last
one $A 36.6 sure-thing-reverse; one $A 39.1 sure-thing-close; one $A 13 sure-thing-wide; one $W 12.85 wet-paint
row $A 416 440 frames-roll; row $A 146 164 frames-he-sees-him; row $A 118 172 frames-entrance 3; row $A 894 930 frames-turn-round 2; row $A 1054 1078 frames-coin; row $A 1246 1276 frames-last-gag
row $W 386 410 frames-flinch 2; one $W 17.2 wet-paint-close; row $M 748 772 frames-mood-change; row $M 262 286 frames-take
for x in "${p[@]}"; do wait $x; done
$B sheet - --from .5 --to 29 --count 40 --cols 8 --thumb 280 -o $C/type-reel-sheet.png < gallery/type-reel-film.ps >/dev/null
cp build/site/masthead.png $C/; cp build/{sure-thing-sheet,film-sheet,motion-lab-sheet,motion-strips,moods,brushes,film-lab,lettering,classics,lucky-sheet,hoot-sheet,inkwell-sheet}.png $C/
cp build/gallery-1366.png build/gallery-390.png $C/ 2>/dev/null || echo "no page captures"
python3 - "$C" <<'P'   # sheets are grey: 64 greys look the same and take a third of the room
import sys
from pathlib import Path
from PIL import Image
for f in [*Path(sys.argv[1]).glob("frames-*.png"), *Path(sys.argv[1]).glob("*-sheet.png")]:
    Image.open(f).convert("L").quantize(64).save(f, optimize=True)
P
echo "$C: $(ls $C | wc -l | tr -d ' ') pictures, $(du -sh $C | cut -f1)"
