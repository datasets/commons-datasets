Nearly every star you can see with the naked eye gives off more light than the Sun. HYG puts three star catalogues into one plain table: Hipparcos, the Yale Bright Star Catalogue and the Gliese catalogue of nearby stars (hence H, Y, G). For about 120,000 stars it gives position, distance, brightness, colour, type and movement, plus the common names. David Nash compiled it and uses it for the star charts on his own site, [astronexus.com](https://www.astronexus.com).

![The HYG repository on Codeberg](screenshot.png)

*Screenshot of [codeberg.org/astronexus/hyg](https://codeberg.org/astronexus/hyg), taken 23 Dec 2026.*

## What it's good for

- Where are the brightest stars, how far away are they, and which constellation are they in?
- What would the night sky look like from another star?

## Getting the data

- Hosted here: [8,900 stars down to magnitude 6.5](data/naked-eye-stars.csv), the limit under a very dark sky (0.7 MB), and [the points on the chart](data/colour-and-brightness.csv), which stop at the stricter magnitude 6.
- At the source: [the full CSV](https://codeberg.org/astronexus/hyg/media/branch/main/data/hyg/CURRENT/hyg_v44.csv.gz) (14 MB compressed, 119,614 stars), and [the repository](https://codeberg.org/astronexus/hyg), which explains every column.
- Licence: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), so anything you make from it must carry the same licence. Our files do. Credit David Nash, HYG Database v4.4.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- About 10,000 of the 120,000 stars have no reliable distance, including 200 of those in our file. Their true brightness is blank and they are not on the chart.
- We turned parsecs into light years and left out columns for movement, 3D position, variable and double stars, and other catalogue numbers.
- Distances come from the Hipparcos satellite of the 1990s. For faraway stars such as Deneb and Betelgeuse they are rough; the later Gaia mission is far more precise for most stars, but not for the very brightest. The same repository has a version with Gaia distances.
- The older GitHub copy (HYG-Database) is no longer updated and has version 4.1.
- The faint limit is a convention: from a town you may see a few hundred stars at most.
