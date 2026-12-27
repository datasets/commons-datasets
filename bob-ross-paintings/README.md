In 11 years on television, Bob Ross painted a person only once. He painted a landscape in under half an hour on American public television, with a soft voice and "happy little trees". His show ran for 31 seasons, from 1983 to 1994, and has found new fans online since. In 2014 Walt Hickey of FiveThirtyEight looked at pictures of the paintings from all but three of the 403 episodes and noted what was in each.

![The folder of this data on GitHub](screenshot.png)

*Screenshot of [github.com/fivethirtyeight/data](https://github.com/fivethirtyeight/data/tree/master/bob-ross), taken 23 Dec 2026.*

## What it's good for

- What goes with what? If there is a mountain, is there a lake too?
- Practise grouping things that are alike, with data that is fun to look at.

## Getting the data

- Hosted here: [every painting](data/paintings.csv) (0.1 MB) and [how often each thing is painted](data/elements.csv).
- At the source: [FiveThirtyEight on GitHub](https://github.com/fivethirtyeight/data/tree/master/bob-ross).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as FiveThirtyEight says for all its data unless noted. Credit FiveThirtyEight.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- One person did the coding by eye, so expect slips. For example, 11 paintings with a cabin or barn are not marked as having a building.
- Three paintings could not be found and are 0 in every column: Country Charm, Peaceful Reflections and Purple Mountain Range.
- 22 of the paintings are by guests. The columns guest, steve_ross and diane_andre show which.
- "Trees" means at least two, and such a painting also counts under "tree". It is the same for mountains, with one slip in the source.
- Three paintings by guests are portraits. They are marked under "portrait" and not under "person".
- 16 of the columns are about the frame and not about what is painted.
