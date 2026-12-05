> A DataHub Commons entry: we describe and point to this dataset; Research Centre for Open Scholarly Metadata, University of Bologna maintains it.

OpenCitations publishes who-cites-whom for the scholarly literature as open data. It has two parts. The **Index** holds citation links between works, gathered from sources such as Crossref: about 2.56 billion citations in the July 2026 dump. **Meta** holds the bibliographic records behind them: over 147 million works, 422 million authors and 2.3 million venues in the June 2026 dump ([downloads](https://download.opencitations.net/)). It is run as community-guided open infrastructure by a research centre at the University of Bologna.

![OpenCitations data downloads page](screenshot.png)

*Screenshot of [download.opencitations.net](https://download.opencitations.net/), taken 28 Nov 2026.*

## What it's good for

- What cites a given paper (by DOI), and what does it cite?
- How many citations does a journal receive, and from which other journals?

## Getting the data

- Bulk dumps: [download.opencitations.net](https://download.opencitations.net/), hosted on Zenodo, Figshare and the Internet Archive. Index as CSV (about 36 GB zipped), N-Triples, Scholix or RDF; Meta as CSV (about 8.4 GB) or RDF.
- Cached here: [`data/citations-per-release.csv`](data/citations-per-release.csv), the citation count of each release since July 2018 (COCI to January 2023, then the Index), from [download.opencitations.net](https://download.opencitations.net/) and the [COCI release notes on Figshare](https://doi.org/10.6084/m9.figshare.6741422), collected 5 Dec 2026.
- API: [api.opencitations.net/index/v2](https://api.opencitations.net/index/v2). No key is needed, but an access token is encouraged.
- Licence: data CC0; website text and API docs CC BY 4.0.

## Caveats

- The API allows 180 requests a minute per IP address. Use the dumps for anything large.
- Coverage depends on the sources it ingests, so works from publishers that don't share references are missing.
