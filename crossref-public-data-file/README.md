Ten million of the works published in 2025 have a Crossref record, five times as many as for 2000. Crossref is the organisation that gives most research papers their DOI, the permanent link you see on the first page. Once a year it puts every record it holds into one free file. The March 2026 file has nearly 180 million, and two in three records are journal articles.

![Crossref's page on its public data files](screenshot.png)

*Screenshot of [crossref.org](https://www.crossref.org/documentation/retrieve-metadata/bulk-downloads/), taken 1 Jan 2027.*

## What it's good for

- How fast is research publishing growing, and in which journals or countries' publishers?
- Who cites whom, across every field, without paying for a citation database?

## Getting the data

- Hosted here, counts only: [records by year](data/records-by-year.csv) and [by type](data/records-by-type.csv), from Crossref's public API.
- At the source: the [2026 public data file](https://doi.org/10.13003/nggf-vt1j), a torrent of 208 GB compressed, in JSON lines. It is also on Amazon S3, where the person downloading pays for the transfer. [Crossref's guide](https://www.crossref.org/documentation/retrieve-metadata/bulk-downloads/) explains both.
- Need only some records? Use the free [REST API](https://api.crossref.org), which has the same data and is up to date.
- Licence: Crossref [says](https://www.crossref.org/documentation/retrieve-metadata/) "almost all of the metadata we hold is reusable without restriction, with the exception of abstracts which are subject to publisher or author copyright", and that its facts are in the public domain (CC0). It also releases the counts it produces as public domain.

## Caveats

- Our copy is a snapshot taken on 1 Jan 2027. We don't maintain it: go to the source for updates and corrections.
- Our counts come from the API on that day, when it held 190.6 million records, so they are higher than the 2026 file gives.
- Growth in the chart is partly a matter of record keeping. Publishers add old papers over time, and datasets, preprints and peer reviews now get DOIs too.
- About 13 million records have no year of publication and are not in the yearly counts. A few have impossible years.
- Not every paper is here. Some publishers use other DOI agencies, and some use none.
- Don't unpack the whole file. Read it compressed, piece by piece.
