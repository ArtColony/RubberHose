# Design

RubberHose is a drawing kit, not a renderer. PSCat draws, psanim keeps time and makes video,
and these files are PostScript that runs in either.

## Parts

| File | Gives you | Needs |
|---|---|---|
| `lib/stock.ps` | print stocks (silver, sepia, night, two-colour) and colour processes. Load first, or leave out | |
| `lib/paints.ps` | colours for the three originals, and a test wheel | ink |
| `lib/press.ps` | flat inks, overprinting and the stone's grain, for posters | ink, scene |
| `lib/shadow.ps` | jointed black card and coloured tissue, for silhouettes | ink, scene |
| `lib/ink.ps` | shapes from a few points, brushed outlines, fused strokes | |
| `lib/parts.ps` | poses, limbs, gloves, shoes, eyes, brows, mouths | ink |
| `lib/rig.ps` | a body with hanging limbs, and hands that hold things | parts |
| `lib/motion.ps` | acting from key poses, overlap, blinks, bounce | parts |
| `lib/acting.ps` | fifteen moods, a director for cues that interrupt each other, swinging arms | motion |
| `lib/speech.ps` | mouth shapes from timed cues | parts |
| `lib/scene.ps` | wash backgrounds, pencil, glow | ink, parts |
| `lib/brushes.ps` | ink, pencil, rough and hatching brushes in PaintKit's calling style | ink, scene |
| `lib/fx.ps` | dust, cracks, sweat, bursts, speed lines, music notes | ink, scene |
| `lib/letter.ps` | the Ballyhoo face and font functors | ink |
| `lib/bijou.ps` | the Bijou cinema face, and light bulbs for any rubber font | letter, brushes |
| `lib/film.ps` | vignette, grain, wear, gate, iris | ink, scene |
| `lib/score.ps` | music and effects as a list on the film's clock | |
| `cast/*/model.ps` | one character each: a rest pose and a draw word | ink, parts, rig |

Each file's opening comment is its reference. A character never needs another character.

## Decisions

**A pose is a dictionary and a character is a function of it.** Nothing remembers anything
between frames, so any frame can be drawn alone, on any core, and comes out the same.
Randomness is a hash of a seed (`rh.hash`), never `rand`.

**Channel names follow psavatar** (`smile brow lid gx gy tilt turn jaw roundness blink`), so one
performance can drive either library.

**Limbs are strokes, not skeletons.** A hose has a length, two ends and a side to bow to. There
are no joints because the originals had none.

**Our own ink, PaintKit's paint.** PaintKit's `pkribbon` strokes a path with a chosen pressure.
A cartoon outline needs three more things: weight that depends on which way the
edge faces the light, a closed line that runs dry where the brush was set down, and several
strokes merging into one outlined shape. So `rh.contour` and `rh.fuse` are ours. Everything
else goes the other way: `rhink`, `rhpencil`, `rhrough` and `rhhatch` take `<< options >>` and the current
path as PaintKit's presets do, and washes, foliage and dry brush in `gallery/brushes.ps` are
PaintKit's `pkwash`, `pkdab` and `pkdry`. `rh.wash` stays because a film redraws its set every
time the cache is cold, and it is cheap and needs no random stream.

**Colour is two things: the paint and the print.** A figure asks for its paints by name and brings a grey for each
(`/inkwell:bow .62 rh.paint`), so the black and white pictures are as they were and a production in colour is one dictionary,
`rh.paints`. Under the drawing, `rh.process` decides what the film could see: everything for `/threestrip`, and only a red record
and a green one for `/twostrip` and `/cinecolour`. Restraint is then a property of the process, not of the painter's memory: two-colour
work cannot contain a yellow by accident. A stock is the older idea and still there: it tints a scene made in greys.
All of these are matched by eye.

**Print and paper are not film.** `lib/press.ps` pulls flat inks one at a time and overprints them; `lib/shadow.ps` cuts jointed
figures out of black card and lays them over tissue. Neither has an outline, so neither uses `rh.cel`.

**Film damage is optional and last.** `/filmprint false` gives the clean cels, which are what to
judge a drawing by. Nothing shakes the picture.

**Moods are functions of time over a rest pose.** `rh.mood` takes how long the mood has lasted. `rh.direct`
folds a cue list from the start, each cue blending from wherever the one before had got to, so an
interruption cannot jump and any frame can still be drawn alone. A mood places hands by the figure's own
`/shoulder` and `/head`, which is why one set of moods fits a bottle, a die and an owl.

**Live talk belongs to psavatar.** It already listens, speaks and times mouths. `adapters/psavatar` reads its
fourteen face numbers and picks the matching mood for the whole body. psavatar is fetched at a pinned
revision by `scripts/studio.sh`; none of its code is here.

**GamingDen is used, not imitated.** Its characters come in psavatar's format, so the same adapter serves.
`scripts/den.py` fetches it at a pinned revision, adds our two and films its own room, board, rules and
actors. The table talk is in `cast/<id>/gamingden.ps`.

**A new character needs no change to the library.** Professor Hoot was built by an agent that had only
the guide in `skills/rubberhose-character/`. What it could not find there is in `docs/authoring-gaps.md`.

**The score is PostScript; the band is Python.** Notes and effects sit in `score/` on the same
clock as the picture. psanim's built-in voices are effects, not instruments, so
`scripts/band.py` synthesises the parts with numpy. The only recordings are five spoken lines in
`fixtures/speech/`, made with the Flite synthesiser.

## Engines

pscat 0.8.0 and psanim 0.4.0, pinned by checksum in `scripts/bootstrap.sh`. Films need FFmpeg;
sound needs Python 3 with numpy. Costs are in [performance.md](performance.md).

## Tests

`tests/run.sh`, under fifteen seconds. The words tried in `tests/words.ps`, nearly all the public ones, leave the stacks, the page and
the graphics state as they found them. Every number in every character's rest pose draws at −1, 0 and 1. The same still and the same frame
come out byte for byte the same twice. Every mood draws on every figure, and an interrupted hand does
not jump. Every gallery page and every example in the guides runs. Every package draws from its own folder. psanim's own check passes on each film. The band is in
tune and on time. `scripts/stills.sh` makes fixed pictures to compare before and after a change
that should alter nothing.

These catch breakage. They cannot tell a good drawing from a bad one, which is what the
reviews are for (`reviews/rubric.md`).

## Risks

| Risk | What we do |
|---|---|
| Characters with a claimed or disputed name | Only versions with dated evidence, listed in `docs/rights.md`; non-affiliation line; US clearance only |
| "Inkwell" recalls *Out of the Inkwell* and Cuphead | Raised with the owner. The name is in the model's comments, the sheet, the title card and the README |
| All the cast looks alike | Different body type, stance and tempo each; a black-silhouette check in the authoring guide |
| Clean vector look | Weighted, dry-ended, slightly wandering contours; painted sets; flat greys |
| Nobody on the build side can hear the sound | Tuning, timing and level are measured. Whether it is any good needs human ears |
| psavatar has no licence file | We use its channel names and copy none of its code |
