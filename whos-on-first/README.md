Who's On First is an open gazetteer: a list of the world's places, from continents and countries down to towns, neighbourhoods and postcodes, each with a permanent ID, a boundary or point, names in many languages and its place in the hierarchy above it. On 18 December 2026 its Spelunker browser counted about 5 million localities and 4.5 million postcodes among more than 10 million places. The data is still edited, and Geocode Earth builds and hosts the downloads; the latest global build is dated 4 November 2026.

![Geocode Earth's Who's On First download page, listing the planet-wide SQLite files and their sizes](screenshot.png)

*Screenshot of [geocode.earth/data/whosonfirst/combined](https://geocode.earth/data/whosonfirst/combined/), taken 18 Dec 2026.*

## What it's good for

- Which neighbourhood, city, county and country is this point in? Each record lists its parents, so one lookup answers all of them.
- How do the IDs of one place match up across Wikidata, GeoNames, OpenStreetMap and others? Records carry these cross-references (concordances).

## Getting the data

- Planet-wide downloads are on Geocode Earth's [combined downloads page](https://geocode.earth/data/whosonfirst/combined/): administrative places as one SQLite database ([admin, about 8 GB](https://data.geocode.earth/wof/dist/sqlite/whosonfirst-data-admin-latest.db.bz2) compressed, 39 GB unpacked, 4 Nov 2026) and postcodes ([about 3.6 GB](https://data.geocode.earth/wof/dist/sqlite/whosonfirst-data-postalcode-latest.db.bz2)), also as raw GeoJSON bundles and spatial databases.
- [Per-country downloads](https://geocode.earth/data/whosonfirst/) come as SQLite, shapefiles and bundles, much smaller and easier to start with.
- Each record is a GeoJSON file in a per-country repository in the [whosonfirst-data](https://github.com/whosonfirst-data) GitHub organisation, the source the downloads are built from.
- Licence: the project [says](https://whosonfirst.org/what/) that "at its most restrictive, data is published under a Creative Commons By-Attribution license", and under CC0 where possible. It is "both an original work and a modification of existing open data", and each source keeps its licence, listed on the [licences page](https://whosonfirst.org/docs/licenses/). The project says "crediting Who's On First is recommended and linking back to the License is required"; some sources, such as GeoNames and Quattroshapes (CC BY), require attribution.

## Caveats

- Detail varies a lot by country, because records come from many sources of different dates. Boundaries are not official legal boundaries.
- The Parquet downloads on the same page date from 2024 and 2025; use the SQLite or bundle files for current data.
- Many postcode records are historic, with an end date (old UK postcodes, for example), so the postcode count is larger than the number in use today.
