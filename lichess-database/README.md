Lichess is a free chess site run by a charity, and it gives away every rated game played on it: 8.4 billion standard games since January 2013, with every move and both players' ratings. Clock times come with games since April 2017, and about 6% have computer evaluations. By November 2026 players were finishing about 3.2 million rated games a day.

![Monthly game files on the Lichess open database](screenshot.png)

*Screenshot of [database.lichess.org](https://database.lichess.org/), taken 22 Dec 2026.*

## What it's good for

- Which openings score best at your rating, not just among grandmasters?
- How do players' mistakes change as their clocks run down?

## Getting the data

- Hosted here: [rated games per month](data/games-per-month.csv), from Lichess's [own counts](https://database.lichess.org/standard/counts.txt).
- Games: [one file per month](https://database.lichess.org/) in PGN format, compressed with zstandard. A recent month is about 30 GB; January 2013 is a small one to test with.
- The same page has chess variants, broadcast games, 419 million evaluated positions, puzzles and opening names.
- Licence: [CC0 1.0](https://database.lichess.org/).

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The counts are rated standard games only. Casual games and variants are left out.
- Files hold one month each and are not cumulative. Games by bots are included, and marked.
- Lichess lists [known issues](https://database.lichess.org/) on the page, such as some wrong results on 12 March 2021.
