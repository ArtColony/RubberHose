# Development review 7: Fable, candidate 07

Model: claude-fable-5-2, read-only. Verbatim.

DEVELOPMENT REVIEW 7 — Fable, candidate 07
Model ID: claude-fable-5-2. Read-only; nothing in the repository was changed.

How this was done, so you can weigh it:
- All 21 pictures in reviews/candidates/07 were viewed first, in the order you listed (gallery-1366 in four crops).
- I then pulled a small number of frames from /Volumes/T7/dev/RubberHose/build/sure-thing.mp4 (57 s, 1368 frames, matches the sheet header) and build/wet-paint.mp4. You did not hand me those files; I used them only to check things the sheets raised. Crops are in /private/tmp/claude-501/s/418363400076/scratchpad/fable-frames-07/ (cards.png, ending.png, roll.png, hoot.png, blow.png, four.png, wp.png).
- My scores and the twelve finding headings were fixed in a short note before I opened 06-astra.md, 06-response.md, 05-response.md and the rights notes. The fuller wording below was written after reading them, so the prose is not blind, but no score or finding was changed by that reading. Disagreements are in the last section.
- Not judged: sound of any kind (an audio stream exists; I did not hear it), motion between sampled frames except where a crop is named, the Den, motion-lab and type-reel films beyond their sheets, the code.

(1) WHAT HAPPENS, FROM THE SHEET ALONE
Lucky the die bets Professor Hoot to call the side that faces him; Hoot calls "One", and every roll comes up one. Lucky hurls himself across the street to land on six and claims the win, but Hoot walks round to his other side, where his face with its single nose-pip is the one. Hoot leaves, Lucky tries "best of three" alone, gets one again, and a wing reaches back in for a last tap.
What the sheet did not carry to me: that Hoot collects the stake in Lucky's hat and that the wing at the end is returning the hat. I saw the hat return only in my own ending.png crop.

(2) SCORES
- Historical fidelity: 4 (low). Black-core figures, pie-cut eyes, three-dart gloves, grey-wash street, ornamented cards (cards.png), hat with a life of its own in the rolls (roll.png). Against it: the over-the-shoulder shot's flat block skyline (sure-thing-reverse.png), soft airbrushed gradients on Lucky's cube faces, the perfectly concentric moon halo, and several ruler-straight limbs.
- Aesthetic appeal: 4. masthead.png, wet-paint.png, sure-thing-wide.png and sure-thing-close.png are pictures I would show. sure-thing-reverse.png is not.
- Character identity: 4. All three originals survive thumbnail size on the gallery (g1.png, g2.png). Hoot is the big gain since 05: black head and coat, white face, readable at wide size (sure-thing-wide.png).
- Motion and acting: 3. Good: the rolls escalate and the hat lags and tumbles (roll.png); the ending has three clear beats (ending.png). Bad: the turn-round has six identical frames then a jump (blow.png, frames 898–903 then 904); the strut's head and grin do not change across twelve drawings (motion-strips.png row 1); the reach is a rigid vertical stick (row 3).
- Face and interaction: 4. Lucky's fret at 25.6 s, the dejected squat at 42–44 s and the plain one-pip face (sure-thing-close.png) all read at once. Hoot in the listening position has a little life in the first frames of a roll and then holds (hoot.png): acceptable, not lively.
- Brushes, fonts, finish: 4. Intertitles are now heavy, large and carry the speaker's head (cards.png). brushes.png and film-lab.png are solid. Small captions in the motion lab and type reel fail at film size (finding 5).
- Reuse and implementation: provisional 4 on picture evidence only (characters-differ.png shows one mood vocabulary across three rigs; the gallery shows a five-line program). Code not read; treat as not judged if you need a firm number.
- Delivery and provenance: partly judged. The web page is orderly, honest about Felix and Bimbo and about synthetic voices (g1–g3.png). Reproducibility, licences and sound not judged.

