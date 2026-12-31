# Same family, round 1: Fable, candidate 08 (51fae9f)

Model: claude-fable-5-2, a fresh session, read-only. Verdict: **REVISE**. Verbatim.

FORMAL ROUND 1 — SAME FAMILY
Model: claude-fable-5-2

Candidate 08, commit 51fae9f. Read-only: nothing in the repository was changed. My crops and frame strips are in /private/tmp/claude-501/s/418363400076/scratchpad/fr1/.

**Verdict: REVISE.** Historical fidelity and aesthetic appeal both reach 4, but two material flaws are unresolved: single-frame pose pops at story beats in A Sure Thing, and timing that contradicts the project's own reference board. Both are small, bounded fixes.

## How this was done

- I read `reviews/packet.md`, `reviews/rubric.md` and `reviews/reference-board.md`.
- I looked at all 23 pictures in `reviews/candidates/08`, the two gallery captures in slices, and three model sheets at native size.
- I pulled true consecutive frames from `build/sure-thing.mp4`, and sampled `wet-paint`, `motion-lab`, `type-reel`, `den` and `gallery/studio.mp4`.
- I ran a frame-difference pass over the four period films to measure cadence and holds.
- The story summary, scores, findings and verdict in sections 1–5 were written and fixed before I opened `reviews/dev/*` or `docs/rights.md`. They are reproduced unchanged, except that the Delivery score, which I had left open, is filled in and marked as such. Section 6 was written afterwards.
- Disclosure: before writing the story summary I had already seen the one-line gallery caption for A Sure Thing in `gallery-1366.png`. Everything else in the summary comes from the sheet and frames.

## 1. What happens in A Sure Thing (from the sheet)

1. Title card: "Lucky and Professor Hoot in A Sure Thing". Iris opens on a night street corner with a lamp, a soap box with a stack of coins, and a Wet Paint poster.
2. Lucky, a die in a boater with a cane, hails the street. Hoot shuffles in from the right reading "Who's Who", which he then holds upside down.
3. Card: "Call the side that faces you!" Hoot thinks with a finger to his beak. Card: "One."
4. Lucky rubs his hands, crouches, and throws himself as a die. He lands and a big "1" pops over him. He rolls twice more and gets "1" each time, growing rattled.
5. He winds up for an enormous roll that ricochets off the edges of the frame, and lands with his six-side to us and his hands up. Card: "Six! Six! I win!"
6. Hoot walks round him. In the reverse angle over Hoot's shoulder, the side facing Hoot is Lucky's face, and the face is the one-spot: the pip is his nose.
7. Hoot spins him round by the corner, points at the nose, and "1" appears. Card: "One."
8. Lucky sags. Hoot collects the coins in Lucky's own hat and leaves. Card: "Best of three?" Lucky rolls alone and gets "1" again.
9. A very long wing reaches back in from off-screen, returns the hat and taps the nose; the face blanks to a single pip. Lucky shrugs at us. Iris out, "The End".

Two beats did not read from the sheet alone:
- **Hat as tray (about 43–45 s):** that the coins leave on Lucky's hat only became clear in consecutive frames.
- **Small "1" disc (about 44.5–45.5 s):** I cannot tell what Lucky holds up; a last coin is my guess.

## 2. Scores

| Criterion | Score | Evidence |
|---|---|---|
| Historical fidelity | 4 (low) | Drawing, posing, values and lettering carry it without the filter: the clean cel in `film-lab.png` (top left) already reads as 1930–31. The line tapers and wobbles at native size (`lucky-sheet`, `hoot-sheet` 1:1 crops). The street has full grey wash, hard black shadow bars, 4:3 framing and in-picture signs (`sure-thing-wide.png`). Against: timing. Every film is on strict twos with no ones at all, and the hero film has single-frame pose pops. The board's pastiche faults 1 and 2 are both present and advertised on the home page. |
| Aesthetic appeal | 4 | `sure-thing-close.png`, `sure-thing-reverse.png`, `wet-paint.png` and `masthead.png` are worth looking at with no excuse: clear value plan, strong silhouettes, confident line. Pulled down by the crowded SO LONG finale, the blank test-chart stage in Motion Lab, and a hole in the gallery layout. |
| Character identity | 3 | Hoot is original and unmistakable in silhouette (ear tufts, spectacles on the head, feather hands, no gloves). Lucky and Inkwell each carry an echo; see findings 5 and 6. |
| Motion and acting | 3 | Real anticipation, squash, overlap and planted contact: the take (Motion Lab frames 262–292: sink, shoot up, hat lag, shiver), the reach, the lamp-post contact, the roll crouch (Sure Thing 414–419), the spin (902–924). Feet plant in the walk parade (Motion Lab 130–156). But there are three confirmed pops in A Sure Thing, and Hoot's entrance reads as a glide. |
| Face and interaction | 4 | Fifteen moods read without labels (`moods.png`). Mouth shapes are distinct on all three sheets. Hoot's thinking close-up, the reverse angle and Lucky's slump while Hoot pockets the coins are real two-hander acting. |
| Brushes, fonts, finish | 4 | Ballyhoo is a convincing hand-lettered title face. Washes are quiet and behind the figures. Film wear is restrained (a few scratches, vignette, gate) and does not hide the drawing. Bijou is thinner and closer to stock Art Deco. The "two-colour" print is honestly labelled an approximation. |
| Reuse and implementation | 4 (limited) | The same three rigs appear in six films, the sheets, the masthead and the den. One mood word drives three different bodies. The type effects compose. Not verified by me: determinism and documentation. I could not run anything; I only saw `det1.png`/`det2.png` and `detf1.png`/`detf2.png` with identical byte sizes. |
| Delivery and provenance | 4 (limited; filled in after reading the rights table) | The gallery gives download, score, PostScript and rights links for every item, and a clear Felix/Bimbo notice. `docs/rights.md` records sources, music, what was not verified, and a comparison table for the originals. I ran no commands. The trademark searches listed there as "before release" are still undone by the document's own account. |

