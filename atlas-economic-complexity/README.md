> A DataHub Commons entry: we describe and point to this dataset; Growth Lab, Harvard University maintains it.

Harvard's Growth Lab cleans the UN's raw trade records (where exporters' and importers' reports often disagree) into one consistent picture of who sells what to whom: over 6,000 products across 250 countries and territories, from 1995. It adds its own measures of economic complexity, which rank countries by how diverse and sophisticated their exports are. The data is on Harvard Dataverse (version 18, April 2026).

![Atlas of Economic Complexity data downloads](screenshot.png)

*Screenshot of [atlas.hks.harvard.edu/data-downloads](https://atlas.hks.harvard.edu/data-downloads), taken 29 Nov 2026.*

## What it's good for

- What did Brazil export in 2020, product by product, and to whom?
- Which countries have become more economically complex since 2000?

## Getting the data

- Data downloads: [atlas.hks.harvard.edu/data-downloads](https://atlas.hks.harvard.edu/data-downloads), by classification (HS 1992, HS 2012, SITC) and level of detail.
- Archive with DOIs: [Harvard Dataverse](https://doi.org/10.7910/DVN/T4CHWJ). Files range from 31 MB to several GB.
- Cached here: [world goods exports by year](data/world-goods-exports.csv), 1995 to 2024 in billion current US dollars, summed from the Growth Lab's `hs92_product_year_1.csv` on [Dataverse](https://doi.org/10.7910/DVN/T4CHWJ) on 5 Dec 2026.
- Licence: CC0 on Dataverse. The Atlas asks you to cite it and the underlying data sources.

## Caveats

- Figures differ a little between classifications and from the Atlas website, which is refreshed at different times.
- The most detailed (6-digit) product data is the least reliable.
