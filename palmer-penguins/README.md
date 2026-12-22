Three species, 344 birds, four body measurements: Palmer Penguins is a small, friendly dataset made as an alternative to [Iris](https://datahub.io/commons/iris) for teaching statistics and machine learning. Kristen Gorman and colleagues measured the birds in 2007 to 2009 near Palmer Station in Antarctica, and Allison Horst, Alison Hill and Gorman packaged the data for teaching.

![The palmerpenguins site](screenshot.png)

*Screenshot of [allisonhorst.github.io/palmerpenguins](https://allisonhorst.github.io/palmerpenguins/), taken 22 Dec 2026.*

## What it's good for

- Can you tell a penguin's species from its bill and flippers alone?
- Teaching: scatter plots, classification, missing values and Simpson's paradox, all in one small table.

## Getting the data

- Hosted here: [penguins.csv](data/penguins.csv) (15 KB).
- In R: `install.packages("palmerpenguins")`.
- [Raw study data](https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins_raw.csv), with nesting dates and isotope values.
- Licence: [CC0 1.0](https://allisonhorst.github.io/palmerpenguins/LICENSE.html). To cite the study: Gorman KB, Williams TD, Fraser WR (2014), [PLOS ONE 9(3): e90081](https://doi.org/10.1371/journal.pone.0090081).

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Two birds have no measurements, and 11 have no recorded sex. Those cells are empty here and `NA` in the source.
- Breeding adults on three islands near one research station, over three seasons. It says nothing about penguin numbers or trends.
