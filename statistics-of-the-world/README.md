Statistics of the World gathers economic series from public sources (the World Bank, OECD, Eurostat, the ILO, US federal agencies, the UK's ONS and Statistics Canada) and republishes the ones with open licences as a single free CSV. On 6 December 2026 it held about 1.5 million readings across 317 series: commodity prices, exchange rates, US Treasury yields, consumer prices, jobs, output, national accounts, money, trade, energy and forecasts, for up to 265 countries, areas and groupings. Most readings then were monthly and dated from 2000 on; US inflation goes back to 1913. By 26 December 2026 the series list had grown to 1,064, most of the new ones annual World Bank country indicators on health, education, trade and the environment, so the file is now larger (we have not measured it again).

![Statistics of the World open data page](screenshot.png)

*Screenshot of [statisticsoftheworld.com/open-data](https://statisticsoftheworld.com/open-data), taken 6 Dec 2026.*

## What it's good for

- How have world prices for wheat, copper and crude oil moved, month by month, since 2000?
- How does unemployment in the euro area compare with the United States and Canada over the last decade?

## Getting the data

- [observations.csv](https://statisticsoftheworld.com/api/v1/open/observations.csv) (about 103 MB on 6 Dec 2026 and larger since; no account needed): one row per series, country or area and period, with value, status flag and the licence of its source. By frequency, the 1,064 series listed on 26 Dec 2026 are 758 annual (675 of them World Bank World Development Indicators), 218 monthly, 65 quarterly, 13 daily (US Treasury yields) and 10 weekly.
- [datapackage.json](https://statisticsoftheworld.com/api/v1/open/datapackage.json): a Frictionless Data Package listing every series with its name, unit, frequency, publisher, licence and the credit line to keep.
- Both files are rebuilt from the live database on each download. For fixed numbers, cite a dated snapshot on [Zenodo](https://doi.org/10.5281/zenodo.24486852); the first, from 20 November 2026, holds 1,513,074 readings of 316 series.
- Licence: Statistics of the World releases its own work (selection, cleaning, codes and labels) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), but each row keeps its source's licence, named in the `licence` column. Credit Statistics of the World and the source, and say what you changed.

## Caveats

- The licences are mixed. By rows on 6 Dec 2026: CC BY 4.0 49% (World Bank, ILO, Ember and EU business surveys), Eurostat's reuse terms (Commission Decision 2011/833/EU) 22%, OECD's own data terms 20%, US public domain 8%, and the UK and Canadian Open Government Licences under 1%. The World Bank indicators added since are CC BY 4.0; by series on 26 Dec 2026, 884 of the 1,064 are CC BY 4.0, 73 US public domain, 54 OECD, 42 Eurostat and 11 UK or Canadian. Check the `licence` column before reuse, especially for the OECD rows.
- It is a republisher, not the source: for official figures and revision histories, go to the original publisher named in the series list.
- Series whose licences have not been confirmed as open are not in the file. The open-data page still says the annual country indicators are left out, but on 26 Dec 2026 the file and its series list held 675 annual World Bank World Development Indicators series. The site also sells paid API access; this entry covers only the free open file.
- Coverage differs by series: some are US-only, others span every country.

