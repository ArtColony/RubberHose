# From a sentence to a character you can talk to

Most of the work is looking at pictures. Everything runs from the repository root.
Set up once with `scripts/bootstrap.sh`.

**1. Decide who.** One sentence: "Pip Pocket, a watch who is always early and proud of it." What gag does the
thing itself give you? His hands are on his face. Check that nobody owns someone like that.

**2. Draw.** Follow [rubberhose-character](../skills/rubberhose-character/SKILL.md). Make `cast/pip_pocket/model.ps`
from the skeleton there, with `pip_pocket.rest` and `pip_pocket.draw`, and a model sheet. Look, correct, repeat, at least five
times. Do not touch `lib/`.

**3. Tell the moods where his shoulders and face are.** In the rest pose:

```postscript
/shoulder [40 60 100]     % half-width, height above the hip, length of arm
/head [50 130 85]         % half-width, height of the ears, height of the chin, from the hip
```

Draw all fifteen moods in a row and correct any where a hand hides the face:

```postscript
rh.moods { pop /m exch def gsave ... pip_pocket.rest 1.1 m rh.mood pip_pocket.draw grestore } forall
```

**4. Test.** Load him in `tests/words.ps`, add him to `/Cast`, run `tests/run.sh`. It draws every channel at both
ends and every mood early and late.

**5. Let him act.** Follow [rubberhose-acting](../skills/rubberhose-acting/SKILL.md). Ten seconds is enough:
he arrives early, waits, and is delighted when someone comes.

**6. Describe him.** Copy `cast/lucky/character.json` to `cast/pip_pocket/character.json`. Write his biography, manner of
speech and lines. Read them aloud. Measure `figure` from your model sheet.

**7. Pack him.** `python3 scripts/package.py all build/packages` and open his folder.

**8. Talk to him.** `scripts/studio.sh`, then choose him under *Inkwell and friends*. The first run downloads about
580 MB of speech tools and models. Afterwards everything runs on your Mac; nothing you say leaves it.

**9. Have him judged.** Follow [rubberhose-review](../skills/rubberhose-review/SKILL.md).

Professor Hoot was made this way by an agent that had not seen the project before.
[What it could not find in the guide](authoring-gaps.md) has since been put in.
