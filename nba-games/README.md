FiveThirtyEight gave every basketball team a rating that goes up when it wins and down when it loses, and more so when the result is a surprise. To do it they needed every game since the league began in 1946. The method, called Elo, comes from chess.

![The folder of this data on GitHub](screenshot.png)

*Screenshot of [github.com/fivethirtyeight/data](https://github.com/fivethirtyeight/data/tree/master/nba-elo), taken 23 Dec 2026.*

## What it's good for

- Which team tops all 69 seasons? The 1996 Chicago Bulls, with the 2015 Golden State Warriors next.
- How much does it help to play at home?

## Getting the data

- Hosted here: [every game](data/games.csv) (4 MB) and [points and home wins by season](data/seasons.csv).
- At the source: [FiveThirtyEight on GitHub](https://github.com/fivethirtyeight/data/tree/master/nba-elo), with the ratings after each game and more columns.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as FiveThirtyEight says for all its data unless noted. Credit FiveThirtyEight. The results come from Basketball-Reference.com.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It stops with the finals of June 2015, and the source is no longer updated.
- In the 1950s and 1960s up to three in ten "home" games were played in another city, as the notes show. So the home wins of those years look lower than they were.
- Teams have the name of the club as it is now or was last, so the Lakers of Minneapolis are down as Lakers, and the Charlotte Hornets of 1989 to 2002 as Pelicans.
- The ABA ran from 1967 to 1976 and then partly joined the NBA. The list by season has only the NBA.
- We round ratings and chances to whole numbers.
