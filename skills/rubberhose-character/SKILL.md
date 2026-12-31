---
name: rubberhose-character
description: Design and build a new RubberHose cartoon character (about 1928-1932, rubber-hose style) in PostScript, with a model sheet, using only the library's public words. Use when asked for a new cartoon character, a rig, a model sheet, or new poses and expressions for a RubberHose figure.
---

# Build a RubberHose character

You will write two files:

- `cast/<name>/model.ps`: the character
- `gallery/<name>-sheet.ps`: the model sheet

The only other edit is one line in `tests/words.ps`, at the end. Never edit `lib/`. If the library cannot do what you need, work round it inside `model.ps`
and write the gap down for whoever maintains it.

## Run it

From the repository root (run `scripts/bootstrap.sh` once if `.tools/bin` is missing):

```sh
.tools/bin/pscat --png build/<name>-sheet.png --dpi 84 gallery/<name>-sheet.ps
```

Then **look at the picture**, and change the drawing until it is good. Expect five or more
rounds. Zoom in by rendering at a higher `--dpi`, or draw one figure on a small page.
An error message names the word, the line and the stack of callers.

## Decide before drawing

1. **One idea.** What is he, and what does he want? Lucky is a die, so his nose is his one
   pip and he grins like a barker. A gag that comes from the thing itself beats an accessory.
2. **A silhouette nobody else has.** Fill it with black in your head: is it still him? The cast
   has a round-shouldered bottle (Inkwell), a cube on stilts (Lucky), a stooped owl (Hoot), a cat and a dog. Vary the
   body's mass, where the head sits, leg length, and how the figure stands.
3. **How he moves.** Slow or quick, from the hip or the head.
4. **Whose is he?** Yours. Name the nearest famous characters and stay clear of them.
   No demeaning stereotypes, which the period was full of.

## What makes it look like 1930

- Few, big shapes. Large solid blacks, large whites, and one or two greys. No gradients.
- Black hose limbs of even width, with no elbows or knees. White gloves only on dark arms.
- Eyes are tall, big, and touch each other. The pupil is large with a slice out of it.
- The face sits low and close: eyes, nose and mouth crowd together, forehead above.
- Every pose has a line of action. Lean the body, tilt the head, put weight on one leg, and
  let the two hands do different things. A symmetrical pose is a diagram.
- Ink is heavier on the shade side, already done for you by `rh.contour`. Weights of about
  4 to 5 for a figure 300 tall, 1 to 2.5 for marks inside.
- Things that look modern and wrong: even outlines, tiny features, highlights everywhere,
  corners rounded like an app icon, detail for its own sake.

## The model file

Ground is y = 0, he faces us, and stands about 280 to 330 tall. Copy this shape:

```postscript
%!PS
% Bun: one sentence about who he is. Needs lib/ink.ps, lib/parts.ps and lib/rig.ps.
% Channels over /bun.rest, besides those of lib/rig.ps:   (list yours here)
/bun.rest << rh.stand { } forall          % every channel of the standard rig, then your changes
  /hip [0 86] /smile 0.6 /ears 0 >> def

/bun.body [ 0 92 14 84 30 40 20 -6 0 -10 -20 -6 -30 40 -14 84 ] true rh.form def

/bun.head {                                % at the middle of the head
  [ 0 50 40 36 46 0 30 -32 0 -40 -30 -32 -46 0 -40 36 ] true rh.form 1 4.6 rh.cel
  [ -1 1 ] { /sd exch def
    gsave turn 12 mul sd 15 mul add 8 translate 15 25 sd 1 4.4 rh.eye grestore } forall
  gsave turn 14 mul -22 translate 24 4.4 rh.mouth grestore
  rh.ink rh.tone turn 20 mul -8 9 7 rh.disc
} bind def

/bun.leg { % foot bow dx
  2 index 4 1 roll 76 8 7 rh.leg           % the hose
  gsave rh.place 1 0.4 4.6 rh.shoe grestore } bind def
/bun.armL { handL armL -20 66 100 7.4 6.8 rh.arm  handL /holdL load /overL load { 4.6 rh.glove } rh.grip } bind def
/bun.armR { handR armR  20 66 100 7.4 6.8 rh.arm  handR /holdR load /overR load { 4.6 rh.glove } rh.grip } bind def

/bun.draw { {                              % pose bun.draw -
  footL legL -14 bun.leg  footR legR 14 bun.leg
  backL { bun.armL } if  backR { bun.armR } if
  gsave rh.body bun.body rh.ink 5 rh.cel
    gsave 0 128 translate tilt 8 mul rotate bun.head grestore grestore
  backL not { bun.armL } if  backR not { bun.armR } if
} rh.perform } bind def
```

