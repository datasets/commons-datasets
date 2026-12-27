OpenAlex is an open catalogue of scholarly works and everything around them: authors, institutions, journals and other sources, topics, funders and the citation links between works. It is the main open replacement for closed indexes such as Scopus and Web of Science. As of the 14 October 2026 release the full snapshot holds about 586 million records, including about 465 million works ([OpenAlex help](https://help.openalex.org/access/snapshot/)).

![OpenAlex snapshot documentation](screenshot.png)

*Screenshot of the [snapshot documentation](https://help.openalex.org/access/snapshot), taken 28 Nov 2026. openalex.org itself sends automated browsers to the API.*

## What it's good for

- How many open-access papers did a given university publish each year?
- Which topics in a field are cited most, and where do the citing papers come from?

## Getting the data

- Full snapshot: free, in the S3 bucket `openalex` under `data/`, no AWS account needed (`aws s3 sync --no-sign-request`). JSON Lines (about 755 GB compressed) or Parquet (about 800 GB). Released quarterly.
- Cached here: [`data/articles-per-year.csv`](data/articles-per-year.csv), OpenAlex articles per publication year from 1900 to 2025, from the [API](https://api.openalex.org/works?filter=type:article&group_by=publication_year) on 5 Dec 2026.
- API: [help.openalex.org/api](https://help.openalex.org/api/). It works without a key, but a free key raises the daily budget.
- Licence: CC0.

## Caveats

- The API has a daily budget and rate limits. Daily snapshots and sync filters are paid.
- The API leaves out about a third of the works by default: it counts about 300 million, against about 450 million when you ask for everything. Our articles per year use the default count, so they are lower than the snapshot would give.

