---
name: rubberhose-lettering
description: Make cartoon titles, intertitles, cinema signs with chasing bulbs, and letters that dance or have faces, using RubberHose's original fonts and font functors in PostScript. Use for title cards, credits, posters, signs and speech captions in a 1930s cartoon style.
---

# Letter a RubberHose title

A **font functor** takes a font and gives back a font: fatter, outlined, with depth, wobbling, lit. The result
works with `show`, `stringwidth` and everything else, so stack as many as you like.

```postscript
%!PS
<< /PageSize [700 240] >> setpagedevice
(lib/ink.ps) run (lib/scene.ps) run (lib/brushes.ps) run (lib/letter.ps) run (lib/bijou.ps) run
.3 setgray 0 0 700 240 rectfill
/Ballyhoo rh.font 8 rh.inflate 30 .05 rh.outline 56 -66 .05 rh.block .9 rh.lilt 110 scalefont setfont
1 setgray (HOT INK) 350 120 rh.cshow
/Bijou rh.bijou 34 scalefont setfont .9 setgray (a picture in one reel) 350 60 rh.cshow
showpage
```

| Font words | |
|---|---|
| `/Ballyhoo rh.font` | fat show-card brush, for titles and shouting |
| `/Bijou rh.bijou` | thick and thin, for cinema fronts, cards and speech |
| `/Times-Bold rh.adapt` | any outline font, so the functors below will take it |
| `n rh.inflate` | fatter by n |
| `n tone rh.outline` | a border |
| `dx dy tone rh.block` | solid depth |
| `amount seed rh.wobble` | an unsteady hand |
| `amount rh.lilt` | letters tip and hop on the line |
| `{x y -> x y} rh.warp` | any bend you can write |
| `pitch radius phase rh.bulbs` | light bulbs; add 1 to phase and they chase |

Sizes are thousandths of the letter's height. `string x y rh.cshow` centres. Colour with `setgray` before
showing. Order matters: outline then block gives the border depth too. Letter widths never change, so
bulbs, bounce or fatness will not reflow a line; leave extra room yourself for a very fat title.

**Coverage:** A–Z, a–z drawn as small capitals, 0–9 and `. , ' - ! ? : &` with quotes in Ballyhoo. Anything
else draws a hollow box so that you see it. No accents.

**Moving letters.** Show one letter at a time, each a tenth of a second later. Or use
`cast/letters`: `<< /glyph /M >> letter.rest rh.pose letter.draw` gives an M with a face, arms and legs, and
every mood in `lib/acting.ps` works on it.

## Rules that keep it good

1. One loud face to a card. Ballyhoo for the title, Bijou for the rest.
2. Titles at three sizes at most, and the title at least three times the next.
3. White letters on a dark card, with depth down and to the right.
4. Below about 16 points use a plain face with no functors.
5. Show each intertitle for about a third of a second a word, and never under 1.2 s.
6. Do not copy a studio's title card, shield or rings.

`gallery/lettering.ps` shows both faces, every functor and a sign.
