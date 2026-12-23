The World Atlas of Language Structures is a database of how languages work, put together by 55 authors from grammars and other descriptions. For each of 192 features, such as word order, the number of genders or whether there are tones, it says which type each language belongs to. It covers 2,660 languages, though only some of them for any one feature.

![WALS Online home page](screenshot.png)

*Screenshot of [wals.info](https://wals.info/), taken 23 Dec 2026.*

## What it's good for

- Which word orders, sounds or grammatical patterns are common around the world, and which are rare?
- Do languages that share one feature tend to share another, and is that because of family or neighbourhood?

## Getting the data

- Hosted here: [every value](data/values.csv) (2 MB), [the languages](data/languages.csv), [the features](data/features.csv) and [languages by word order](data/word-order.csv).
- At the source: [the CLDF dataset on GitHub](https://github.com/cldf-datasets/wals), which adds the references and examples behind each value, and [maps and chapters on wals.info](https://wals.info/chapter).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Dryer, Matthew S. and Haspelmath, Martin (eds.) 2013, WALS Online ([version 2020.6](https://doi.org/10.5281/zenodo.23010827)).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Our copy leaves out the references, comments and examples for each value, and the marks for the 100 and 200 languages that WALS picked as balanced samples.
- Most cells are empty: the average feature covers about 400 languages, so two features can rarely be compared across all of them.
- The languages are not a random sample. Related languages share features, so count families as well as languages before calling something universal.
- The website is finished and no longer updated. The data on GitHub still gets small corrections.
