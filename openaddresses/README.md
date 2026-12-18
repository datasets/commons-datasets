OpenAddresses is a free collection of street addresses with map coordinates, gathered from thousands of official sources such as city, county and national address registers. On 18 December 2026 it held about 840 million address points (some appear in more than one source) from about 3,300 sources in 73 countries, along with building outlines, land parcels and street centrelines. The United States has the most, about 285 million, followed by Brazil, France, Japan and Canada. Every source is rerun each week and the downloads are rebuilt weekly.

![The OpenAddresses batch data page, listing downloadable collections and their sizes](screenshot.png)

*Screenshot of [batch.openaddresses.io/data](https://batch.openaddresses.io/data), taken 18 Dec 2026.*

## What it's good for

- Where exactly is 12 Main Street? Turning addresses into coordinates (geocoding) without paying for a commercial service.
- How many homes and businesses sit inside a flood zone, a school district or a new broadband area?

## Getting the data

- The [data page](https://batch.openaddresses.io/data) offers ready-made collections, rebuilt each week: Global (about 73 GB zipped, 14 Dec 2026), four US regions and Canada, plus a download for each source. Files are GeoJSON, one feature per address with number, street, unit, city, postcode and coordinates.
- Downloads need a free account ([register](https://batch.openaddresses.io/register)); OpenAddresses says this keeps its storage bills down. A deduplicated "processed" version of each collection is also offered.
- The list of sources, with each one's layer, feature count, size and last update, is open as JSON at [api/data](https://batch.openaddresses.io/api/data) (about 1.5 MB).
- Each source's origin and licence are recorded in its file in the [sources folder](https://github.com/openaddresses/openaddresses/tree/master/sources) on GitHub, released under CC0.
- Licence: there is no single licence. OpenAddresses says its output "is not relicensed from the original sources. Individual sources will have their own licenses", and it summarises each source's licence in that source's file. The project describes all data as openly licensed, most needing only attribution.

## Caveats

- Check the licence of each source you use: some require attribution or share-alike, and the collections mix them.
- Coverage is patchy: strong in North America and much of Europe, thin or absent in most of Africa and much of Asia. Sources overlap, and on 18 Dec 2026 the site flagged about 1,200 of its 3,300 sources as needing attention, so some are stale.
