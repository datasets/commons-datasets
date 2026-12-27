In 1990 homes in California's oldest neighbourhoods were worth over 40% more than the rest. Every beginner in machine learning meets this table sooner or later. Kelley Pace and Ronald Barry took it from the census of 1990 for a paper on a faster way to do statistics on places, with house values as the example, and the popular Python library scikit-learn uses it in its lessons. Each row is a block group, an area of usually 600 to 3,000 people.

![The page about this data in the scikit-learn manual](screenshot.png)

*Screenshot of [scikit-learn.org](https://scikit-learn.org/stable/datasets/real_world.html#california-housing-dataset), taken 23 Dec 2026.*

## What it's good for

- Learn to predict a price from several other numbers.
- See how much of the price of a home is down to its place.

## Getting the data

- Hosted here: [every area](data/areas.csv) (1 MB), [value by place](data/value-by-place.csv) and [value by income](data/value-by-income.csv).
- At the source: [scikit-learn](https://scikit-learn.org/stable/datasets/real_world.html#california-housing-dataset) loads it with one line of Python. The file sits on [Figshare](https://ndownloader.figshare.com/files/5976036), and was first in the StatLib archive.
- Licence: none is given, but the figures are from the US census, and works of the US government [have no copyright there](https://www.law.cornell.edu/uscode/text/17/105). Cite Pace and Barry (1997), Sparse Spatial Autoregressions.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Prices are of 1990 and tell you nothing about today.
- House values stop at $500,000. About 970 areas were above that limit and are shown as 500001, so their real value is unknown.
- It is not every area in the state. The authors left out those with a zero in any column.
- scikit-learn gives other columns: rooms, bedrooms and people for each household, and values in units of $100,000. This file has the totals.
- Some rows are odd: areas with a few households and many rooms are mostly holiday places, and a few have thousands of people in a handful of households, probably prisons and other institutions.
- The values are what owners said their home was worth, not sale prices.
