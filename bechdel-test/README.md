No two named women talk to each other in the first three Star Wars films, or in any of The Lord of the Rings trilogy. The Bechdel test comes from a comic strip that Alison Bechdel drew in 1985. A character says she only goes to a film if it has two women in it, who talk to each other, about something besides a man. In 2014 the news site FiveThirtyEight put together the verdicts of volunteers at bechdeltest.com and the budgets and takings of films. For films from 1990 on, it found that those which pass did not earn less for each dollar spent.

![The folder of this data on GitHub](screenshot.png)

*Screenshot of [github.com/fivethirtyeight/data](https://github.com/fivethirtyeight/data/tree/master/bechdel), taken 23 Dec 2026.*

## What it's good for

- Do films that pass cost less to make, and earn less?
- Why do films fail? Most often because the women never talk to each other.

## Getting the data

- Hosted here: [every film](data/films.csv) (0.2 MB), [the share that passes by period](data/pass-by-period.csv) and [the results](data/results.csv).
- At the source: [FiveThirtyEight on GitHub](https://github.com/fivethirtyeight/data/tree/master/bechdel). [bechdeltest.com](https://bechdeltest.com) has newer films and more of them.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as FiveThirtyEight says for all its data unless noted. Credit FiveThirtyEight.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It stops in 2013.
- These are films with a known budget that volunteers chose to rate, so they do not stand for all films.
- The test is a low bar and says little about one film. A film can fail with a strong heroine and pass with a chat about shoes.
- 142 films are marked doubtful. FiveThirtyEight's file counts them as a fail, and so do we. Its article counted them as a pass, which gives 53%.
- US takings are blank for 18 films and world takings for 11. We left out the column that shows where volunteers disagreed.
- bechdeltest.com itself gives its ratings under a licence that does not allow commercial use (CC BY-NC 3.0).
