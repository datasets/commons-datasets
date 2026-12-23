Anyone who has learned to draw charts in R knows these diamonds. They come with ggplot2, the most used chart package for that language, whose manual uses them for example after example. They also hold a lesson: look only at the average price and a bad cut seems to be worth more.

![The page about this data in the ggplot2 manual](screenshot.png)

*Screenshot of [ggplot2.tidyverse.org](https://ggplot2.tidyverse.org/reference/diamonds.html), taken 23 Dec 2026.*

## What it's good for

- Learn to draw and read charts with many points.
- Learn why you should compare like with like.

## Getting the data

- Hosted here: [every diamond](data/diamonds-list.csv) (2.5 MB) and [the price by cut](data/price-by-cut.csv).
- At the source: it comes with the R package [ggplot2](https://ggplot2.tidyverse.org/reference/diamonds.html). The [file is on GitHub](https://github.com/tidyverse/ggplot2/blob/main/data-raw/diamonds.csv).
- Licence: [MIT](https://github.com/tidyverse/ggplot2/blob/main/LICENSE.md), like the rest of ggplot2. Copyright (c) 2025 ggplot2 core developer team.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The manual does not say when and where the prices are from. The person who made the list says he [took them from a diamond search site in February 2007](https://stat.ethz.ch/pipermail/r-help/2023-April/477276.html), so do not use them to value a stone.
- We left blank 35 lengths, widths and heights that were zero. Three more are far too big, such as a width of 59 mm.
- 146 rows repeat an earlier one.
- No diamond costs between $1,455 and $1,545. That gap is in the source.
- We gave some columns plainer names.
- There are none over $18,823, so the list seems to be cut off there.
