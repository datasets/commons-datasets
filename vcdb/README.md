Almost a quarter of the security incidents in this database were somebody's mistake, not an attack. The commonest mistake was sending something to the wrong person: about 1,000 incidents, more than the 900 or so in which someone was tricked, by a phishing email for instance. The database describes some 11,700 publicly reported incidents. Verizon's RISK Team, which writes the yearly Data Breach Investigations Report, started it because its own partners' data has to stay private.

![The VCDB repository on GitHub](screenshot.png)

*Screenshot of [github.com/vz-risk/VCDB](https://github.com/vz-risk/VCDB), taken 1 Jan 2027.*

## What it's good for

- How do hospitals lose data, compared with banks or shops?
- How often does an insider, a thief or a wrong address do the damage, and not a hacker?

## Getting the data

- Hosted here, counts only: [incidents by what happened](data/incidents-by-action.csv) and [the commonest mistakes](data/mistakes.csv).
- At the source: [every incident in one table](https://raw.githubusercontent.com/vz-risk/VCDB/master/data/csv/vcdb.csv.zip) (17 MB zipped, 196 MB unzipped), and [one JSON file per incident](https://github.com/vz-risk/VCDB/tree/master/data/json).
- Licence: [CC BY-SA 4.0](https://github.com/vz-risk/VCDB/blob/master/LICENSE.txt). Credit the VERIS Community Database. Our counts carry the same licence.

## Caveats

- Our copy is a snapshot taken on 1 Jan 2027. We don't maintain it: go to the source for updates and corrections.
- It is not a fair sample of all incidents. The makers pick most cases at random from public reports, but choose health care ones on purpose, and nearly three in four victims are in the US.
- Don't read the yearly totals as a trend. They reflect how many cases got written up, not how many happened: 1,939 incidents for 2013, 105 for 2022.
- An incident can have several causes, so the percentages add up to more than 100.
- 205 rows reuse an incident number, some for different victims. We counted each number once.
- The table has 2,688 columns, most of them yes or no. Start with those that begin `action.`, `actor.` and `victim.`.
