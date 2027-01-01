Traffic in greater Los Angeles put out more greenhouse gas in 2025 than any single power station, steelworks or oil refinery in the world: about 65 million tonnes, against 37 million for the biggest steelworks. That is an estimate, and a rough one: Climate TRACE, which made it, rates its own confidence in it as very low. The coalition works out emissions place by place, not just country by country. Its data now covers 2.8 million sources, and the December 2026 release runs to October 2026.

![The download page at Climate TRACE](screenshot.png)

*Screenshot of [climatetrace.org/data](https://climatetrace.org/data), taken 1 Jan 2027.*

## What it's good for

- What are the biggest sources of emissions near me, and who owns them?
- Do a country's official figures match what its power stations, mines and fields seem to put out?

## Getting the data

- Hosted here: [the biggest emitter of each kind](data/biggest-emitters.csv) in 2025.
- At the source: [the download page](https://climatetrace.org/data) has zipped CSV files by country and sector. Before a download it asks how you will use the data; answering is voluntary. There is also an [API](https://api.climatetrace.org/v6/swagger/index.html), still in beta, and a copy in Google BigQuery.
- [Older versions](https://zenodo.org/records/19952746) are on Zenodo.
- Licence: [CC BY 4.0](https://climatetrace.org/terms). Credit Climate TRACE. Some country totals, such as those for railways, landfill and rice in some places, are copied from EDGAR, FAOSTAT and CEDS, which have their own terms. Our table uses none of these.

## Caveats

- Our copy is a snapshot taken on 1 Jan 2027. We don't maintain it: go to the source for updates and corrections.
- These are estimates from models, not meter readings. Each source comes with a confidence rating, and many are low. The Los Angeles road figure is rated very low.
- Every release revises earlier years, so name the version you used. Ours is from the API on 1 January 2027, after release 5.14.0.
- Sources differ in size by nature: one is a factory, another a whole city's roads. Oil and gas is counted by field or basin, often far bigger than anything in our table, so we left it out.
- Carbon dioxide, methane and nitrous oxide are added up by their warming effect over 100 years.
