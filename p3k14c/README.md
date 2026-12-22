Radiocarbon dating tells archaeologists how old a hearth, bone or seed is. This database puts 174,000 such dates into one table, cleaned and checked against each other, so you can see when people were living where over the past 50,000 years. A group of archaeologists called PEOPLE 3000 gathered it from many earlier collections.

![The p3k14c home page](screenshot.png)

*Screenshot of [p3k14c.org](https://www.p3k14c.org/), taken 22 Dec 2026.*

## What it's good for

- When did people settle a region, and when did numbers rise or fall?
- Which parts of the world have archaeologists dated well, and which hardly at all?

## Getting the data

- Hosted here: [every date](data/radiocarbon-dates.csv) (8 MB), with counts by [continent](data/dates-by-continent.csv) and [country](data/dates-by-country.csv).
- At the source: [the full file](https://github.com/people3k/p3k14c), with the site name, dated material and reference for most dates, and an [R package](https://www.p3k14c.org/rpackage/).
- Licence: [CC0 1.0](https://github.com/people3k/p3k14c#licenses). Please cite Bird and others (2022), [doi.org/10.1038/s41597-022-01118-7](https://doi.org/10.1038/s41597-022-01118-7).

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The ages are raw radiocarbon years, not calendar years. Calibrate them before comparing with history: 3,000 radiocarbon years is about 3,200 calendar years.
- Where the dates are thick reflects where archaeologists had money and laboratories, not where most people lived.
- Places in the United States, Canada and one Asian collection are moved to the centre of the county or district, partly to protect sites. Elsewhere they are as the original collections gave them, some exact, some only to a region. We rounded all of them to about 1 km.
- 3,800 dates have no location, and 20 have no country. In the country table we merged a few double spellings, such as DRC and Democratic Republic of the Congo.
