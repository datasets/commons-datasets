F1DB is a free, open source database of Formula 1, updated after every race. It has the result, qualifying and starting grid of every race since the first of the world championship, at Silverstone in 1950, and practice sessions from the 1980s on. We cut the race results down to one table that is easy to use.

![The F1DB project on GitHub](screenshot.png)

*Screenshot of [github.com/f1db/f1db](https://github.com/f1db/f1db), taken 23 Dec 2026.*

## What it's good for

- How much more often do cars finish now?
- How often does the driver who starts first also win? In this data, 44% of the time.

## Getting the data

- Hosted here: [every result](data/results.csv) (2 MB), [every race winner](data/race-winners.csv) and [cars that did not finish](data/retirements-by-year.csv).
- At the source: [F1DB](https://github.com/f1db/f1db), as CSV, JSON and SQL, with qualifying, practice, pit stops, fastest laps, circuits and standings too.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit F1DB and link to it.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Our copy is release 2026.23.0 of 6 December 2026, after the last race of that season.
- In the 1950s and early 1960s drivers could share a car, so one car can have two or more rows.
- A driver who stopped but had done 90% of the race can be classed as a finisher. So about 900 cars that broke down near the end are not counted. With them, the share since 2020 would be about one in seven.
- From 1950 to 1960 the Indianapolis 500 counted for the championship. It is in here, with drivers who raced nowhere else.
- Points were given in different ways over the years, so totals across eras do not compare. Points from sprint races are not in our table.
