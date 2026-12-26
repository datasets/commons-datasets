Trip planners and maps learn when the next bus comes from feeds that operators publish in shared formats: GTFS for timetables, GTFS Realtime for delays and GBFS for shared bikes. The Mobility Database lists those feeds, checks them and keeps copies of the timetables. MobilityData, the non-profit that looks after the formats, runs it.

![Mobility Database home page](screenshot.png)

*Screenshot of [mobilitydatabase.org](https://mobilitydatabase.org/), taken 23 Dec 2026.*

## What it's good for

- Is there an open timetable for this city, and where do I download it?
- Which countries publish the most open transport data?

## Getting the data

- Hosted here: [every feed](data/feeds.csv) (2 MB) and [timetable feeds by country](data/timetable-feeds-by-country.csv).
- At the source: [search](https://mobilitydatabase.org/feeds), the [full list as CSV](https://files.mobilitydatabase.org/feeds_v2.csv), updated daily, and an API that needs a free account.
- Licence: the catalogue is [CC0](https://creativecommons.org/publicdomain/zero/1.0/) ([terms](https://mobilitydatabase.org/terms-and-conditions)). Each feed keeps its own licence, so follow the link in its row.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- This is a list of feeds, not the timetables themselves.
- About 600 feeds need a key from the operator.
- The catalogue gives each feed one country, and for feeds that reach across a border it is sometimes the wrong one. The Dutch national feed is under Austria, a Latvian one under Estonia and a German one under Finland. So counts by country are rough, and the Netherlands is missing from ours.
- About four in ten active timetable feeds have no licence listed. Ask the operator before you reuse those.
- We took out about 320 download links that carry an access key; find those at the source. We also left out contact emails, notes, map bounds and the details of how to use a key.
- A feed can cover one bus company or a whole country, so the number of feeds says little about the size of a network.
