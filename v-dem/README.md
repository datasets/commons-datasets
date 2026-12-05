> A DataHub Commons entry: we describe and point to this dataset; Varieties of Democracy (V-Dem) Institute, University of Gothenburg maintains it.

V-Dem is the most detailed measure of democracy there is. Country experts rate hundreds of aspects of political life (free elections, free speech, courts, corruption, civil society), and V-Dem combines them into indices such as the electoral and liberal democracy index, with uncertainty estimates. Version 16 (March 2026) has 531 V-Dem indicators and 251 indices in its full country-year file ([V-Dem](https://v-dem.net/data/the-v-dem-dataset/)).

![V-Dem dataset page](screenshot.png)

*Screenshot of [v-dem.net/data/the-v-dem-dataset](https://v-dem.net/data/the-v-dem-dataset/), taken 29 Nov 2026.*

## What it's good for

- How has Hungary's electoral democracy score changed since 2010?
- Which countries have moved furthest towards autocracy in the last decade?

## Getting the data

- Download: [the V-Dem dataset page](https://v-dem.net/data/the-v-dem-dataset/). A short form (email and privacy consent), then a ZIP in CSV, Stata, R or SPSS with the codebook.
- R users: the `vdemdata` package.
- Cached here: [share of countries that are autocracies by year](data/share-of-countries-autocracies.csv), 1900 to 2025, counted from V-Dem v16's Regimes of the World variable (`v2x_regime`) in the [`vdemdata`](https://github.com/vdeminstitute/vdemdata) package on 5 Dec 2026, and shared under CC BY-SA 4.0.
- Licence: CC BY-SA 4.0. Cite Coppedge et al. 2026, DOI [10.23696/vdemds26](https://doi.org/10.23696/vdemds26).

## Caveats

- Ratings are expert judgements, combined by a statistical model; use the uncertainty ranges.
- ShareAlike: anything you publish from it must use the same licence.
- The download form means no stable direct file link.
