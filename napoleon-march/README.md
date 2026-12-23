In 1869 a retired French engineer, Charles Joseph Minard, drew the fate of Napoleon's army in Russia as one line that gets thinner and thinner. The writer on charts Edward Tufte said it may well be the best statistical graphic ever drawn. These are the numbers and places read off it, so that you can draw it again.

![The page for the data in the HistData package](screenshot.png)

*Screenshot of [friendly.github.io/HistData](https://friendly.github.io/HistData/reference/Minard.html), taken 23 Dec 2026.*

## What it's good for

- Try Minard's challenge: draw the march again with modern tools.
- Teach maps, flows and how to show six things in one picture.

## Getting the data

- Hosted here: [men left at each point](data/soldiers.csv), [temperatures](data/temperatures.csv), [places](data/places.csv) and [a table for drawing the map](data/map.csv).
- At the source: [the HistData package](https://friendly.github.io/HistData/reference/Minard.html) for R, which has them from Leland Wilkinson, author of The Grammar of Graphics. The [map itself](https://commons.wikimedia.org/wiki/File:Minard.png) is on Wikimedia Commons. Michael Friendly keeps a [gallery of other versions](https://web.archive.org/web/20241224043911/https://www.datavis.ca/gallery/re-minard.php), now in the Internet Archive.
- Licence: the HistData package is under the [GNU General Public License](https://cran.r-project.org/package=HistData). The figures themselves are historical facts, long out of copyright. We took the file from the [Rdatasets](https://github.com/vincentarelbundock/Rdatasets) copy of the package.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Minard took his figures from histories of the campaign and rounded them. Historians today give different numbers, and most think more men set out.
- Some of the numbers here are not written on the map, such as 340,000 for the main column. The makers of the data seem to have worked them out from the width of the band.
- He simplified on purpose. He joined some parts of the army that moved apart, and places are only roughly where they should be.
- The three columns start with 340,000, 60,000 and 22,000 men, and two arrive back with 4,000 and 6,000. The second joins the main one near Bobr on the way back, but the source keeps the two apart. The map shows 50,000 men there and 28,000 after the crossing of the Berezina, where the main column here still says 20,000.
- The help page of the package dates the march to 1815. It was in 1812, and we use that for the dates of the temperatures.
