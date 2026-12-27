GSOD is daily weather for the whole world: mean, maximum and minimum temperature, dew point, pressure, visibility, wind, precipitation and snow depth, summarised from hourly observations at about 12,000 stations in recent years. Files start in 1929, with only 21 stations, and coverage is most complete from 1973 ([AWS Registry](https://registry.opendata.aws/noaa-gsod/)). NOAA's National Centers for Environmental Information publish it, and a free copy sits on AWS.

![GSOD on the AWS Registry of Open Data](screenshot.png)

*Screenshot of [registry.opendata.aws/noaa-gsod](https://registry.opendata.aws/noaa-gsod/), taken 29 Nov 2026.*

## What it's good for

- What was the hottest day on record at the station nearest you?
- How has yearly rainfall at a given station changed since 1973?

## Getting the data

- One file per station per year, on AWS: `s3://noaa-gsod-pds` ([browse](https://noaa-gsod-pds.s3.amazonaws.com/index.html); no account needed).
- Yearly archives from NCEI, for example [2024.tar.gz](https://www.ncei.noaa.gov/data/global-summary-of-the-day/archive/2024.tar.gz) (about 106 MB).
- Cached here: [stations per year](data/stations-per-year.csv), 1929 to 2025, a count of the station files in each yearly folder of [NCEI's GSOD directory](https://www.ncei.noaa.gov/data/global-summary-of-the-day/access/), taken on 5 Dec 2026.
- Licence: the [AWS page](https://registry.opendata.aws/noaa-gsod/) says there are no restrictions on use; NOAA asks for attribution and no implied endorsement. NCEI's older [readme](https://www.ncei.noaa.gov/data/global-summary-of-the-day/doc/readme.txt), from 2020, is stricter: it limits data from outside the US to research, education and other non-commercial use, under a World Meteorological Organization rule that was [replaced in 2021](https://wmo.int/wmo-unified-data-policy-resolution-res1). If you plan commercial use of that data, ask NCEI.

## Caveats

- Units are Fahrenheit, inches, miles and knots; pressure is in millibars.
- A day needs at least four observations; some countries have gaps.
- Data before 1973 is sparse.

