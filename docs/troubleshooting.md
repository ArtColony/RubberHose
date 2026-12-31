# When it goes wrong

| What you see | Why | What to do |
|---|---|---|
| `undefined name rh.something` | The file that defines it was not loaded, or came later. Each file's header lists what it needs | Load `lib/ink.ps`, `lib/parts.ps`, `lib/rig.ps` first, then the rest |
| `cannot open lib/ink.ps` | Paths are relative to where you stand | Run from the project root |
| Different lines, or a missing word, on another machine | Another version of the engine is on the path | Use `.tools/bin/pscat` and `.tools/bin/psanim`, which `scripts/bootstrap.sh` pins and checks |
| The figure ignores a change you made to its pose | `rh.pose` takes the changes first, then the pose | `<< /smile 1 >> lucky.rest rh.pose` |
| A prop draws itself while you are setting up, or vanishes | A name that holds a procedure runs when you say it | `/holdR { lucky.cane }`, and `/x load` to pass it on |
| The background shivers | It is in a `cachedlayer` and uses `rh.boil`, or is redrawn with it | Draw it with `/rh.boil 0`, as `still_ ... end` does in the films |
| A hand is inside the body or over the face | `/shoulder` or `/head` in the rest pose does not match the drawing | Set them, then look at every mood: `tests/words.ps` draws them all |
| A limb snaps to the other side | A value changed sign between two drawings | `tests/run.sh` finds it: no hand, foot or hip may move more than 40 in a hundredth of a second |
| `nobody plays the 'xylo'` | An effect was asked for as an instrument | Instruments go through `rh.tune`, effects through `rh.hit` |
| A film renders on one core | It keeps a state from frame to frame, as the backgammon film does | Make each frame a function of `now` where you can |
| The avatar is slow | None of ours meets psavatar's 15 ms guideline ([measurements](performance.md)) | `/rh.fine 12 def` saves about 3 ms |
| `den` is skipped by the tests | GamingDen is not there | `python3 scripts/den.py setup` |
| The studio will not start | It needs an Apple Silicon Mac, Rust, and about 580 MB of speech models the first time | `scripts/studio.sh --prepare` installs the cast without them |

Things the library cannot do yet are in [authoring-gaps.md](authoring-gaps.md).

# What would come next

In the order we would do them. None of it is started.

1. **Speed.** Bring a live figure under 15 ms: most of the time is in the outline of each fused shape.
2. **Agora.** The actors are plain PostScript with a JSON description and a preview, one folder each, and nothing in
   `lib/` knows about any host. Agora would need its own version of `adapters/psavatar/hose.ps`, 86 lines today.
3. **The instrument orchestra** and **a multiplane scene**, the two stretch pieces that were not made. The third, letters
   with legs, was.
4. **More of each manner.** Five moods are each original's own, six for Hoot; the rest are shared.
5. **Lowercase.** Both typefaces have small capitals in its place.
