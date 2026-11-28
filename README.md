# DataHub Commons entries

Source for [datahub.io/commons](https://datahub.io/commons): one folder per Commons entry, each published to DataHub as a dataset in the `commons` publication.

A Commons entry describes and points to a dataset or catalogue that someone else maintains. We don't claim to own it. Core datasets, which we maintain, live at `datahub.io/core`. Collections, our written-up topic pages, live at `datahub.io/collections`. The model is set out in [core-commons-model.md](https://github.com/datasets/factory/blob/main/projects/datahub-programme-ltp/core-commons-model.md) (private).

## An entry

- `README.md`: what it is, a screenshot, what it's good for, how to get the data, caveats.
- `datapackage.json`: name, title, homepage, licence, sources, and `resources` pointing at the source's files (remote URLs). The `commons` block holds `type` (dataset | catalogue), `access`, `status` (stub | curated), `core`, `cached` and `checked`.
- `screenshot.png`: a screenshot we took of the page where the data lives.

## Publishing

`./publish.sh <name>...` links each folder to DataHub (`dh publish --github datasets/commons-entries --subdir <name> -p commons`). After that, DataHub syncs on every push.