Prefix every name with the character's (`bun.`). Inside `bun.draw`, each channel of the pose is
a plain name (`turn`, `smile`, `hip`), and `def` writes to a scratch dictionary that is thrown away.

## The model sheet

Load the libraries, then the model. Take `gallery/lucky-sheet.ps` as the pattern:
a wash background, the name in Ballyhoo, a row of turns (three-quarter left, front, three-quarter
right), a row of five attitudes that tell us who he is, and the row of mouths. Every figure
stands on `x y halfwidth rh.bar`. The heading and the background are always the same:

```postscript
[ /c 0 0 /c 0 1560 /c 1700 1560 /c 1700 0 ] 0.88 60 rh.wash        % form tone blotchsize
/B /Ballyhoo rh.font def
B 8 rh.inflate 30 0.05 rh.outline 52 -62 0.05 rh.block 0.8 rh.lilt 112 scalefont setfont
1 setgray (NAME) 850 1440 rh.cshow                                 % string x y, centred
B 26 scalefont setfont 0.3 setgray (What he is like) 850 1400 rh.cshow
```

Font words take a font and give a font, in units of a thousandth of its size: `n rh.inflate`
fattens, `n tone rh.outline` puts a line round it, `dx dy tone rh.block` gives it depth and
`n rh.lilt` makes it dance.

## Words

A **tone** is a grey 0..1 or `[r g b]`. A **shape** is points in order, smooth by default; `/c`
makes the next point a corner, and between two corners the line is straight.

| Stack | Word | |
|---|---|---|
| `[x y /c x y ...] true` | `rh.form` | compile a closed shape once; keep it with `def` |
| `form` | `rh.path` | append it to the path, to fill or clip |
| `form tone weight` | `rh.cel` | fill and ink it |
| `form tone weight {marks}` | `rh.celwith` | the same, with marks clipped inside |
| `form weight` | `rh.contour` | ink only |
| `[x y w  x y w ...]` | `rh.brush` | one tapering stroke in the current colour; w is half-width |
| `[ [..] [..] ]` | `rh.marks` | several strokes |
| `[ [..] [..] ] tone weight` | `rh.fuse` | strokes joined into one outlined shape: fingers, tails, tufts |
| `[ [..] [..] ] tone weight` | `rh.tuft` | the same, with the outline thinning at sharp tips: feathers, fur, claws |
| `x y rx ry` | `rh.disc` | filled oval, current colour |
| `x y rx ry` | `rh.oval`, `rh.addoval` | an oval as the path, and one more added to it: a ring is two, then `eofill` |
| `[x y w ...] plus` | `rh.mark` | a stroke added to the path, `plus` fatter, for a halo or a clip |
| `tone` | `rh.tone` | set the colour; `rh.ink rh.tone` for ink |
| `x0 y0 x1 y1 length side w0 w1` | `rh.hose` | a boneless limb of fixed length |
| `x0 y0 x1 y1 length side w0 w1 tone weight` | `rh.sleeve` | the same, pale with an outline |
| `x0 y0 x1 y1 length side` | `rh.bend` | gives `mx my`, the middle of that limb: hang sleeves and wings from it |
| `x0 y0 x1 y1 sway w0 w1` | `rh.eel` | a long limb that snakes |
| `/name weight` | `rh.glove` | `/open /relax /point /fist /hold /splay`; wrist at 0 0, fingers up, thumb to +x |
| `/name halo` | `rh.mitten` | bare black hand, same names |
| `tone soleTone weight` | `rh.shoe` | ankle at 0 0, toe to +x, sole at y = -20 |
| `rx ry side skin weight` | `rh.eye` | side -1 or 1; reads `brow asym lid blink gx gy smile pie iris underlid`. It ignores `turn`: narrow the far eye yourself |
| `width side weight` | `rh.brow` | reads `brow asym` |
| `halfwidth weight` | `rh.mouth` | reads `smile asym jaw roundness press bite lick tongue` |
| `foot bow dx length w0 w1` | `rh.leg` | hose from beside the hip to an ankle |
| `hand bow x y length w0 w1` | `rh.arm` | hose from a point of the body to a wrist |
| `hand hold over {glove}` | `rh.grip` | the hand and what it holds; `{glove}` is given the glove's name |
| `[x y turn flip]` | `rh.place` | move to a wrist or ankle (inside `gsave`) |
| | `rh.body` | move into the body's space, hip at 0 0 (inside `gsave`) |
| `x y` | `rh.onbody` | where a point of the body is on the stage |
| `<<changes>> base` | `rh.pose` | a new pose. Changes come first |
| `x y halfwidth` | `rh.bar` | the flat black shadow underfoot |

