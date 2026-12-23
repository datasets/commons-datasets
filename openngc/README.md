NGC 224 is the Andromeda galaxy and NGC 1976 is the Orion nebula. The numbers come from the New General Catalogue of 1888 and its two supplements, which astronomers and amateurs still use. OpenNGC is a fresh version with modern positions, sizes, brightness and names, made because the usual versions don't allow free reuse. It is built into star-map and telescope software.

![The OpenNGC repository on GitHub](screenshot.png)

*Screenshot of [github.com/mattiaverga/OpenNGC](https://github.com/mattiaverga/OpenNGC), taken 23 Dec 2026.*

## What it's good for

- What can I see tonight in this constellation with a small telescope?
- Which of the 110 Messier objects are galaxies, and how bright are they?

## Getting the data

- Hosted here: [every object](data/objects.csv) (1 MB) and [objects by kind](data/objects-by-kind.csv).
- At the source: [the CSV files](https://github.com/mattiaverga/OpenNGC/tree/master/database_files), split by `;`, with more columns: infrared brightness, motion, other catalogue names and notes. There is also a [Python package](https://pypi.org/project/pyongc/).
- Licence: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), so anything you make from it must carry the same licence. Our files do. Credit Mattia Verga, OpenNGC.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- About 650 entries are duplicates of others, and 10 do not exist. They are in the full list, marked as such, but not in the counts.
- About 740 rows are parts of a pair or group that also has its own row, so some galaxies are counted twice.
- About 1,900 objects have no brightness at all, mostly stars, clusters and pairs. Visual brightness is missing for about two in three.
- We added the 64 entries in the source's own addendum, such as the Pleiades. Most have no NGC or IC number.
- Messier 101 appears twice and 102 not at all: the source treats the disputed 102 as a second sighting of 101.
- We put emission, reflection and unspecified nebulae together as "Nebula".
