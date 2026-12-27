R's example datasets cover Prussian soldiers kicked to death by horses three times over. Rdatasets, kept by Vincent Arel-Bundock, takes the example datasets that ship with R and its add-on packages and puts each one on the web as a plain CSV with its documentation page. As of its last update in June 2026 it held 3,648 datasets from 104 R packages ([index](https://vincentarelbundock.github.io/Rdatasets/datasets.csv)): classics from R's own `datasets` package such as `airquality`, `mtcars` and `AirPassengers`, alongside larger collections from agridat (391 datasets, the most of any package), openintro (242), Stat2Data (211), Ecdat, fivethirtyeight, DAAG and wooldridge. Its aim is to make these data usable for teaching and software testing without needing R.

![Rdatasets list of available datasets](screenshot.png)

*Screenshot of [the Rdatasets list of available datasets](https://vincentarelbundock.github.io/Rdatasets/articles/data.html), taken 9 Dec 2026.*

## What it's good for

- Which small, well-known dataset can I use to teach or test a regression, a time series model or a survival analysis, in Python or a spreadsheet as well as R?
- What does a dataset cited in a textbook (Wooldridge, ISLR, OpenIntro) actually contain, and where is its codebook?

## Getting the data

- Hosted here: [datasets by package](data/datasets-by-package.csv), counted from the index. We don't host the datasets, because their licences differ.
- [datasets.csv](https://vincentarelbundock.github.io/Rdatasets/datasets.csv) (about 870 KB): the index, one row per dataset with its package, name, title, row and column counts, and links to its CSV and documentation page.
- [Searchable list](https://vincentarelbundock.github.io/Rdatasets/articles/data.html) of all datasets on the website.
- Each dataset is at a stable address, `csv/<package>/<item>.csv`, with Parquet at `parquet/<package>/<item>.parquet` and docs at `doc/<package>/<item>.html`; for example [AirPassengers.csv](https://vincentarelbundock.github.io/Rdatasets/csv/datasets/AirPassengers.csv). For an item with brackets in its name, take the exact link from the index. Most are small: the median dataset has 150 rows, the largest about 1.4 million.
- In Python, statsmodels loads any of them with [`get_rdataset`](https://www.statsmodels.org/stable/datasets/index.html).
- Everything, with the scripts that build it, is in the [GitHub repository](https://github.com/vincentarelbundock/Rdatasets).
- Licence: there is no single licence for the data. The [site](https://vincentarelbundock.github.io/Rdatasets/) says the code is GPL-3 and the copied R documentation is believed to be GPL, but that the maintainer could not find a definitive licence for the data themselves; he understands them to be free to redistribute and removes any dataset on request.

## Caveats

- The files hosted here are a snapshot taken on 23 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- The count is of entries. Some datasets appear more than once, because several packages carry copies.
- Check each dataset's licence at its source: its documentation page names the original package and, usually, the study or book it came from, and terms differ from package to package.
- It is a copy: datasets are refreshed from CRAN packages from time to time, so a package's latest version may differ.
- Many are teaching extracts or samples of larger sources, not the full original data.

