Joshua Fjelstul, a data scientist and political economist, built this database of every football World Cup from 1930 to 2022 for men and from 1991 to 2019 for women. Here are the parts people ask for most: each match, each goal and each tournament. The full database has 27 tables, down to referees and, from 1970, line-ups and bookings. He took it from Wikipedia and checked part of it against FIFA's match reports.

![The project page on GitHub](screenshot.png)

*Screenshot of [github.com/jfjelstul/worldcup](https://github.com/jfjelstul/worldcup), taken 23 Dec 2026.*

## What it's good for

- Have World Cups become more defensive?
- When in a match do goals come, and who had scored the most by 2022?

## Getting the data

- Hosted here: [every match](data/matches.csv) (0.1 MB), [every goal](data/goals.csv) (0.3 MB) and [every tournament](data/tournaments.csv).
- At the source: [the GitHub project](https://github.com/jfjelstul/worldcup), with all 27 tables as CSV, JSON and SQLite, a codebook and an R package.
- Licence: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Credit Joshua C. Fjelstul, Ph.D., © 2023, link to the project, and share what you make from it under the same licence. We trimmed and joined tables; our versions are under that licence too.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It stops at 2022. The women's cup of 2023 and the men's of 2026 are not in it, so its list of top scorers is out of date.
- The CSV files on GitHub were last changed in July 2023 (the JSON copy in July 2024). The author points to [WorldCups.ai](https://www.worldcups.ai) for a newer version, which does not allow commercial use.
- Results of West Germany and Germany are kept apart, as are the Soviet Union and Russia, and other countries that changed.
- Goals include extra time but not shootouts. A match decided on penalties shows as a draw here, with the shootout in its own column. Four matches in 1934 and 1938 were played again after a draw, and both games are here.
- Five names, such as Juanito and Oscar, belong to two scorers each. Use the player number to tell them apart.
