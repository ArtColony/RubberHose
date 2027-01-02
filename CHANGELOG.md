# RubberHose release notes

## Unreleased

- **Colour.** Named paints for the three originals, and three colour processes that decide what of them prints: three-colour, and
  two kinds of two-colour. With no paints chosen every earlier picture is the same, byte for byte.
- **New ways of working.** Silhouettes in cut card (`lib/shadow.ps`) and posters in flat inks (`lib/press.ps`).
- **Pictures.** *A Borrowed Blue*, *Spillproof* and a sheet of the cast printed three ways; and two films with their own music, *Two O's*, 20 seconds in silhouette, and *One Red Cent*, 25 seconds in two colours.
- **A Sunday page.** *Lucky's Longest Throw*, nine panels in colour, printed by [Newsprint](https://github.com/ArtColony/newsprint) with
  `scripts/sunday.sh gallery`. It needs Pillow; nothing in `lib/` or `cast/` depends on either.
- **Sound.** The owner says the music is fine.
- [Where the style could go next](docs/styles.md), from advice by one of the reviewers, with its history checked.

## 0.1.0-rc.1

The first release candidate. Two reviewers from different families approved the same pictures; see
[the decision](reviews/final-decision.md).

- **Library.** Ink, limbs, gloves, faces, rigs, posing, fifteen moods, takes, walks, lip shapes, washes and brushes that work
  with paintkit, two typefaces with functors, film wear, and effects. PostScript only, for PSCat 0.8.0.
- **Cast.** Three originals (Inkwell, Lucky, Professor Hoot) and an alphabet with legs, all CC0; Felix as of 1928 and Bimbo as of 1930
  as studies, cleared for the United States only. See [the rights notes](docs/rights.md).
- **Pictures.** *A Sure Thing*, *Wet Paint*, a motion laboratory, a type reel, a night at GamingDen, and a take in psavatar.
  The music is original and is played by `scripts/band.py`.
- **For others.** Portable packages of each character, installers for psavatar and GamingDen, six skills and a tutorial.

Known limits: made for black, white and grey; one light; figures face front to three-quarter, with no true profile except
Lucky's and Hoot's; in psavatar our figures take 19 to 28 ms a frame, over its guideline of 15; the voices are synthetic;
**nobody has yet listened to the sound**, which was only checked by measurement.
