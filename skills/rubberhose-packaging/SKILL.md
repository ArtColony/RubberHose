---
name: rubberhose-packaging
description: Package a RubberHose character with its manifest, rights record, licence, preview and example, and install original characters in psavatar so people can talk to them. Use when a RubberHose character is finished and should be shared, reused elsewhere, given a persona and voice, or made live.
---

# Package a character

Each character has one manifest, `cast/<id>/character.json`. Everything else is made from it.

```sh
python3 scripts/package.py all build/packages       # one folder each, with only what it needs
scripts/studio.sh --prepare                         # our cast in a pinned psavatar, under build/
scripts/studio.sh                                   # build that and open the window (Apple Silicon)
```

A package holds `model.ps`, the library files it uses, `character.json`, `preview.png`, `example.ps`, licences,
and `rights.md` if the character is a classic. The packager draws the preview **from inside the
package**, so a package that builds is complete.

## The manifest

| Field | |
|---|---|
| `id name version role description tags` | how people and catalogues find it |
| `files rest draw needs engines` | how to run it: the pose to start from, the word that draws, library files, versions |
| `stands channels moods speech` | its height in points, what it can do beyond the standard rig |
| `rights` | `kind` is `original` or `classic`. A classic must have `sources` (title, dates, registration), `creators`, `evidence` and `clearance`, or the packager refuses |
| `persona` | voice, delivery, biography, manner of speech, traits and lines, in psavatar's profile format, which follows GamingDen's personas |
| `psavatar` | `figure` is [half the distance between the eyes, their height, the height of the hat]; then collection, era and motion |

Copy `cast/lucky/character.json`.

## A live character

`adapters/psavatar/hose.ps` turns psavatar's fourteen face numbers into whole-body acting: it recognises
listening, thinking, delight, surprise, sorrow, anger and doubt, and blends in the matching mood from
`lib/acting.ps`. A new character needs nothing extra beyond `psavatar` and `persona` in its manifest.

**GamingDen** takes the same characters. Write `cast/<id>/gamingden.ps`, six lines for each of seventeen situations
and four for each of five more (copy Lucky's), add `gamingden` to the manifest, and run
`python3 scripts/package.py gamingden CHECKOUT`. GamingDen's `tests/personas/check.ps` judges the result.

Limits set by psavatar: lines are plain ASCII and at most 18 words; biography, manner and persona at most 512
bytes each; voices are `slt rms awb kal16`, all synthetic; pitch from .75 to 1.35. **Original characters only.**
Write a persona of your own. Do not imitate a performer's voice, or say the character is someone else's.

Then look: `python3 scripts/review.py ID --read-only` inside `build/psavatar` draws twenty poses and
measures the frame time, and `psavatar movie ID OUT.mp4 < line.txt` makes it speak.

## Toward a marketplace

The manifest is meant to be enough for a catalogue such as Agora's: what it is, what it needs, what
it can do, who may use it and on what terms. Nothing here depends on one. A listing should show the
preview, the rights line and the engine versions, and should refuse a classic outside its cleared country.

## Done when

`tests/run.sh` says `packages: ok`, the preview shows the character at its best, the rights are written down
and true, and someone who has only the folder can draw it.
