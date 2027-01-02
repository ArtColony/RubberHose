# Lucky's Longest Throw: plan for a Sunday page

Not drawn yet. RubberHose draws the page; [Newsprint](https://github.com/ArtColony/newsprint) prints it.

## Story

Newsprint's own *Sideshow* page has Lucky having his portrait painted, in straight rows. This one is a single story over a whole page.

1. Lucky strolls: "Nobody tells Lucky where to go!" The shadow of a hand falls on him.
2. A huge white glove snatches him up and throws him.
3. He tumbles through two rows of panels, left to right, and back to the left down the sloping gutters between them, so the
   reading order holds. He picks something up in each panel (washing, cake, a fish) and still has it at the end.
4. Last panel, the full width: Inkwell and the Professor at a table, playing a board game. The board is this page, drawn small, and the
   panel numbers were its squares. Hoot: "A two." Inkwell: "That's all? Throw him again!" Lucky: "Just where I meant to go!"

The two is true: it is the side on top of his cube. Keep the players out of the earlier panels, so that they are a surprise.

## Printing, tried with one panel

Newsprint at `03c1f610c634068cb2ceebf0cc9fb2182543d948`, in `.tools/newsprint` (sparse: `lib scripts fonts`), with its
`.tools/rubberhose` a link to this repository, so that it prints our working copy of the cast and not the one it pins. Do not run
its own bootstrap there: that replaces the link.

    PSCAT=$PWD/.tools/bin/pscat python3 .tools/newsprint/scripts/newsprint.py print /full/path/page.ps -o build/page.png --dpi 200

- Needs Pillow. A 300 x 220 point panel took 1.6 seconds at 200 dpi; a full page has not been timed.
- Header: `press=comic stock=funnies colour=yes inks=comic keyink=comic`. Load `lib/cartoon.ps` with `/np.colourcast true def`.
- Do not load `lib/stock.ps`: colour comes from the plates. Give `/rh.paints` the old chart's quarter tints.
- `np.polypanel` makes the sloping panels. It clips, so draw the tumbling Lucky afterwards, in page coordinates.

## Still to do

Draw it; add the pinned copy to `scripts/bootstrap.sh`, `render.sh`, `inputs.py` and the workflow (with Pillow); tests; reviews by
Fable, Astra and Sol; a pull request. Ask the owner before merging.
