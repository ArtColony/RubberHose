---
name: rubberhose-acting
description: Animate RubberHose cartoon figures in PostScript with psanim - moods, takes, walks, lip sync, interruptions, scenes with several characters, and scoring to picture. Use when asked to make a RubberHose character move, react, talk or perform, or to make a cartoon short.
---

# Make a RubberHose figure act

A pose is a dictionary and time is a number. Every word here is a function from time to pose, so any
frame can be drawn alone and comes out the same. Nothing remembers anything.

## A film, whole

```postscript
%!PS
<< /Size [960 720] /Duration 3 /FPS 24 /Background [.9 .9 .9] >> animation
(lib/ink.ps) run (lib/parts.ps) run (lib/rig.ps) run (lib/motion.ps) run (lib/acting.ps) run (lib/speech.ps) run
(cast/lucky/model.ps) run
/scene {
  /t now 24 rh.on def                                    % on ones, as sound cartoons mostly were; 12 holds each drawing for two
  gsave 480 90 translate 0 -4 64 rh.bar
    lucky.rest [ [.3 /greet] [1.6 /surprise .2] ] t rh.direct
    [ .2 1.3 ] t rh.blinks  lucky.draw grestore
} def
```

From the repository root (psanim reads from standard input):

```sh
.tools/bin/psanim check - < film.ps                                  # errors, and pops between frames
.tools/bin/psanim sheet - --from 0 --to 3 --count 24 --cols 6 -o sheet.png < film.ps
.tools/bin/psanim frame - --at 1.7 -o frame.png < film.ps
.tools/bin/psanim render - -o film.mp4 --audio film.wav < film.ps
```

**Look at the sheet before you render.** If the story does not read from the sheet, it will not read moving.

## Words

| Stack | Word | |
|---|---|---|
| `rest t /mood` | `rh.mood` | how he looks t seconds into a mood |
| `rest cues t` | `rh.direct` | `[ [start /mood seconds] ... ]`; a cue may cut into the last one and nothing jumps |
| `cues t` follows a pose | `rh.lips` | `pose [ [start /shape] ... ] t rh.lips` |
| `track t` | `rh.act`, `rh.play` | your own key poses: `[ [start land pose /ease bow] ... ]`; `rh.play` adds overlap to hat, tie and body |
| `pose times t` | `rh.blinks` | |
| `pose t period depth` | `rh.bounce` | knees keep time, so a held pose is alive |
| `pose t period stride lift dir` | `rh.strut` | legs walk; move him 4 x stride / period a second and he will not slide |
| `pose t period` | `rh.swing` | arms to go with it |
| `t rate` | `rh.on` | 12 is "on twos" at 24 frames a second |

**Moods:** idle greet listen think speak laugh smile surprise confusion frustration sadness agree disagree
celebrate farewell. They need `/shoulder` and `/head` in the rest pose. Give a figure its own version, or a
new one, with `/moods << /greet { 1 /smile S  1 150 .9 0 /open H } >>` in its rest pose; the short words
(`S B H K J W`) are explained at the top of `lib/acting.ps`.

**Eases:** `/cut /line /ease /snap /over /drop /wind /swing`. `/snap` for reactions, `/over` for arriving,
`/wind` to back up first, `/drop` for falling, `/ease` for thought.

**Mouth shapes:** `rest MBP AA EE O OO FV L mid`. Drive the mood with `rh.direct` first, then lay `rh.lips`
over it, so he goes on feeling what he feels while he says it.

## How to make it good

1. **Hold.** A pose needs about half a second to be read. Most weak animation has too little stillness.
2. **Anticipate.** Down before up, back before forward. `lib/motion.ps`'s take in
   `gallery/motion-lab-acts.ps` goes: sees it, sinks and shuts his eyes, shoots up, shivers, settles.
3. **One thing at a time.** When one figure acts, the other listens. Give the listener a cue too.
4. **The eyes go first,** then the head, then the body.
5. **Cut or move in** for a small thing: a coin, a look. `lens` in `gallery/sure-thing-film.ps` does it.
6. **Hands stay put.** For a hand on a post, give the hand fixed stage numbers and move the hip.
7. Reach past an arm's length on purpose. The hose thins as it stretches and that is the joke.

## Several characters

Use one clock. Write each one's cue list beside the other's, in seconds from the same start, as in
`luckytalk` and `hoottalk` in `gallery/motion-lab-acts.ps`. A reaction starts .1 to .3 s after its cause.

## Speech from recordings

`scripts/cues.py` turns a psavatar performance into mouth cues and a .wav, so the film no longer needs a
speech engine. Use one sentence to a line: Flite gives no phoneme timing for more, and the mouth
then only follows loudness.

## Sound

Write the score in PostScript on the film's clock with `lib/score.ps`, and let `scripts/band.py` play it.
Copy `score/sure-thing.ps`. A sound belongs to the frame where the thing happens, not to the start of the
move. **You cannot hear it: say so,** and ask someone who can to listen.

## Traps

- `now` is a real. `mod` and `get` need `floor cvi` first.
- A name holding a procedure runs when it is named. Push it with `/d load`.
- Scenery in `cachedlayer` must not depend on `rh.boil`: set it to 0 inside.
- Do not name a word after an operator (`roll`, `ln`, `raise`): it breaks other words, far away.
- Cues must be in time order.

## Done when

`psanim check` reports no error, every cut it warns about is one you meant, the sheet tells the story
without captions, no hand covers its own face by accident, and no foot slides.
