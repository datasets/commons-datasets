> A DataHub Commons entry: we describe and point to this dataset; ADSBiq (Sky Power Services LLC) maintains it.

ADSBiq is a volunteer network of ADS-B receivers, the radios that pick up the position, altitude and speed every modern aircraft broadcasts. From 28 June to 10 October 2026 it published everything its receivers heard as one Parquet file per day: 102 files and about 42 GB in all. A typical day, 9 October 2026, holds 34 million rows covering about 67,000 aircraft transponders, with roughly 60% of positions over the United States and 27% over Europe.

![ADSBiq data repository on GitHub](screenshot.png)

*Screenshot of [github.com/Sky-Power-Services/adsbiq-data](https://github.com/Sky-Power-Services/adsbiq-data), taken 6 Dec 2026.*

## What it's good for

- What route and altitude profile did a given flight follow on a given day last summer?
- How busy were the skies over the eastern United States hour by hour in September 2026?

## Getting the data

- One GitHub release per month, one file per UTC day: [releases](https://github.com/Sky-Power-Services/adsbiq-data/releases). A full day runs from about 150 MB in early July to 450 to 560 MB in September and October; each release's notes list row counts and SHA-256 checksums.
- A day can be queried in place with DuckDB, for example [9 October 2026](https://github.com/Sky-Power-Services/adsbiq-data/releases/download/2026-10/aircraft_diffs_2026-10-09.parquet) (about 513 MB, 34 million rows).
- Each row is a change in an aircraft's state (time, ICAO hex code, callsign, position, altitude, speed, track, squawk and the rest of the readsb fields). Full rows appear when an aircraft is first seen; later rows carry only what changed, so you forward-fill per aircraft to rebuild its track. Points are thinned: one is kept on a turn of 5° or more, a climb or descent of 80 ft or more, or every 30 seconds.
- Samples: a 200-row [sample.parquet](https://github.com/Sky-Power-Services/adsbiq-data/raw/main/sample.parquet) in the repository, and a 100,000-row Caribbean extract for 29 June 2026 on [Zenodo](https://doi.org/10.5281/zenodo.22062551) with a citable DOI.
- Licence: [Open Database License (ODbL 1.0)](https://opendatacommons.org/licenses/odbl/1-0/). Credit "ADSBiq feeder network"; databases you build from it and share must stay under the ODbL.

## Caveats

- Frozen since 10 Oct 2026: the archive is no longer updated, though the files stay available. The data page on adsbiq.com still describes it as live.
- On 2 Nov 2026 every file was reissued with privacy-restricted aircraft removed, so counts and checksums from before then no longer match.
- Coverage depends on where volunteers put receivers: dense over the US and Europe, thin elsewhere. A gap in the data does not mean no aircraft was there.
- The network grew over the period and the processing changed in mid-August (bytes per row doubled), so row counts are not comparable across days as a measure of traffic. The first day (28 June) is partial, and 8 July, 19 July and 30 August are missing.
- ADSBiq suggested this entry itself ([datasets/commons#448](https://github.com/datasets/commons/pull/448)).
