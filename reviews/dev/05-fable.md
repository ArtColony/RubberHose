<!-- As received, 31 December 2026. Only the indentation of the envelope is removed. -->
# RubberHose candidate 05: third development review

Reviewer model ID: claude-fable-5-2

## Verdict: REVISE

The work has grown a great deal and most of it is appealing, but three things hold it back: A Sure Thing does not fully read without explanation, Lucky sits close to an owned character with no clearance on record, and Professor Hoot is too busy to read at film size.

**What I judged and did not judge.** I opened all 17 pictures and judged from them. I read parts of docs/rights.md and grepped docs/design.md only to check ownership. I did not judge:
- sound, music, voices or lip-sync against audio;
- motion between sampled frames: slides, pops, eases, and whether holds are alive;
- the Wet Paint film (not in this set), so the 16.4 s pose pop from round 2 and all of candidate 04's fixes are unverified;
- whether anything runs from the stated commands.

Nothing in the repository was changed; crops are only in /private/tmp/claude-501/s/418363400076/scratchpad/fable-frames-05/.

## Scores

| Criterion | Score | Evidence |
|---|---|---|
| Historical fidelity | 3 (high) | Stills only; timing not judged. The street set in sure-thing-wide.png is the most period-like picture yet: wobbled layout lines, grey washes, a moon that reacts (surprised at 26.9 s). Still pulling it down: silent-film intertitles on a 1930 sound-era look, a reverse-angle cut at 34.6 s, Hoot's fussy modern detail, soft blurred windows on the EATS wall (frames 830–1152), and very clean character ink. |
| Aesthetic appeal | 4 | sure-thing-wide.png, the roll (roll-twos.png, 17.4–18.7 s), the two-shot at 37.2 s, the HOT DOG letter characters and the Bijou marquee in lettering.png are all worth looking at. |
| Character identity | 3 | Inkwell remains strong. Lucky is appealing but close to King Dice, and from the front he stops reading as a die. Hoot is recognisable by tufts and spectacles but cluttered. |
| Motion and acting | 3 (provisional) | From strips only. The roll is a real tumbling cube with a separate hat, dust and a landing; the strut cycle and the planted-hand lean in motion-strips.png are sound. One abrupt change in the roll and a frozen listener in speech-twos.png are noted below. |
| Face and interaction | 4 | Moods in psavatar-poses.png read at thumbnail size for all three characters. Hoot's wing round Lucky and the tap on the nose (37.2 s) is real interplay. "Listening" is the weak pose. |
| Brushes, fonts, finish | 4 | The ink strokes now taper, the washes have texture, and four print stocks work from one negative (film-lab.png). Ballyhoo is good. Bijou is too thin at intertitle size. |
| Reuse and implementation | not judged | The pictures suggest one rig driving five figures and fifteen moods, but I read no code. |
| Delivery and provenance | not judged | One provenance gap is noted under ownership. |

## Ranked findings

1. **The bet's geometry is unclear (9.75–34 s).**
   - **Why it matters:** the card says "call the side that faces you", but Hoot stands beside Lucky and every result is shown to the camera. When Lucky shows six "to win" (28.4–31 s), it faces us, not Hoot, so the cheat and its failure do not register.
   - **Fix:** stage the bet along one axis. After each roll have Lucky land turned toward Hoot, and have Hoot point at what he sees.

2. **Nose-as-the-one-pip is established too late.**
   - **Why it matters:** the whole gag depends on his face being the "one" side. That is only shown at 37.2 s, when Hoot taps his nose. Until then the floating "1" (19.2, 21.7, 23.2 s) can read as a roll count or a score.
   - **Fix:** on the first landing, pop the "1" out of the nose itself, or flash the nose as a pip, and have Hoot point at it.

3. **The cut at 34.6 s reads as a new location.**
   - **Why it matters:** the camera crosses to the other side of the street (lamp now on the right, an EATS shopfront). I first read it as the pair going to a diner. A reverse angle is also unusual for the period.
   - **Fix:** keep the camera where it is and let Hoot turn Lucky round by the shoulders, or carry a shared landmark across the cut (the soap box and cane seen from behind).

4. **Lucky is close to King Dice.** See the ownership section. Changing his sheet tagline and removing the moustache-like line are the cheap fixes; a clearance note is the necessary one.

5. **Hoot is too busy and goes muddy in wide shots.**
   - **Where:** hoot-sheet.png; film frames 192, 604 and 792.
   - **Why it matters:** ragged feather spikes, belly scallops, a grey hood, a black coat, white feather hands and spectacles all compete. At wide size he is a dark tangle, often standing on top of the poster and window. At 33.0 s, passing behind Lucky, the two merge with the soap box.
   - **Fix:** reduce him to three shapes (white face disc, solid black coat, plain grey belly with four or five scallops). Keep spikes only at the silhouette edge, as the board notes for 1930 fur. Move the poster left so he has clear wall behind him.

6. **From the front Lucky reads as a blank block.**
   - **Where:** 19.4 s, 49.5 s; "Front" on lucky-sheet.png.
   - **Why it matters:** the pips are only a thin strip on top, so the final image of the film is a sad white box.
   - **Fix:** keep him slightly three-quarter in every held pose so one pipped side shows, or deepen the visible top face.

7. **Intertitles are too small and thin.**
   - **Where:** 9.75, 15.2, 29.1, 38.6 and 44.5 s.
   - **Why it matters:** Bijou's hairlines at about 4% of frame height are hard to read at 960 px. The first card holds about 2.5 s for twelve words.
   - **Fix:** set dialogue in Ballyhoo or a heavier Bijou at 7–8% of frame height, break into shorter lines, and hold about one second per three words.