(3) FINDINGS, MOST IMPORTANT FIRST
1. The over-the-shoulder shot is the weakest picture in the film and sits on its most important beat. Where: 35.5–37.2 s, sure-thing-reverse.png, frame 873. Why: Hoot's back view is a solid black mass with two white ring eyes and crescents, so it reads as a new black creature staring at the camera, not as Hoot from behind. The background drops the wall, lamp, soap box and poster for flat grey blocks, so it also reads as a new place (the same fault as the EATS cut in 05). And Lucky's face here is closed eyes and a full grin, not a single pip, so the shot does not show "one". Correction: keep the angle but put Hoot in three-quarter back view with the white edge of his face and beak showing and the book under his wing, keep the lamp post and wall in frame, and have Lucky's face plain with one pip for the hold.
2. The turn-round does not read as a blow and it pops. Where: 37.3–38.5 s, blow-twos.png, my blow.png. Why: frames 898–903 are one unchanged drawing, then at 904 Lucky is suddenly edge-on with the hat in the air and Hoot in a new pose. There are no breath lines or puff at any size, so the cause is invisible. It also shows the audience a third time what the previous shot was meant to show. Correction: one anticipation drawing of Hoot's chest filling, a visible puff with speed lines for two drawings, and Lucky's first spin drawing only a quarter-turn on from his held pose.
3. Hoot's own moods are the least readable of the three. Where: characters-differ.png, bottom row, "celebrate" and "frustration". Why: both show him with his head turned away (black back of the head), so two of six moods have no face; frustration reads as the back-of-head gag, not a feeling. Lucky's "celebrate" (six pips, arms up, no face) only makes sense to someone who has seen the film. Correction: keep the head-turn as Hoot's take or surprise only; give celebrate and frustration front or three-quarter faces.
4. Ruler-straight limbs remain in several places. Where: characters-differ.png, Inkwell "celebrate" (a dead-straight arm that runs into the neighbouring figure's hand); motion-strips.png "Reach" at 2.25–3.85; the returning wing in ending.png. Why: a hose that goes straight reads as a stick; rule 1 of your own reference board. Correction: keep a shallow S or bow in every stretched limb, and let the long wing sag and whip as it comes in.
5. Small lettering is unreadable at film size. Where: motion-lab-sheet.png ("Five walks, and nobody slides", the take timeline labels, the dark-on-dark dialogue captions at 37–47 s, the tiny "One." on black at 48–49 s); type-reel-sheet.png ("Each line is one procedure", "Two faces, cut for RubberHose"). Why: about 2–3% of frame height, thin, some of it grey on grey. Correction: same rule you applied to A Sure Thing: Ballyhoo at intertitle weight, no line under about 6% of frame height, or cut the line.
6. The strut is legs only. Where: motion-strips.png row 1. Why: head angle, grin and eyes are the same in all twelve drawings; the body barely bobs. Correction: add an up-and-down on the passing positions, a head counter-tilt and one blink across the cycle.
7. Hoot's wingtip crosses Lucky's face in the payoff close-up. Where: frame 948, four.png lower right. Why: the feather tip lies across the nose and above the mouth and reads for a moment as a moustache, on the one frame where the face returns. Correction: stop the tip just short of the nose from the left.
8. The roll is a tucked hop, not a tumble. Where: roll.png, frames 420–440. Why: the cube keeps the same three faces up while it bounces, so "rolling" is carried only by the hat. Correction: show at least two changes of visible face during the flight.
9. The film sheet under-tells the ending and the stake. Where: sure-thing-sheet.png, 40–46 s and 51–53 s. Why: the coins going into the hat and the hat's return are not legible on the sheet; a reviewer or visitor judging from the sheet misses half the button. Correction: choose sheet frames at the coin arc and at the hat landing (about frames 1226 and 1238).
10. Gallery page details. Where: gallery-1366.png. Why: a blank hole under "Key drawings" beside the tall type-foundry card; the colour, modern-UI Den sits under "Pictures" between two period films and breaks the page's claim of "the manner of 1930"; native audio players read "0:00 / 0:00" in the capture (the wav files exist in build/site, so this is probably the capture, but check on a cold load). Correction: order the workshop cards so heights pair; move the Den to its own "Elsewhere" row.
11. The street wall and the reverse-shot skyline are still very clean. Where: sure-thing-wide.png. Why: even flat fills and a geometrically perfect moon halo; the paint box (brushes.png) has the uneven wash the set does not use. Correction: one uneven wash pass on the wall and pavement.
12. Wet Paint still has a small snap near 16.4 s. Where: build/wet-paint.mp4 frames 392–394 (wp.png). Why: arm and eye expression change together in one drawing. Much smaller than in 02; I could not match it exactly to the old 394→395 pop, so call it reduced, not re-verified.

(4) EARLIER FINDINGS
Settled, on picture evidence:
- 05-5 Hoot too busy: settled (sure-thing-wide.png, hoot-sheet.png).
- 05-7 intertitles small and thin: settled (cards.png).
- 05-8 no button: settled (ending.png).
- 05-10 EATS set: removed.
- 05-12 limbs vanish in the roll: settled at every-second-frame sampling (roll.png).
- 05-6 Lucky front view blank: settled in the film (held poses are three-quarter).
- 05-9 moustache-like line on Lucky and Inkwell: settled on the sheets and masthead; one accidental recurrence (finding 7).
- 02 italic serif sample: gone from lettering.png.
Partly settled:
- 05-1 bet geometry: better (Lucky lands turned toward Hoot, frame 458), but the new reverse shot reopens it (finding 1).
- 05-2 nose as the one pip: the plain-die close-up at 38.9 s is exactly right; the first "1" at 19 s still floats over a full face, so the idea is first made clear at 39 s.
- 05-3 cut reads as a new place: the old cut is gone; the new shot has the same fault.
- 05-12 frozen listener: slight movement, then a hold (hoot.png).
- 02 Wet Paint pop at 16.4 s: reduced (finding 12).
Not judged this round: 05-11 "listening" and "surprised" avatar poses (too small in den.png to tell).
Open and documented: Lucky and King Dice; the name "Inkwell". Both are recorded in docs/rights.md lines 243–245 as the owner's decision.

(5) TOO CLOSE TO SOMETHING OWNED
- Lucky / King Dice (Cuphead): moderate, unchanged. Tagline is gone and he is a street pitchman with no human body, but the cane, boater and wide grin remain (masthead.png, lucky-sheet.png "Sure thing"). Dropping the cane from the masthead and hero pose would cost nothing.
- Hoot shown with Felix: docs/rights.md line 244 says Hoot is "not to be shown with Felix", yet motion-lab-sheet.png puts them side by side in the walks and the take (2.7–14.4 s), and that film is on the public page. Fix the film or the note.
- "Felix the Cat" appears as a display heading on a sheet shown on the public page while the trademark is marked unverified in your own notes. The page wording is careful; the heading on the sheet is the exposed part.
- "Who's Who" as a book title, "Wet Paint", "A Sure Thing", "Bijou": low.
- Inkwell: low on looks; the name remains the owner's call.

(6) WHAT MUST NOT BE LOST
- The plain one-pip face with the wingtip on it (sure-thing-close.png). It is the best single image in the project.
- The ending: hat returned, nose tapped, shrug, iris.
- Hoot's new black-and-white design and the head that turns right round, used sparingly.
- The intertitle cards with the speaker's head.
- The hat's independent tumble in the rolls and the moon waking up.
- The masthead and the plain honesty of the page text.
- Inkwell's take (motion-strips.png row 2) and the Wet Paint self-portrait.

DISAGREEMENTS WITH THE OTHER REVIEWER AND WITH YOUR ANSWERS
- Astra's finding 1 asked for a view over the Professor's shoulder. I agree with the idea and disagree that it is "Done": 06-response says the pip is "in plain view", but frame 873 shows closed eyes and a full grin, the back of Hoot's head reads as a new creature, and the set changes.
- 06-response on finding 5 ("wind-up low, one drawing of the blow, follow-through"): my blow.png shows six identical frames and then a jump, with no visible breath. Not done as described.
- 06-response on finding 7 ("each has their own celebration, frustration"): true, but Hoot's two are faceless and Inkwell's has the straight arm. Different is not yet readable.
- Astra rated "Hoot's rear view exceptionally inventive". I agree on the model sheet; in the film's key shot it is the cause of the confusion.
- Astra scored face and interaction 3 on candidate 06; on 07 I give 4, because the listener now has some life and the close-up acting is clear.
- 05-response item 2 ("the 1 comes out of his nose" on the first landing): at frame 458 the numeral sits well above his hat; I do not see it come from the nose.

Fidelity and appeal both reach 4, so the verdict turns on material flaws: findings 1 and 2 sit on the film's winning beat, and I would not put that shot in front of the public as it is. The list to clear is short: 1, 2, 3, 4 and 5.

REVISE
