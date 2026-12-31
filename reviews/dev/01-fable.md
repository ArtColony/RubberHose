# Development review 01, Fable

Candidate: `reviews/candidates/01`, commit 9028c79. Reviewer: a fresh `claude-fable-5-2` session (as it reported).
Not a formal round. The lead's responses are in [01-response.md](01-response.md).

RubberHose candidate 01: first independent art review (development review)

Reviewer model ID: claude-fable-5-2

## Verdict: REVISE

The character design and hero still are close to release quality, but the film does not yet deliver its gag and the finish still reads as modern vector work. No reference board was available; period judgements are from memory.

All seven stills were opened. From wet-paint.mp4 I extracted contact sheets and native crops at 3.3–6.2 s, 7.75–10.3 s, every frame of 10.4–10.8 s and 13.75–14.1 s, and the portrait-arm passage at 11.2–14.0 s. Frame numbers are n/24. 

## Scores

| Criterion | Score | Evidence |
|---|---|---|
| Historical fidelity | 3 | Right vocabulary: pie-cut eyes, hose limbs, three-dart gloves, hat-pop take, iris in and out, a picture that comes alive. Judged on take-clean.png, the finish is modern: soft gradients, blurred contact shadows, uniform strokes, ruled set. Holds are frozen where a 1930 short would keep bouncing. |
| Aesthetic appeal | 3 | wet-paint.png is nearly a 4: clear line of action, good value separation, appealing face. The film sits below it, and the title card and background are plain. |
| Character identity | 3 | Bottle, beret and quill make a strong, recognisable silhouette, and the jug-handle akimbo pose is a signature. Marked down for the resemblance and name risk, the moustache inconsistency and a turnaround that does not turn. |
| Motion and acting | 2 | Good anticipation squash and feather drag, but one-frame pose pops, dead holds, vanishing props and no "sees it" beat before the take. |
| Face and interaction | 3 | Moods on the sheet read at a glance, and the portrait catching the brush is real interaction. The portrait's mockery is too small and too subtle to motivate the take. |
| Brushes, fonts, finish | 3 | The film treatment is restrained and helps (about a 4 alone). Ballyhoo reads as a modern casual font and the title card is bare (about a 2–3). |
| Reuse and implementation | not judged | |
| Delivery and provenance | not judged | |

## Ranked findings

**1. The payoff is spent before it happens: Inkwell already has a moustache.**
- **Where:** wet-paint.png; film frames 80, 100 and 150 (3.3–6.2 s); "Joy" and "EE" on inkwell-sheet.png.
- **What:** his grin carries handlebar curls under the nose, identical to the portrait's. They vanish with the neutral mouth (frame 222, 9.25 s) and return after the paint-on (frame 343).
- **Why it matters:** the gag ends on a moustache being painted on him, so the ending shows nothing new and the moustache flickers with expression.
- **Fix:** remove the curls from the smile and EE mouths (plain smile line, cheek ticks at most). Make the moustache a separate overlay that is off until 12.5 s and then stays on every mouth shape. Re-render the hero still clean-lipped.

**2. The mock does not read, and he never sees it.**
- **Where:** 5.6–10.4 s.
- **What:** the portrait changes face three times (glee about 5.75 s, eyes up 7.75 s, open laugh from frame 236, 9.83 s). The face is about 70 px wide and each change is an instant swap while the eye is on Inkwell. He faces the audience, frozen, through 9.67–10.33 s, then squashes with eyes closed and takes without turning to the canvas.
- **Why it matters:** a cold viewer sees him jump for no clear reason; the gag needs explaining.
- **Fix:**
  - Make the mock a silhouette change that breaks the picture frame: tongue out with thumb to nose and waggling fingers, on a 2-drawing cycle for at least 16 frames while his back is turned.
  - Have it snap back to the noble pose when he looks, once, as a near-miss.
  - Then let him catch it: head turn, 6–8 frame "sees it" hold with pupils locked on the canvas, then the squash and take.
  - Trim the vague 6.4–9.7 s stretch to pay for this.
  - Enlarge the canvas by about 25%, or push in.