8. **The ending has no button.**
   - **Where:** 44.5–50.5 s.
   - **Why it matters:** Lucky says "Best of three?", rolls alone, lands on his face again and sulks into the iris. It is a repeat of the gag, not a topper.
   - **Fix:** add one last beat, for example Hoot's wing reaching back into frame to tap the nose once more, or the moon mouthing "One".

9. **A moustache-like line is back on open grins.**
   - **Where:** Lucky at 19.4 s (sure-thing-a.png, frame 465); Inkwell in wet-paint.png.
   - **Why it matters:** the lower-lid line runs through the nose into curled cheek ticks and reads as a pencil moustache. On Lucky it also strengthens the King Dice echo.
   - **Fix:** stop the lid line at the nose on every open-mouth shape.

10. **The EATS set is weaker than the first street.**
    - **Where:** frames 830–1200.
    - **Why it matters:** its windows are soft blurred rectangles and the wall is nearly empty, which reads as digital.
    - **Fix:** draw the windows with ink frames and flat washes, and add the brick patches and layout lines used in the first set.

11. **"Listening" reads as a wave.**
    - **Where:** psavatar-poses.png, third column, all three characters.
    - **Why it matters:** an avatar adapter needs this state to be unmistakable, and it currently matches "Greet" in the motion lab.
    - **Fix:** lean toward the speaker, tilt the head, and cup a hand to the ear or fold the hands. Also, "surprised" uses ruler-straight arms; give them a curve.

12. **Two motion details visible in the strips.**
    - **Roll:** between frames 416 and 418 Lucky's arms and legs vanish in one drawing; add a drawing of them pulling in.
    - **Speech:** in speech-twos.png (38.4–40.8 s) the listener is one held drawing with a single blink while the speaker moves only an arm; give the listener the idle bounce and a reaction.
    - **Not verified:** the strip labels MID and AA are not on the model-sheet mouth charts, and at that size I could not check mouths against labels.

## Period and content checks

- **Mode:** the piece sits in the reference board's Mode C (Fleischer 1930). The intertitles and the floating numeral belong to Mode A; that mixing is the main fidelity cost after finding 3.
- **Two-colour print:** the teal in film-lab.png leans bluer than the board's green family. It is labelled an approximation, which is honest.
- **Bijou:** plausible as a late-1920s display face, but drawn very evenly; the board warns against generic Art Deco type.
- **Content (board section 4):** pass for all five figures. They are clearly objects and animals. The betting theme is a street pitch with no stereotype, leering or body jokes. Nothing was seen from the board's "will not reproduce" list.

## What works; keep

- The roll: true rotation, the hat tumbling separately, dust, landing (roll-twos.png).
- The moon as a reacting bystander.
- The "Who's Who" pun and the Wet Paint poster with Inkwell's moustache.
- The 37.2 s two-shot.
- Lucky's correct pip layout (opposite faces sum to seven across sheet and roll).
- Inkwell's new profile and the curved arm in wet-paint.png.
- Ballyhoo, the marquee and the HOT DOG letters.
- The print stocks.
- The spotlight stage in psavatar-poses.png.

## Does anything come too close to something somebody owns?

All resemblance judgements here are from memory, not legal advice.

- **Lucky: yes, a real concern.** A die character who is a gambling hustler, in this style, with a cane, a toothy grin, the sheet tagline "Your host for the evening" and an accidental thin moustache, recalls King Dice from Cuphead. Differences exist: he is a whole cube with limbs, not a die-headed man in a suit, and he wears a boater. I would not call it a copy, but I found no clearance note for Lucky or Hoot in docs/rights.md or docs/design.md. Record one, drop the "host" line, and fix the moustache line.
- **The cat and dog in the motion lab.** They match the Felix (1928) and Bimbo (Dizzy Dishes, 1930) descriptions in docs/rights.md: solid pupils, no gloves or shoes on the cat; white hanging ears, derby, gloves and big shoes on the dog. The copyright position recorded there looks followed. The trademark cautions in that file still apply, and neither is named on screen, which is right.
- **Professor Hoot: low risk.** A bespectacled owl scholar is a stock type. Disney has a "Professor Owl" (1953), but Hoot shares no specific design with it that I can recall. Keep him out of any pairing with the cat, since rights.md lists the later Felix series' "Professor" as off limits.
- **Titles and props: low risk.** "A Sure Thing", "Who's Who", "Bijou", "EATS" and "Hot Dog" are generic phrases or pun props. "Who's Who" is also a real directory title; as a book-cover joke it is unlikely to matter.
- **Inkwell:** my earlier caution on the name stands and is recorded as the owner's decision.

## Does the story read? My reading from the sheet alone

Lucky, a die working a street pitch beside a soap box, bets Professor Hoot the pot if he can call the side that faces him, and Hoot calls "One". Lucky rolls himself several times and a "1" pops up each time, so he throws himself harder, comes up six and claims the win; Hoot walks round him, and outside a diner taps his nose and says "One" again. Hoot leaves, Lucky asks "Best of three?", rolls alone, and ends up glum.

- **What carried it:** the terms of the bet, both "One" calls, "Six! Six! I win!" and "Best of three?" came from the intertitles. The rolls, the walk-round and the nose tap came from the drawings.
- **What I had to work out afterwards:** that his face is the one side with the nose as the pip, that six is therefore his back, and that the diner is the same street seen from the other side. I got these from the enlarged frames, not from the sheet.
- **Answer:** partly. The outline reads; the reason Hoot cannot lose does not, until the nose tap.