**Channels.** Face: `smile brow asym lid gx gy tilt turn` run -1..1; `jaw roundness blink press bite
lick` run 0..1. `lid` above 0 is wide-eyed and below 0 is half shut. `brow` below 0 scowls. `iris`
scales the pupil, `pie false` removes the slice, and `underlid` is the tone of the lower lid when it is
not the skin round the eye. Rig: `hip squash lean drag hatup`, `handL handR
[x y turn flip /glove]`, `footL footR [x y turn flip]`, `armL armR legL legR` bows -1..1, `holdL holdR
overL overR` procedures or null, `backL backR` booleans. L is the viewer's left. Add your own
channels for ears, tails, wings.

## Animals, and heads that turn right round

`cast/hoot/model.ps` is the worked example; `cast/felix` and `cast/bimbo` have muzzles and ears.

- **A beak or muzzle** goes over the library's mouth: draw `rh.mouth` inside `rh.celwith`, clipped to
  the face, then the nose or bill on top. All eight mouth shapes still read.
- **Fingers** may be feathers or paws: make a dictionary of `rh.tuft` strokes with the standard hand
  names (`/open /relax /point /fist /hold /splay`) and give your own word to `rh.grip`.
- **Wings and sleeves** hang from the arm: find its middle with `rh.bend`, and fill the inside of the elbow.
- **Past three-quarters**, put the features on a drum. A feature at angle `a` from the front, on a head
  of radius R turned by `t` degrees, sits at x = R sin(a + t), with its width times cos(a + t). Leave it
  out when the cosine is below about 0.1, and draw what is on the back when it is negative.

## Traps

- **Held things are mirrored with the hand**, so lettering on them reads backwards when flip is -1. Pass
  the flip in and undo it: `/holdR { handR 3 get hoot.book }`, where the word starts `1 scale`.
- **A hand on the chest or chin** breaks the 60% rule below. Bow the arm outwards and let the forearm
  cross the body; check the elbow does not close up into a ball.
- **A black arm across a black body**: draw the same limb first with `rh.sleeve`, 2 wider, tone 1,
  weight 0, clipped to the body.

- **A glove hanging down is turned 180**, since fingers point to +y at 0. Flip is 1 for the
  left hand and -1 for the right, to put the thumbs forward.
- **A limb with the wrong bow** loops through the body. If an arm looks tangled, change the sign.
- **A hose much shorter than its length** balls up. Keep the hand at 60 to 100% of the length away.
- **A turned head**: move the features `turn` times something, more for what sticks out (nose
  more than eyes). The far eye narrows. Move the far cheek in a little.
- **Black on black** loses the drawing. Part them with a sliver of paper or a `rh.mitten` halo.
- A name holding a procedure runs when named; use `/holdL load` to push it.
- `bind` fixes operators when the procedure is made. Define helper words before use anyway.
- `idiv` and `mod` take whole numbers only.
- Channel names are plain names while you draw. Do not `def` your own `turn`, `hip`, `lid`...
- `rh.rest` and `rh.stand` list every channel with its default: read them in `lib/parts.ps` and `lib/rig.ps`.

## Done when

- The sheet has turns, five attitudes, eight mouths and a name, and you have looked at it closely.
- Each attitude reads without its caption, and no two share a pose.
- In solid black he could not be taken for anyone else in `cast/`.
- He is not a copy of a character somebody owns.
- Every channel in his rest pose, yours included, draws at -1, 0 and 1: load him in `tests/words.ps`, add
  him to `/Cast` there, and run `tests/run.sh`. Add a line of your own for a channel with a wider range.
