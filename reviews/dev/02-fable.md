# Development review 02: Fable

Verbatim, on candidate 02. Lead's replies: [02-response.md](02-response.md).

---

RubberHose candidate 02: second development review

Reviewer model ID: claude-fable-5-2

## Verdict: REVISE

The gag now reads without explanation and most of round 1 is fixed, but historical fidelity is still a 3. The character line and finish still read as clean modern pastiche, and one hard pose pop remains at the ending. It is one focused pass from a release candidate.

**How I viewed it.** I opened six of the seven stills and extracted eight contact sheets across 6.8–19.2 s, then formed provisional scores before reading 01-response.md. After reading it I opened take-film.png and pulled consecutive-frame strips to test specific claims. No score moved because of the response; one of my own round-1 claims was withdrawn after rechecking the pictures. Frame numbers are n/24. Scratch files are only in /private/tmp/claude-501/s/418363400076/scratchpad/fable-frames-02/; the repository was not touched.

## Scores

| Criterion | Round 1 | Round 2 | Evidence |
|---|---|---|---|
| Historical fidelity | 3 | 3 | Closer, not there. The set now has wandering wash edges, a brick patch, hard cast shadows and chimney smoke that moves. Holds bounce. The character ink is still smooth vector, the beret has a soft gloss streak, the cravat stripes are mechanical, and the ending pops. Against the reference board, take-clean.png reads as good modern pastiche, not a 1930 frame. |
| Aesthetic appeal | 3 | 4 (low) | wet-paint.png, the title card (frame 45) and the mock frame (take-clean.png) are worth looking at. The value plan is clear and the window-light patch on the floor helps. |
| Character identity | 3 | 4 (low) | The striped drooping cravat removes most of the Bendy echo, and the silhouette is unchanged and strong. The name question is still open and the turnaround is still weak. |
| Motion and acting | 2 | 3 | There is now a "sees it" beat (frames 284–293), a stretch drawing (303), pedalling legs in the air (305–320), a palette that falls and stays, and bouncing holds (255–266 and 440–451 on consecutive frames). A full pose pop remains at 394→395, with smaller snaps at 294→295 and 320→321. |
| Face and interaction | 3 | 4 | The mock is big and breaks the frame (frames 175–195 and 249–320, hands on a waggle cycle). There is a near-miss check (199–239), a catch, and he feels the moustache before accepting it (398–414). |
| Brushes, fonts, finish | 3 | 4 (low) | Ballyhoo now has stroke contrast, a heavier foot and an uneven line. The title card has a border, margins, readable credits and a vignette. The film treatment is still restrained (take-film.png). |
| Reuse and implementation | not judged | not judged | |
| Delivery and provenance | not judged | not judged | |

## Status of the ten round-1 findings

1. **Grin reads as a moustache: resolved.** The hero still's face and the sheet's EE mouth are clean at native size. In the film the grin at frames 95–166 is clean and the moustache first appears during the paint-on (about 15 s). A thin lid line still runs through the nose on the open grin at 6.5–7 s; it does not read as a moustache at film size.

2. **Mock does not read, he never sees it: resolved.** Both hands waggle at the ears with the tongue out, breaking the canvas edge. It snaps back when he checks (8.3–9.7 s). The second time he turns (frame 284), holds, and takes.

3. **Pops and vanishing props: partly resolved.**
   - Fixed: stretch drawing at 303; the palette arcs down (frames 316–326) and stays on the floor; the brush is caught, used and tucked in the laurel to the end.
   - Not fixed: at 394→395 (16.4 s) Inkwell goes from splayed arms to fist-on-hip with the other arm akimbo in one frame, and the portrait's arm goes from raised to parked in the same frame. The claimed crouch into the last pose comes later (about frame 422), not at this change.
   - Smaller: 294→295 goes from standing to deep squash in one frame; 320→321 goes from hanging to landed with no falling drawing.

4. **Lifeless holds: resolved.** Consecutive frames show a body bob in the grounded holds, and he leans and shifts while being painted (frames 336–384). The still "sees it" hold works as a deliberate pause.

5. **Portrait's arm: resolved.** It leaves from the painted shoulder, snakes in an S below his raised arm, and the two black hoses no longer merge (frames 354–384). The brush tip is at his lip and pulls back for a reveal at 390–394. The glove still covers part of the moustache while it forms; acceptable.