## 3. Findings, ranked

**1. MATERIAL — single-frame pose pops at story beats in A Sure Thing.**
- **Where:**
  - Frames 155→156 (6.5 s): Lucky snaps from front view to three-quarter view, body size and arm pose changing at once.
  - Frames 1063→1064 (44.3 s): after about a second of dead hold, slumped Lucky is upright and waving in the next frame.
  - Frames 1263→1264 and 1265→1266 (52.6 s): the stretched wing vanishes in one frame, then the blank pip-face becomes a full face with arms spread in one frame.
- **Why:** the rubric's motion line names popping. The last one is the film's closing gag, and Motion Lab shows the library can do this properly.
- **Correction:** give each change an anticipation and at least two in-between drawings or a smear, about 4–6 frames. Retract the wing over 6–8 frames with the hand trailing. Bring the face back through a blink or squash.

**2. MATERIAL (cheap to resolve either way) — the timing contradicts the project's own reference board.**
- **Where:** all four films. My frame-difference pass found every change lands on a two-frame grid. Sure Thing and Motion Lab change on 48% of frames, with 0-frame gaps only at cuts and fades. The gallery says "Drawn on twos". The board says 65–90% of screen time changed on every frame and "'Everything on twos' is wrong for these films."
- **Why:** timing is one of the five things the fidelity line is judged on. The board calls its own numbers rough, so this is a must-resolve, not a must-redraw.
- **Correction:** put fast actions on ones (rolls, the spin, the take's shoot-up, walk-ins) and keep twos for held acting. Or re-measure and amend the board, and say why twos was chosen.

**3. Polish, near material — Hoot's entrance reads as a slide.**
- **Where:** A Sure Thing frames 126–172.
- **Why:** the body advances a steady few pixels every drawing while the claws stay in an overlapping cluster. No single foot is visibly planted while the other passes. It may be technically planted, but it does not read so at viewing size.
- **Correction:** widen the stride so the feet separate by a foot-length, lift the passing foot clear, and dip the body on each contact.

**4. Polish — line boil on a prop.**
- **Where:** A Sure Thing 406→408: the soap box outline re-inks along with the figures.
- **Why:** on a held cel or background a prop would not boil. Figure boil is fine and holds are real (the "Call the side" card changes only at the mouth).
- **Correction:** exclude static props from the wobble seed.

**5. Owner's matter, my opinion — Lucky and King Dice.**
- Shared: a die, a gambler's patter, a toothy grin, the 1930 manner.
- Different: Lucky is a whole die with limbs, a boater and cane, no suit, no moustache, no purple, and his gag (the face is the one-spot) is his own.
- In silhouette I would not confuse them. In a thumbnail beside Cuphead art a viewer will make the association.
- I think he is defensible as drawn. I would avoid a villain turn, a suit, or casino staging.

**6. Opinion, not parked with the owner — Inkwell's design.**
- An ink-black body with a white face panel, pie eyes, white gloves and a bow tie sits near Bendy (from memory; I could not check). The profile view (`inkwell-sheet.png`, "Profile") reads as a generic 1930 black-headed mascot.
- The beret, quill, bottle neck and stopper pull him away, and the silhouette is a bottle.
- **Correction:** if a change is wanted, the bow tie is the cheapest thing to drop or swap for a smock collar. The front view is distinct enough.
- The name "Inkwell" also evokes Out of the Inkwell and Inkwell Isle; that part is the owner's.

**7. Polish — pie-cut eyes on everyone, gloves on most.**
- **Where:** all three originals and the walking letters have pie-cut eyes. Lucky, Inkwell, the letters and Bimbo wear gloves. The home page lists "pie-cut eyes, gloves" as the style.
- **Why:** these are faults 1 and 2 on the board's pastiche list. For a 1930–31 target both are period-correct, and Hoot's bare feather hands and Felix's solid pupils already break the pattern.
- **Correction:** give one original solid pupils (Hoot is the natural choice) and reword the home-page line.

**8. Polish — SO LONG finale.**
- **Where:** type reel frames 560–700.
- **Why:** the letters overlap each other (O into N, N into G), the S's hand is cut by the left edge, and the final hold is a clump.
- **Correction:** widen the tracking or scale to about 85%, and stagger the entrances so each letter lands clear.

**9. Polish — gallery page.**
- **Where:** `gallery-1366.png`.
- **Why:** the A Sure Thing caption sits at the foot of an otherwise empty right column beside the hero video. The Lucky and Hoot audio players show 0:00 / 0:00, which may only be un-preloaded audio, but check that the files are linked. The Den film is full modern colour, which jars under this masthead even under "Elsewhere".
- **Correction:** top-align the caption or put it under the video; verify the audio sources on a cold load.

**10. Polish — small items.**
- Felix "as he looked in 1928" has splayed five-finger hands in two poses; the board records mittens. A stray white sliver shows at his foot in `classics.png`.
- Soft grey modelling on Lucky's side faces and soft cast shadows in the Wet Paint attic bend rules 3 and 5. They are mild; I would leave them.
- The retrieving wing at 51–52 s is a flat scalloped band and the least attractive drawing in the film.

**Material (would block approval):** findings 1 and 2. **Polish:** 3, 4 and 7–10. **Owner or opinion:** 5 and 6.

## 4. Content check (board section 4)

I looked at every cast member for this, Inkwell's profile and Bimbo in particular. I saw:
- no racial or ethnic caricature;
- no dialect lettering;
- no noose, leering or body-size jokes.

All figures are plainly objects or animals. Inkwell's face is a white label on a bottle, and Bimbo is the 1930 dog. Nothing to flag.

## 5. Not judged

- Sound, music, lip-sync against audio, and the synthetic voices in the Den film.
- Running `bootstrap.sh`, `render.sh` or the tests.
- Byte-level determinism.
- The Bendy comparison is from memory.
- Any legal question.

## 6. After reading `reviews/dev/*` and the rights table

I read 05-fable, 06-astra and 07-fable with their responses in full, and section 7 of `docs/rights.md`. I did not read development reviews 01–03 or their responses. The verdict and every score above are unchanged by that reading; the only addition is the Delivery score, as marked.

**Earlier findings I can confirm settled in candidate 08:**
- **07-1, the reverse shot:** it keeps the wall, lamp, poster and soap box, shows Hoot from behind in profile with the book, and holds Lucky as a plain one-pip die (`sure-thing-reverse.png`).
- **07-2, the turn-round:** it now has a sinking wind-up (frames 896–902), a smear and air lines (904–910). I count it settled.
- **07-12, the Wet Paint flinch:** it is spread over several drawings (`wet-paint-flinch.png`).
- **Hoot and Felix:** they no longer share a shot. The walk parade has no Hoot and the take has no Felix.
- **The Den:** it has its own "Elsewhere" section.

**Still open:**
- **The first "1":** it still floats above the hat at the first landing (about 19 s). The makers say so themselves. I read it correctly from the sheet, so I rank it polish.
- **Gallery audio players at 0:00 / 0:00:** 07-response says this "was not looked into". It is still unexamined; see my finding 9.
- **Gallery hole:** the one 07 reported was fixed, but a new one sits beside the hero video.
- **Lucky and King Dice, and Inkwell's name:** with the owner, as recorded.

**Where I differ from earlier reviews:**
- **Pops and cadence:** no earlier review reported the pops at 155→156, 1063→1064 or 1263→1266, or the strict-twos conflict with the reference board. Earlier rounds judged mostly from sheets sampled every 13 frames, where these cannot be seen. They are new in this round, not regressions that I can show.
- **Inkwell:** Astra and Fable-07 both rated his resemblance risk low, and the rights table compares him only with Out of the Inkwell and Cuphead's object heads. I think the Bendy association deserves a line in that table. It is opinion, from memory.
- **Character identity:** Fable-07 and Astra gave 4; I give 3 because two of three originals carry an echo that is not yet cleared. If the owner accepts Lucky and Inkwell as they stand, this is a 4.
- **Intertitles:** 05-fable counted silent-style intertitles in a 1930 look as a fidelity cost. I agree it is a small cost, and the makers' reason (nobody speaks aloud) is fair. I do not rank it.
- **Stale claim:** 05-response says the reverse angle "is gone"; it came back in 07 and is in 08. The current file is right; the old response is simply out of date.

**To reach APPROVE from here:** clear finding 1 (three pops) and resolve finding 2 one way or the other. Finding 3 is worth doing in the same pass.

REVISE
