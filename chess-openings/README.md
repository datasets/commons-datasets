Chess players have names for thousands of ways to start a game. This is the list that Lichess, a free chess site, uses to tell you which opening you are playing. Each of its 3,900 lines has a name, a standard code and the moves that lead to it.

![The list on GitHub](screenshot.png)

*Screenshot of [github.com/lichess-org/chess-openings](https://github.com/lichess-org/chess-openings), taken 23 Dec 2026.*

## What it's good for

- Name the opening in a set of games, by matching the moves.
- Build an opening quiz or trainer.

## Getting the data

- Hosted here: [every opening](data/openings.csv) (0.6 MB) in one table, and [the families](data/families.csv).
- At the source: [the GitHub project](https://github.com/lichess-org/chess-openings), five text files, one for each letter of the codes, with a script that adds the positions.
- Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- There are 3,865 lines and 3,177 names. Some lines with the same name are longer versions of one another; others get to the same opening by a different order of moves.
- The King's Gambit and the Queen's Gambit are each split into accepted and declined. Put together, they still have fewer lines than the Sicilian.
- To name the opening of a game, look for the last position in it that is on the list. The same position can come up through other moves.
- Names are in American English, and other books may use other names.
- For games played with these openings, see the [Lichess games database](https://datahub.io/commons/lichess-database).
