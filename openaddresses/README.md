In December 2026 this free world address book had more addresses for Estonia than for all of Russia. OpenAddresses is a free collection of street addresses with map coordinates, gathered from thousands of official sources such as city, county and national address registers. On 23 December 2026 it held about 850 million address points in 73 countries and territories, along with building outlines, land parcels and street centrelines, from about 3,300 sources in all. Many addresses appear in more than one source. The United States has the most, about 290 million with repeats. The downloads are rebuilt weekly.

![The OpenAddresses batch data page, listing downloadable collections and their sizes](screenshot.png)

*Screenshot of [batch.openaddresses.io/data](https://batch.openaddresses.io/data), taken 18 Dec 2026.*

## What it's good for

- Where exactly is 12 Main Street? Turning addresses into coordinates (geocoding) without paying for a commercial service.
- How many homes and businesses sit inside a flood zone, a school district or a new broadband area?

## Getting the data

- Hosted here: [address points by country](data/address-points-by-country.csv) and [every layer in the index](data/layers.csv) (0.3 MB). They hold names, counts and dates from the index, not the addresses, so the licences of the sources don't apply to them.
- The [data page](https://batch.openaddresses.io/data) offers ready-made collections, rebuilt each week: Global (about 79 GB zipped, 21 Dec 2026), four US regions and Canada, plus a download for each source. Files are GeoJSON, one feature per address with number, street, unit, city, postcode and coordinates.
- Downloads need a free account ([register](https://batch.openaddresses.io/register)); OpenAddresses says this keeps the cost of downloads down and prevents abuse. A deduplicated "processed" version of each collection is also offered.
- The list of sources, with each one's layer, feature count, size and last update, is open as JSON at [api/data](https://batch.openaddresses.io/api/data) (about 1.5 MB).
- The origin and licence of most sources are recorded in a file for each in the [sources folder](https://github.com/openaddresses/openaddresses/tree/master/sources) on GitHub, released under CC0. About 440 older sources still in the index no longer have one.
- Licence: there is no single licence. OpenAddresses says its output "is not relicensed from the original sources. Individual sources will have their own licenses", and it summarises each source's licence in that source's file. The project describes all data as openly licensed, most needing only attribution.

## Caveats

- The files hosted here are a snapshot taken on 23 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- Repeats are large and uneven, so don't rank countries by these counts. France has one national layer of 26 million points and 106 local ones that add up to the same again. Spain, Belgium, Japan, Canada and Florida overlap too.
- Check the licence of each source you use: some require attribution or share-alike, and the collections mix them.
- Coverage is patchy: strong in North America and much of Europe, thin or absent in most of Africa and much of Asia. Sources overlap, and on 18 Dec 2026 the site flagged about 1,200 of its 3,300 sources as needing attention, so some are stale.
