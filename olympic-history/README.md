This is one of the most used sports datasets for learning data analysis. It has a row for each of the 136,000 athletes in each event they entered, from 1896 to 2016, with sex, age, height, weight, team, sport and medal. Randi Griffin collected it in 2018 from sports-reference.com, which had it from a group of Olympic historians who later launched [Olympedia](https://www.olympedia.org/).

![The copy in the TidyTuesday repository](screenshot.png)

*Screenshot of [github.com/rfordatascience/tidytuesday](https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-07-27), taken 23 Dec 2026.*

## What it's good for

- When did women get to compete in each sport, and in what numbers?
- How have athletes' ages, heights and weights changed, and how do they differ between sports?

## Getting the data

- Hosted here: counts only, without names. [Athletes at each Games](data/athletes-by-games.csv), [by sport](data/athletes-by-sport.csv), and [athletes and medals by country](data/athletes-and-medals-by-team.csv).
- At the source: [the Kaggle page](https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results) (may ask you to sign in), or [a direct CSV](https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2021/2021-07-27/olympics.csv) (36 MB) in [the TidyTuesday repository](https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-07-27).
- Licence: listed as CC0 on Kaggle, and TidyTuesday is CC0 too. The facts were collected from sports-reference.com, which has since closed its Olympics section, so we host only our own counts.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It stops at Rio 2016. For later Games use [Olympedia](https://www.olympedia.org/).
- It includes the 1906 Games in Athens, which the International Olympic Committee no longer counts, and early art competitions.
- The medal counts are ours, from the athletes in each event. Where one country won two medals of the same colour in one event, as happens with ties in gymnastics and swimming, we count one, so our totals can be slightly low. Medals for art are included, and a team from two countries gives a medal to each.
- Some former countries, such as the Soviet Union, West Germany and Yugoslavia, have their own codes. Others are listed under a later name, so Ceylon appears as Sri Lanka.
