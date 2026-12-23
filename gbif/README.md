The Global Biodiversity Information Facility is an international network, paid for by governments, that brings together records of where and when plants, animals and fungi were found. They come from museum drawers, scientific surveys and apps such as eBird and iNaturalist. Scientists use it to map where species live and how that is changing.

![GBIF snapshots in the AWS open data registry](screenshot.png)

*Screenshot of [registry.opendata.aws/gbif](https://registry.opendata.aws/gbif/), taken 23 Dec 2026.*

## What it's good for

- Where has this species been seen, and is its range moving?
- Which places and groups of species are poorly recorded?

## Getting the data

- Hosted here: counts of records [by group](data/records-by-group.csv), [by year](data/records-by-year.csv) and [by country](data/records-by-country.csv).
- At the source: [search and download](https://www.gbif.org/occurrence/search) (needs a free account), an open [API](https://techdocs.gbif.org/en/openapi/) that needs no account for searches, and [monthly snapshots](https://registry.opendata.aws/gbif/) in the cloud.
- Licence: each publisher picks CC0, CC BY or CC BY-NC, so check the records you use. Our files hold counts only. GBIF asks you to cite the DOI of your download.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The number of records shows where people look, not how much life there is. The United States has almost a third of all records.
- We left out about 140 million records that say a species was looked for and not found.
- The country file leaves out 53 million records with no country. The year file leaves out 175 million with no year and 16 million from before 1900.
- The same bird seen by two people is two records.
- Records from recent years arrive late, so 2026 is far from complete.
- Some museum records have rough or wrong places.
