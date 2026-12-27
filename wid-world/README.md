Fewer than 60,000 people own three times as much as the poorer half of humanity. The World Inequality Database (WID.world) estimates how income and wealth are shared out within about 220 countries and territories, some of them back to 1800. Its world series for 2025 give the richest tenth of adults 53% of all pre-tax income and 74% of all personal wealth, against 8% of income and 2% of wealth for the poorer half. The database is run by the World Inequality Lab at the Paris School of Economics with a network of researchers, and the bulk download was last rebuilt on 18 December 2026.

![The WID.world data page, with menus to pick indicators, countries and years and a button to download the full dataset](screenshot.png)

*Screenshot of [wid.world/data](https://wid.world/data/), taken 18 Dec 2026.*

## What it's good for

- How much of the national income goes to the top 1% in the US, France, India or China, and how has that changed over the past century?
- Is the world's wealth more or less concentrated now than in 1900?

## Getting the data

- The [data page](https://wid.world/data/) lets you pick indicators, countries and years and export a table; "Download full dataset" gives everything at once.
- The full dataset is one zip, [wid_all_data.zip](https://wid.world/bulk_download/wid_all_data.zip) (about 990 MB, about 7 GB unzipped): a semicolon-separated CSV of data and one of metadata for each country or region, plus a list of codes and a README.
- Each row is one value for a country, variable, percentile group and year. Variable codes pack the measure, the income or wealth concept, the age group and the population unit: `sptinc992j` is the share of pre-tax national income for adults, split equally between couples. The [codes dictionary](https://wid.world/codes-dictionary/) explains them.
- Packages for [R](https://github.com/world-inequality-database/wid-r-tool) and [Stata](https://github.com/world-inequality-database/wid-stata-tool) download series straight from WID.world.
- Licence: none stated. We found no licence or terms of use on wid.world or in the bulk download's README (checked 18 Dec 2026). Cite it as World Inequality Database (WID.world).

## Caveats

- These are estimates that combine tax records, household surveys, national accounts and rich lists. Where tax data are thin, much of the series is modelled or extrapolated from other years and countries; WID's [transparency index](https://wid.world/transparency/) rates the sources behind each country.
- Series are revised with each update, so record the date you downloaded. World and regional figures come in two versions, at purchasing power parity (the default) and at market exchange rates (codes ending `-MER`), which give different answers.