6. **Modern vector finish: partly resolved.**
   - Backgrounds are much better: no blurred shadows, no ruled edges.
   - Characters are still the weak point. Contours are smooth with little taper, the beret keeps a soft gloss streak, and the cloud keeps a soft inner bloom.
   - The board's rule 3 (flat characters, no highlights) is broken by the beret gloss and shoe shading. The white shine ticks on the black glass read as ink and can stay.

7. **Resemblance and name: partly resolved.** The cravat is a real differentiator. The name is unchanged and is the owner's call; my caution stands, from memory, not legal advice.

8. **Turnaround and mouths: partly resolved.** M B P and F V are now real shapes. The three-quarter views differ in label and eye placement, but at sheet scale the feet and body still read as one drawing nudged, and there is no profile. I could not confirm from the 01 sheet whether the feet were already mirrored, so I soften that round-1 detail; the views still do not read as a turn.

9. **Lettering and title card: mostly resolved.** The card is good. The italic serif line "Functors stack, on any outline font" is still on ballyhoo.png and is out of era; if it must stay as a demonstration, label it as a non-period sample.

10. **Tangents and clutter: mostly resolved.** The wall ticks and grey sliver are gone and the skyline is quieter. I withdraw the "camera jolt" claim: on rechecking 01 frames 332–337 the background does not move; it was the pose pop. Still open: in wet-paint.png the brush tip lands on the portrait's left contour at the label edge.

## New problems introduced

- **Straight arm in the hero still.** In wet-paint.png his painting arm is now a ruler-straight diagonal bar. The board's rule 2 asks for one smooth curve; the round-1 arm had a better bend.
- **Mechanical cravat stripes.** They are perfectly parallel and evenly spaced, and at film size they turn into grey buzz (frames 255–266). Use five or six broad hand-drawn stripes of uneven width.
- **Canvas crowds the right edge.** The enlarged canvas puts the portrait's right hand close to the gate through the whole mock, and at about frame 249 the hand is clipped by the frame edge for a frame. Move the easel left about 4% or shrink the waggle on that side.
- **Expression swap at 154→155.** His face goes from glee to a half-lidded grin in one frame. Add one in-between or a blink.
- **Mode mixing (minor).** The piece sits in the board's Mode C (Fleischer 1930): wash background, cast shadows, big cuffed gloves, contour about 0.8–1.0% of frame height. Pie-cut pupils belong to Modes D and E on the board. I would not change them; it is worth knowing.

## Content check (board section 4)

Pass. Inkwell is plainly an object: the face is a white paper label on a bottle, not a dark face with a pale mouth area. The mock is a thumb-at-ears raspberry. I saw no caricature, leering or other listed content.

## Ranked fixes from here

1. **Fix the ending pop at 394→395.** Give Inkwell three or four drawings: a small recoil, the hand travelling to his lip, a settle. Give the portrait's arm two or three drawings to withdraw. This is the only material motion flaw left.
2. **Hand-ink the character line.** Add slight pressure taper at stroke ends, small wobble, and joins that do not close perfectly, varying between drawings. Remove the soft gloss streak on the beret (use a hard white tick or nothing) and the cloud's inner bloom. This is the largest remaining gain in fidelity.
3. **Redraw the cravat stripes** broad, few and uneven.
4. **Put the fast actions on ones.** The board found 65–90% of screen time changing every frame. The take rise, brush tumble, palette fall and arm snake are the places for it. Add one easing drawing into the squash (294→295) and one falling drawing before the landing (320→321).
5. **Restore a curve to the hero-still arm** and move the brush tip onto open canvas.
6. **Give the easel breathing room** on the right.
7. **Draw a real turnaround:** a profile, plus three-quarter views where the feet, far arm and label visibly turn.
8. **Add one more living background element**, per the board's Mode C note. The chimney smoke already moves; a blinking moon or a swaying hanging canvas would do it.
9. **Remove or relabel the italic serif line** on the Ballyhoo specimen.

## Keep as is

- The mock pose and its waggle cycle.
- The near-miss check, then the catch.
- The brush being caught and tucked in the laurel.
- The palette left on the floor.
- The paint-on staging with his arm thrown up.
- The moustache-touch beat before the akimbo pose.
- The title card.
- The wash set with its light patch.
- The film treatment at its current strength.
