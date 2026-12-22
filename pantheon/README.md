Who are the most famous people who ever lived? Pantheon answers with Wikipedia: it takes 127,000 people, most with pages in more than 15 languages, and ranks them by how many editions cover them, how widely and steadily they are read, and how long ago they lived. Muhammad, the Buddha and Isaac Newton lead the 2025 file. Datawheel runs it; it began in the Collective Learning group at MIT.

![Pantheon data downloads](screenshot.png)

*Screenshot of [pantheon.world/data/datasets](https://pantheon.world/data/datasets), taken 22 Dec 2026.*

## What it's good for

- Which cities and countries produced the most remembered people, and in which fields?
- How has the route to fame changed? (In the full file footballers are now the largest group, ahead of politicians. In the top 10,000 politicians still lead.)

## Getting the data

- Hosted here: [the top 10,000 people](data/top-10000-people.csv) (800 KB) and [women's share by decade of birth](data/women-share-by-birth-decade.csv).
- [Full 2025 file](https://storage.googleapis.com/pantheon-public-data/person_2025_update.csv.bz2) (12 MB compressed) and older versions, from [Pantheon's data page](https://pantheon.world/data/datasets).
- Licence: [CC BY-SA 4.0](https://pantheon.world/data/permissions). Our extracts carry the same licence.

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It measures fame on Wikipedia, not importance, and leans towards what Wikipedia's editors and readers care about: Europe, North America and sport.
- Recent births are few and lean towards sport and entertainment, so the last points on the chart will move.
- **Women are overcounted.** Of the people born since 1700 whom Pantheon records as women, about one in eleven is a man according to Wikidata. Corrected, women's share is 2 to 3 points lower in most decades: 33% rather than 36% for the 1990s. We left the gender column out of the top 10,000 for this reason.
- Occupation and birthplace are partly assigned automatically and contain mistakes. A few bands and legendary figures are listed as people, and ancient birth dates are rough guesses (the Buddha appears to live to 114).