**3. Pops and vanishing props.**
- **Frame 255→256 (10.67 s):** squash to full airborne take in one frame, and the palette disappears for the rest of the film.
- **Frame 333→334 (13.9 s):** his arms, the portrait's pose and the portrait's arm all change in one frame, and the brush vanishes. A second pop to akimbo follows at 335→336.
- **Frame 236:** the portrait's face swaps instantly.
- **Fix:**
  - Add one stretch drawing on the way up.
  - Throw the palette on an arc and let it clatter down, or keep it in his hand.
  - Give the portrait two or three drawings to withdraw and tuck the brush behind its bow or ear, so it stays visible in the final pose.
  - Give Inkwell an anticipation and a settle into akimbo: 2 down, 3 up, 2-frame overshoot.

**4. Lifeless holds.**
- **Where:** air hang at frames 256–273 (0.75 s); paint-on at frames 286–333 (2 s); front hold at 232–248.
- **What:** in the air hang his body is one drawing while only the brush spins. During the paint-on he holds one splayed pose with only the eyes changing. In the front hold only the grain moves.
- **Why it matters:** from memory, in 1928–32 shorts nothing stands still; characters bob on the beat. These read as stopped vector cels.
- **Fix:**
  - Air hang: rise 4 frames, hang 6–8 on a 2-drawing stagger with the legs pedalling, fall 3, and keep the landing squash at 11.5 s.
  - Paint-on: have him lean back from the brush on a slow squash, knees knocking, feather quivering, free hand flapping.
  - Add a default 8- or 12-frame knee bounce to every idle.

**5. The portrait's arm is a ruler-straight bar tangled with his own arm.**
- **Where:** 11.9–13.9 s; clearest at frames 295–325.
- **What:** the arm is a constant-width straight line from canvas to face. It lies along and over his outstretched black arm, and the glove and brush cover his mouth, so it can read as his own hand and the strokes are hidden. At frames 274 and 331–333 the arm is a hoop hanging below the canvas onto the easel ledge.
- **Fix:**
  - Give the arm an S-curve with sag and a little stretch and wobble.
  - Bring it in above his arm, or have his near arm recoil up and back to leave clear grey between the two hoses.
  - Paint with the brush tip only and the glove clear of the face: two flourishes (left curl, right curl), then pull back 6 frames to reveal.
  - Have the arm leave from inside the painted figure's shoulder and cross the white canvas margin, not loop under the frame.

**6. Finish reads as modern vector.**
- **Where:** take-clean.png and wet-paint.png, native crops.
- **What:** contact shadows are blurred ellipses; the wall, floor and shoes carry smooth gradients; the clouds have a soft bevel. The window, floorboards and easel are ruled dead straight. Character strokes are perfectly smooth and even in weight, with no taper or wobble. The nearest look is Cuphead-era pastiche, not 1930 cels.
- **Fix:**
  - Backgrounds: flat or lightly mottled grey washes with visible brush texture, hand-wobbled ink lines, a few hatch and wood-grain strokes; no bevels.
  - Contact shadows: hard-edged flat dark ellipses, or none.
  - Character line: slight pressure taper at stroke ends and a small per-drawing jitter, so held lines boil faintly on twos.
  - Keep the hard-edged highlight shapes on the bottle and beret, but drop the gradient inside them.

