Two sets of numbers can have the same average, spread and correlation and still look nothing alike. The Datasaurus Dozen makes that point with 13 pictures. Alberto Cairo drew the dinosaur in 2016. A year later Justin Matejka and George Fitzmaurice at Autodesk nudged its points, bit by bit, into 12 other shapes while keeping the statistics the same.

![The research page at Autodesk](screenshot.png)

*Screenshot of [research.autodesk.com](https://www.research.autodesk.com/publications/same-stats-different-graphs/), taken 23 Dec 2026.*

## What it's good for

- Teach why a chart belongs next to every table of averages.
- Test whether a summary or a chart hides something important.

## Getting the data

- Hosted here: [every point](data/points.csv) (0.1 MB) and [the statistics of each shape](data/statistics.csv).
- At the source: [the research page](https://www.research.autodesk.com/publications/same-stats-different-graphs/) has the paper and a video. Its links to the data no longer work, so we took the data from the [datasauRus package](https://github.com/jumpingrivers/datasauRus) for R.
- Licence: [MIT](LICENSE). Credit Matejka and Fitzmaurice (2017), and Alberto Cairo for the dinosaur.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The points are made up. They stand for nothing in the world.
- The statistics match to about two decimals, not exactly, so rounded figures can differ by 0.01.
- This is the 13 shapes only. The package also holds other sets from the same paper.
