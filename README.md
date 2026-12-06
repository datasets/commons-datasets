# DataHub Commons datasets

Source for [datahub.io/commons](https://datahub.io/commons): one folder per Commons entry, each published to DataHub as a dataset in the `commons` publication.

A Commons entry describes and points to a dataset or catalogue that someone else maintains. We don't claim to own it. Core datasets, which we maintain, live at `datahub.io/core`. Collections, our written-up topic pages, live at `datahub.io/collections`. The model is set out in [core-commons-model.md](https://github.com/datasets/factory/blob/main/projects/datahub-programme-ltp/core-commons-model.md) (private).

## An entry

The full rules are in the "Commons entries" section of the DataPressr [page skill](https://github.com/datasets/datapressr/blob/main/docs/drafts/2026-12-04-page-skill-draft.md).

- `README.md` has no h1, because DataHub prints the title. It opens with a lede with a number and a date (no disclaimer line: who maintains the data goes in `datapackage.json` `sources` and `homepage`), then the screenshot with a dated caption, then "What it's good for", "Getting the data" and "Caveats".
- `datapackage.json` carries:
  - the name, a title (the dataset's own name, then what it is) and a two-sentence `description`;
  - `"image": "screenshot.png"`, which becomes the social card and the hero image;
  - licence, sources, and `resources` pointing at the source's files;
  - a `commons` block (`type`, `access`, `status`, `core`, `cached`, `checked`, `screenshot`).
- `screenshot.png` is a screenshot we took of the page where the data lives. Every entry has one.
- **Optional chart:** when the licence allows caching (CC0, CC BY, CC BY-SA, public domain), add a small cached headline series and one view.

## Publishing

`./publish.sh <name>...` links each folder to DataHub (`dh publish --github datasets/commons-datasets --subdir <name> -p commons`). After that, DataHub syncs on every push.

## Why one repo

Entries are light (a README, a `datapackage.json` and a screenshot), so one repo keeps fixes and bulk edits easy. One limit: DataHub currently adds one GitHub webhook for each linked dataset, and GitHub allows 20 per repo. Before this repo goes past about 15 entries, DataHub needs to share one webhook per repo (bead `datahub-next` "one webhook per repo"). An entry that grows its own data or refresh job moves to its own repo, as Core datasets have.