**7. Resemblance and name risk (from memory; I am not sure of legal status).**
- **What:** a black body, white face panel, pie-cut eyes, white bow tie, white gloves and an ink theme together echo Bendy (Bendy and the Ink Machine). The name sits next to Cuphead's "Inkwell Isle" and Fleischer's "Out of the Inkwell" / Inkwell Studios.
- **Assessment:** the bottle shape, cork, scalloped label, beret, quill and grey shoes are real differentiators, so I do not call it a copy. The bow-plus-ink-plus-name combination is still worth a deliberate clearance decision.
- **Suggested:** change the white bow to something of his own (a floppy artist's cravat, or a string-tied neck tag) and consider a more distinctive name.
- **No resemblance found to:** Mickey, Felix, Bimbo, Koko or Oswald beyond shared period vocabulary.

**8. The turnaround does not turn; the mouth chart is thin.**
- **Where:** inkwell-sheet.png.
- **What:** "three-quarter left" and "three-quarter right" are the same drawing with the label nudged; the feet point the same way in both and the eyes are not foreshortened. Rest and M B P are nearly identical, F V is just a smile, and the mouths are small for the face.
- **Fix:** slide the label around the bottle's curve, narrow the far eye, mirror the feet, let the far arm tuck behind, and add a true profile. Press the lips for M B P (thicker line, slight pucker), show the top-teeth bar on the lower lip for F V, and enlarge AH and EE by about 20%.

**9. Lettering and title card.**
- **Where:** ballyhoo.png; film 0–2.5 s.
- **What:**
  - Ballyhoo is a monoline, round-capped casual face. At alphabet size it reads as a 1990s digital casual in the Comic Sans or Chalkboard family, not brushed show-card lettering. The inflated block version in the title is the most period-like.
  - The italic serif line on the specimen is out of era.
  - "WET PAINT" runs to both gate edges.
  - "Inkwell / in / A RubberHose Picture" is too small to read at 960 px.
  - The card is a bare gradient.
- **Fix:**
  - Give the face thick-and-thin brush stress, heavier bottoms, small flared terminals and an uneven baseline built into the glyphs.
  - On the card, leave about 8% margin, triple the credit size, add a hand-drawn border and a small Inkwell vignette, and replace the gradient with a flat or mottled card.
  - Keep the letters dropping in.

**10. Tangents and clutter (minor).**
- **wet-paint.png:** the brush tip ends on the portrait's eye and cheek contour; the brush hand sits on the skyline and sill lines; the quill crosses a mullion with its tip near the window top.
- **All frames:** unexplained curved tick marks on the left wall read as stray speed lines.
- **take-clean.png:** the beret is cut by the top frame edge, and a grey sliver on the bottle's left side reads as an error.
- **13.9–14.0 s:** a camera jolt with no impact to motivate it.
- **Fix:** lower or simplify the skyline behind the hand, move the brush tip onto open canvas, keep the beret in frame, and remove the wall ticks and the jolt.

## What works; do not change

- The silhouette of bottle, cork, beret and quill, and the scalloped label as his face (inkwell-sheet.png, front view).
- The jug-handle akimbo pose (frames 336 onward).
- The hero pose in wet-paint.png: stride, lean, palette arm back.
- The take design: eyes overflowing the label onto the black glass, cork and beret popping, radiating ticks (take-clean.png).
- The brush tumbling out of his hand and the portrait catching it (frames 257–276). This is the best idea in the film.
- The anticipation squash (frames 249–255), the landing squash (frame 276), the feather's drag and overlap (4.1–5.1 s), and the glee blink.
- The glove set, especially "hold" and "splay".
- The value plan: black character with white accents on a mid-grey set.
- The film treatment at its current strength (take-film.png). Do not add more.
- The iris transitions and the bouncing title letters.

## Explicit checks

| Check | Result |
|---|---|
| Generic modern vector look | Yes, in the finish (finding 6). The design itself is not generic. |
| Resemblance to protected characters | Moderate Bendy echo plus name crowding; flagged, not blocking (finding 7). |
| Tangents and clutter | Minor (finding 10); major in the arm passage (finding 5). |
| Weak silhouettes | Strong, except the paint-on passage. |
| Lifeless holds | Yes (finding 4). |
| Timing problems | The middle is slack, the payoff rushed, and there are pops (findings 2 and 3). |
| Lettering that does not suit the era | Partly (finding 9). |
| Gag reads without explanation | Not yet (findings 1 and 2). |
