Our World in Data keeps one tidy file of carbon dioxide and other greenhouse gas emissions for every country, some of it back to 1750. It pulls together the Global Carbon Budget, energy statistics, population and GDP, and works out the figures people ask for, such as emissions per person or since the industrial revolution. The version we copied has 79 columns and runs to 2025.

![The dataset page at Our World in Data](screenshot.png)

*Screenshot of [ourworldindata.org](https://ourworldindata.org/datasets/emissions/owid-co2), taken 23 Dec 2026.*

## What it's good for

- Which countries emit the most now, per person and in total since 1750?
- How much of a country's emissions come from coal, oil, gas or cement, and how fast is that changing?

## Getting the data

- Hosted here: [CO2 by country and year](data/co2-by-country.csv) (2 MB, ten measures) and [the four totals on the chart](data/cumulative-co2.csv).
- At the source: [the full CSV](https://catalog.ourworldindata.org/emissions/owid_co2/owid_co2.csv) (21 MB) with [a codebook](https://catalog.ourworldindata.org/emissions/owid_co2/owid_co2.codebook.csv), [the dataset page](https://ourworldindata.org/datasets/emissions/owid-co2) and [interactive charts](https://ourworldindata.org/co2-and-greenhouse-gas-emissions).
- Our own older [CO2 by country](https://datahub.io/core/co2-fossil-by-nation) dataset in Core stops earlier and counts tonnes of carbon, not of CO2, so the numbers are not comparable.
- Licence: each source in the file keeps its own terms, so we host only columns built on the Global Carbon Budget, which is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The figures per person also use Our World in Data's population series. Credit the Global Carbon Project and Our World in Data.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The older GitHub repository (owid/co2-data) was closed in December 2026. Use the links above instead.
- The figures for the latest years may be revised.
- We keep only rows with a total for fossil CO2. Older figures for land use, such as China before 1907, are only in the full file.
- The columns for each fuel add up to a little less than the total, because we left out a small one for other industry.
- Emissions are counted where the fuel is burned. The trade-adjusted column counts them where the goods are used, starts in 1990 and stops before 2025 for countries.
- The file mixes countries with groups such as Asia or high-income countries. Leave out rows with no country code before adding up, but keep Kosovo.
- Planes and ships on international trips belong to no country but are in the world total.
