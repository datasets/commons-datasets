The GDELT Project reads news from print, broadcast and web outlets in more than 100 languages and turns it into data: events coded as who did what to whom, where and when, plus the people, organisations, places, themes and tone in each article. Its event records go back to 1 January 1979. Since February 2015 a fresh batch has been published every 15 minutes.

![The GDELT data page, with tabs for the Analysis Service, Google BigQuery, raw data files and documentation](screenshot.png)

*Screenshot of [gdeltproject.org/data.html](https://www.gdeltproject.org/data.html), taken 18 Dec 2026.*

## What it's good for

- How often have protests, attacks or diplomatic meetings been reported in a country, week by week, and where did they happen?
- Which people, companies and themes are linked in the world's coverage of a story, and did the tone turn more negative?

## Getting the data

- Hosted here: [GDELT 1.0 events recorded each year](data/events-by-year.csv) since 1979, from GDELT's own [yearly totals](https://data.gdeltproject.org/normfiles/yearly.csv). Divide a GDELT 1.0 count by these to get a share; there are no such totals for 2.0. GDELT has the same totals [by country](https://data.gdeltproject.org/normfiles/yearly_country.csv), by month and by day.
- GDELT 2.0 comes in three files every 15 minutes for news in English, zipped and tab-separated despite the .CSV name: events (export, about 100 KB), mentions (each article that mentions an event, about 150 KB) and the Global Knowledge Graph (GKG, about 6 MB). [lastupdate.txt](https://data.gdeltproject.org/gdeltv2/lastupdate.txt) names the newest three; [masterfilelist.txt](https://data.gdeltproject.org/gdeltv2/masterfilelist.txt) (about 130 MB) lists every file since 18 Feb 2015. News translated from 65 other languages comes in three more files, listed in [lastupdate-translation.txt](https://data.gdeltproject.org/gdeltv2/lastupdate-translation.txt) and [masterfilelist-translation.txt](https://data.gdeltproject.org/gdeltv2/masterfilelist-translation.txt).
- The older GDELT 1.0 event files are on [one index page](https://data.gdeltproject.org/events/index.html): yearly files for 1979 to 2005, monthly files from 2006 to March 2013, then one file a day (about 7 MB zipped), still updated daily.
- Every dataset is also in Google BigQuery, updated every 15 minutes, for SQL queries without downloading; see the [data page](https://www.gdeltproject.org/data.html). Codebooks and lookup tables are under [Documentation](https://www.gdeltproject.org/data.html#documentation).
- Terms: GDELT's [terms of use](https://www.gdeltproject.org/about.html#termsofuse) say all its datasets "are available for unlimited and unrestricted use for any academic, commercial, or governmental use of any kind without fee", and may be redistributed in any form, but "any use or redistribution of the data must include a citation to the GDELT Project and a link to this website".

## Caveats

- The files hosted here are a snapshot taken on 23 Dec 2026. We don't maintain them: go to the source for updates and corrections. The 2026 figure runs to 21 December.
- Two years are too low in the yearly totals. GDELT dated about 540,000 events from early January 2020 to 1920, and we left that row out. From 14 June to 1 July 2025 it recorded almost nothing, which cost about 2 million events.
- Events are coded by software from news reports, so the counts follow media attention as much as what happened: more coverage, more events. One event can also be coded several times from different articles, so compare shares or trends rather than raw counts.
- GDELT 1.0 and 2.0 use different files and fields; don't splice their series without checking the codebooks.
- BigQuery charges for queries beyond Google's free monthly allowance, and a careless query over the GKG can scan terabytes.
