The Academy has a searchable database of its awards, but no file to download. David V. Lu made one, and added the IMDb number of each film and person, so that two people with the same name are not mixed up.

![The oscar_data repository on GitHub](screenshot.png)

*Screenshot of [github.com/DLu/oscar_data](https://github.com/DLu/oscar_data), taken 23 Dec 2026.*

## What it's good for

- Who has been nominated most often without winning?
- How have the names and number of awards changed?

## Getting the data

- Hosted here: [every nomination](data/nominations.csv) (2.2 MB) and [wins by film](data/films.csv).
- At the source: [the file on GitHub](https://github.com/DLu/oscar_data), which also has the official words for honorary awards.
- For winners only, see [Academy Award winners](https://datahub.io/core/academy-award-winners) in our Core datasets.
- Licence: [BSD 2-Clause](LICENSE). You can use and change it if you keep the notice.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The year is that of the film. The ceremony usually comes early in the next year.
- About 90 rows are not official nominations, such as all 38 for 1928/29. The note says so. We count them in the list of films.
- Rules and awards changed a lot. In the early years one nomination could be for several films, and we count it for each of them.
- In many years up to 1966 some awards were split into colour and black-and-white, so there were more to win.
- One nomination of 1943 has a film without an IMDb number and is not in the list of films.
