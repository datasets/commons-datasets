Every ten years New York counts the trees along its streets. In 2015 and 2016 more than 2,000 volunteers helped staff to measure and name nearly 684,000 trees, dead ones and stumps included. The count became the starting point for the list the city now uses to look after them. These tables count them by species and neighbourhood.

![The census page at NYC Open Data](screenshot.png)

*Screenshot of [data.cityofnewyork.us](https://data.cityofnewyork.us/Environment/2015-Street-Tree-Census-Tree-Data/uvpi-gqnh), taken 23 Dec 2026.*

## What it's good for

- Which trees does my part of New York have, and which are rare?
- How much would the city lose if a pest hit one species, such as the ash?

## Getting the data

- Hosted here: [trees by species and borough](data/trees-by-species.csv) and [by neighbourhood](data/trees-by-neighbourhood.csv).
- At the source: [every tree](https://data.cityofnewyork.us/Environment/2015-Street-Tree-Census-Tree-Data/uvpi-gqnh) as a table of 684,000 rows, with place, width of trunk, health and damage. The [1995](https://data.cityofnewyork.us/Environment/1995-Street-Tree-Census/kyad-zm4j) and [2005](https://data.cityofnewyork.us/Environment/2005-Street-Tree-Census/29bw-z7pj) counts are there too.
- Licence: the page names none. New York's [open data law](https://codelibrary.amlegal.com/codes/newyorkcity/latest/NYCadmin/0-0-0-216807) says the city's public data comes without restrictions on use, though the city may ask you to name the source and version and to say what you changed.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- This is ten years old. Many trees have been planted and lost since. The next count began in 2025, and we found no results from it on 23 December 2026. The city also has a [working list](https://data.cityofnewyork.us/Environment/Forestry-Tree-Points/hn5i-inap), which includes stumps and trees that are gone.
- The city's own summary gives 666,134 trees, which is the number of living and dead trees standing. We count 652,173 living ones.
- Volunteers named about a third of the trees, so some species will be wrong.
- "Cherry" and some other names cover several species, and ash is split over three rows: green ash, white ash and ash.
