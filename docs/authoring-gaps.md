# Authoring gaps found while building Professor Hoot

Written by the agent that built him, a fresh one given only the guide and the task. It changed nothing in
`lib/`. **Since then:** 1 to 11 are fixed in the guide or the tests, 9 with a new channel (`underlid`), 13
with a new word (`rh.tuft`) and 14 by listing the words. For 12 the guide gives the method but there is
still no word. He has been changed to use `underlid` and `rh.tuft`.

Built from `skills/rubberhose-character/SKILL.md`, the two existing sheets, `tests/words.ps` and the
library. No existing `cast/*/model.ps` was opened, but the source of `lib/` was: the comments of
`ink.ps`, `parts.ps`, `rig.ps`, `letter.ps` and `scene.ps`, and the bodies of `rh.bend`, `rh.hose`,
`rh.eye`, `rh.brow`, `rh.arm`, `rh.leg`, `rh.grip`, `rh.cel`, `rh.mark` and `rh.fuse`. So this is not
proof that the guide is enough alone. The first three gaps are why the source was needed.

## The guide

1. **`rh.bend` is not in the word table.** Anything that hangs from a limb (a sleeve, a wing) needs to
   know where the hose bends. Found it in `lib/parts.ps`; `hoot.wing` calls it.
   *Fix:* list `x0 y0 x1 y1 length side rh.bend mx my`, and `rh.eel`, which is missing too.
2. **"Reads the pose" does not say which channels.** I had to read `rh.eye` to learn that it ignores
   `turn` (so narrowing the far eye is my job) and uses `smile` to push up the lower lid.
   *Fix:* name the channels each face word reads.
3. **The sheet needs words the guide never explains:** `rh.wash`, `rh.font`, `rh.cshow`, `rh.inflate`,
   `rh.outline`, `rh.block`, `rh.lilt`. Copied the lines from Lucky's sheet.
   *Fix:* put the standard sheet heading in the guide as a block to copy.
4. **It contradicts itself about tests.** "Write two files and change nothing else", then "add him to
   the list in `tests/words.ps`". I tested a copy in `build/`. *Fix:* make that edit an exception.
5. **The test in "Done when" cannot find a new channel.** The sweep has a fixed list, so `swivel`,
   `crane`, `tufts`, `specs` and `ruffle` would pass without being tried. My copy sweeps them, the rig
   channels and a blend. *Fix:* sweep every numeric key of each rest pose.
6. **Heads that turn past three-quarters are not covered.** The guide's rule, move each feature `turn`
   times something, has no answer for a face going out of sight. I put features on a drum:
   `x = R sin(angle)`, width times the cosine, held at the edge past 90. *Fix:* give that recipe, or a
   library word for it.
7. **Only people-shaped figures are covered.** Nothing on beaks, wings, tails, paws or bare feet, or on
   a mouth with something in front of it. *Fix:* a short section for animals, with one worked example.
8. **A close hand balls up the arm.** "Keep the hand at 60 to 100% of the length away" rules out a hand
   on the chest or chin, which acting needs. I filled the inside of the bent elbow, which suits a
   sleeve but not a bare hose. *Fix:* say how to pose a hand near its own shoulder.

## The library

9. **`rh.eye` has one skin tone for both lids.** Grey upper lids on a white face also give grey bags
   when he smiles. I cap `smile` at 0.45 around the call, so his lower lids never rise.
   *Fix:* a separate tone for the lower lid.
10. **Nothing says `rh.mouth` works behind a beak or partly off a turned head. It does.** I assumed not
    and wrote my own, then tried the library's: it was better in all eight shapes, and `lick` came with
    it. He now uses it, clipped to the facial disc. *Fix:* one line: "draw the mouth inside
    `rh.celwith`, then the nose or beak over it".
11. **Held things are mirrored with the hand.** With flip -1, WHO'S WHO reads backwards. The pose passes
    the flip in: `{ handR 3 get hoot.book }`. *Fix:* a word that undoes the hand's flip, and a warning.
12. **No halo for a black limb over a black body.** The guide says to leave a sliver of paper, but only
    `rh.mitten` does it. I drew the arm fatter in white first, clipped to the body, using `rh.mark`.
    *Fix:* a halo version of `rh.hose` and `rh.marks`.
13. **`rh.fuse` grows every stroke by the full weight, tips included,** so a pointed feather gets a ball
    on its end. It showed most on the ruffled crest, which I drew instead as ink strokes with smaller
    grey ones on top. The hands still have it. *Fix:* taper the outline with the stroke.
14. **He leans on words that are not listed as public.** `rh.mark` (gap 12), and `rh.oval` with
    `rh.addoval` for spectacle rims. They have no line in the guide or in the lists at the top of the
    library files. *Fix:* list them, or offer a ring word.

## What he does not use

`rh.glove`, `rh.mitten`, `rh.shoe` and `rh.brow`: his hands, feet and brows are his own. The body, limbs,
eyes, mouth and pose handling are the library's. An animal gets less from the parts than a gloved figure.
