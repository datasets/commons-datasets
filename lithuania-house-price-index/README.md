Flat prices in Lithuania took almost 13 years to get back to their 2008 peak. The Bank of Lithuania's repeat-sales house price index (PSBKI) tracks flat prices in Lithuania each month since January 2006, by comparing the prices of the same flats each time they are resold. In November 2026 the national index stood at 302 (2015 = 100), so prices have roughly tripled since 2015, and were up 17% on a year earlier, just below September's high of 305. Since 2015 Kaunas has risen furthest, to 379. The series also shows the bust: prices peaked in June 2008 and fell by 44% to February 2010. The Bank publishes it monthly; the export we checked was generated on 10 December 2026.

![Būsto duomenys page showing the latest Lithuania house price index](screenshot.png)

*Screenshot of [bustoduomenys.lt/en](https://bustoduomenys.lt/en/), a repackaged copy of the index, taken 13 Dec 2026. The Bank of Lithuania's own pages turn away automated browsers.*

## What it's good for

- How far have flat prices in Vilnius, Kaunas and Klaipėda risen since the 2008 crash, and has the rest of the country kept pace?
- Did Lithuanian house prices slow when euro area interest rates rose in 2022 and 2023?

## Getting the data

- Hosted here: [the index by month](data/index-by-month.csv) for Lithuania, Vilnius, Kaunas and Klaipėda, taken from the Bank's file on 22 December 2026. The monthly and annual changes, and the two series for the rest of the country, are in the Bank's file.
- The Bank of Lithuania's own files, listed on [Lithuania's open data portal](https://data.gov.lt/datasets/2056/), no account needed: [CSV](https://data.gov.lt/datasets/2056/distribution/12628/download/) (2.4 MB, semicolon-separated, with long English and Lithuanian series titles) and [SDMX-ML](https://data.gov.lt/datasets/2056/distribution/12629/download/) (0.3 MB). They hold 18 monthly series: the index, its monthly change and its annual change for Lithuania, Vilnius, Kaunas, Klaipėda, Lithuania excluding Vilnius, and Lithuania excluding the three cities.
- A tidied copy by an independent maintainer, Būsto duomenys: [CSV](https://bustoduomenys.lt/data/verified/lb-psbki.csv) of the national and three city series in long format, a [JSON API](https://bustoduomenys.lt/api/v1/psbki.json), and a versioned [GitHub repository](https://github.com/matas-star/lt-real-estate-prices) with a Frictionless data package and provenance notes. It keeps the Bank's series codes and was up to date with the November 2026 figures on 13 December.
- Licence: CC BY 4.0, as stated on the [open data portal's record](https://data.gov.lt/datasets/2056/). The Bank's own information-use terms ask reusers to name the Bank of Lithuania as the source.

## Caveats

- The files hosted here are a snapshot taken on 22 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- It covers flats in apartment blocks only, not houses, and measures price change, not price levels: there are no euros per square metre.
- It is not adjusted for inflation or for the seasons.
- Repeat-sales indexes are revised as later resales come in, so past values shift slightly between releases. Note the release date when quoting a figure.

