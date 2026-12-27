Computer science now publishes more papers in five minutes than it did in the whole of 1944. dblp is the standard index of computer science publications: journal articles, conference papers and books, with their authors, venues and links to the full text. It started at the University of Trier with a focus on databases and logic programming (hence the name) and now covers all of computer science. Schloss Dagstuhl has run it since 2018. In December 2026 it listed about 9 million publications (our count from its [query service](https://sparql.dblp.org/)), up from 6.5 million in 2023 ([Dagstuhl](https://www.dagstuhl.de/en/dblp)). Author records are curated by hand, which makes dblp unusually good at telling people with the same name apart.

![dblp monthly snapshot releases on Dagstuhl's publishing site](screenshot.png)

*Screenshot of the [monthly snapshot release page](https://drops.dagstuhl.de/entities/collection/10.4230/dblp.xml), taken 28 Nov 2026. dblp.org itself blocks automated browsers.*

## What it's good for

- Who has a given researcher published with, and at which venues?
- How has the number of papers at a conference or in a subfield changed over the years?

## Getting the data

- Full dump: [dblp.org/xml/](https://dblp.org/xml/): `dblp.xml.gz` (about 1 GB compressed, updated continuously) plus its DTD.
- Citable monthly snapshots with DOIs: [drops.dagstuhl.de](https://drops.dagstuhl.de/entities/collection/10.4230/dblp.xml) (for example `10.4230/dblp.xml.2026-11-01`).
- Cached here: [`data/publications-per-year.csv`](data/publications-per-year.csv), dblp publications per year from 1936 to 2025, counted with the public [dblp SPARQL endpoint](https://sparql.dblp.org/) on 5 Dec 2026.
- Search API and web interface: [dblp.org](https://dblp.org/).
- Licence: CC0 1.0 since November 2019 (it was ODC-By 1.0 from 2011). dblp asks users to credit it and link to dblp.org, though CC0 doesn't require that.

## Caveats

- Computer science only, and metadata only: no abstracts and no citation links. For citations, see [OpenCitations](https://datahub.io/commons/opencitations) or [OpenAlex](https://datahub.io/commons/openalex).
- dblp.org blocks bots, so scripts should use the dumps.

