Old Faithful is a geyser in Yellowstone National Park in the United States, known for going off on time. It is not quite like clockwork, but the length of one eruption is a good hint of when the next will come. Statisticians use this small table to teach how to spot groups and draw a line through points.

![The page about this data in the R manual](screenshot.png)

*Screenshot of [stat.ethz.ch](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/faithful.html), taken 23 Dec 2026.*

## What it's good for

- Predict the next eruption from the last one.
- Practise finding groups in data: here there are clearly two.

## Getting the data

- Hosted here: [every eruption](data/eruptions.csv).
- At the source: it comes with the language R as [faithful](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/faithful.html). R also has a longer version of the same kind, called geyser, in the package MASS. In that one the wait is the time before each eruption and not after it.
- Licence: it comes with R, which is under the [GNU General Public License](https://www.r-project.org/Licenses/). The numbers themselves are plain facts. We took the file from the [Rdatasets](https://github.com/vincentarelbundock/Rdatasets) copy.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The geyser has slowed since. Yellowstone gave the [usual wait](https://www.nps.gov/yell/planyourvisit/exploreoldfaithful.htm) as 102 minutes in January 2025.
- The source does not say when these eruptions were timed. The longer version is from August 1985.
- Many of the lengths are rounded, more often to a multiple of five seconds than you would expect.
