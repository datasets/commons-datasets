Microsoft's Global ML Building Footprints is an open map of the outline of every building its models could find in Bing Maps aerial and satellite imagery, about 1.4 billion of them worldwide. Each building is a polygon, and many carry an estimated height and a confidence score. Microsoft has updated it in batches since 2022, merging in earlier country releases such as its US footprints; the latest update, on 12 November 2026, covers 225 countries and territories in about 30,000 map tiles.

![The GlobalMLBuildingFootprints repository on GitHub](screenshot.png)

*Screenshot of [github.com/microsoft/GlobalMLBuildingFootprints](https://github.com/microsoft/GlobalMLBuildingFootprints), taken 13 Dec 2026.*

## What it's good for

- How many buildings are there in a district, and how densely is it built up, where official maps or OpenStreetMap are thin?
- Which buildings sit in a flood zone or near a fault line, for disaster planning and damage estimates?

## Getting the data

- Start with [dataset-links.csv](https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv) (about 6 MB): one row per tile with the country or region, its quadkey, the file URL, size and upload date. The 12 Nov 2026 index lists 30,108 tiles, about 116 GB compressed in all, from under a kilobyte to about 300 MB each. The United States, Russia and Canada have the most tiles.
- Each tile is a gzipped file of line-delimited GeoJSON, one building per line with `height` and `confidence` properties (null where not measured). The files end `.csv.gz` despite holding GeoJSON; the repo's [make-gis-friendly.py](https://github.com/microsoft/GlobalMLBuildingFootprints/blob/main/scripts/make-gis-friendly.py) shows how to convert them for QGIS or ArcGIS.
- Coverage maps as GeoJSON: [regions included](https://minedbuildings.z5.web.core.windows.net/global-buildings/buildings-coverage.geojson) (about 80 MB) and [buildings with heights](https://minedbuildings.z5.web.core.windows.net/global-buildings/buildings-with-height-coverage.geojson).
- The [repository README](https://github.com/microsoft/GlobalMLBuildingFootprints) logs every update, the method and accuracy figures by region.
- Licence: [CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/), which allows use, change and sharing with the licence text kept.

## Caveats

- These are machine detections, not surveys. Microsoft reports a false-positive rate of about 1% for its North American release, but quality varies by place, terrain and imagery date. Check locally before using it, and follow the [OSM import guidelines](https://wiki.openstreetmap.org/wiki/Import/Guidelines) before adding any of it to OpenStreetMap.
- The index moves with each update: files live under a dated path, and the host has changed twice, so link to a dated `dataset-links.csv` rather than assume old URLs still hold the latest data.
- Older copies are earlier releases under ODbL, the licence Microsoft used before: the [Planetary Computer](https://planetarycomputer.microsoft.com/dataset/ms-buildings) collection (described there as 999 million buildings) and GeoArrow's [US building points](https://geoarrow.org/data), a point-per-building repackaging of the 2018 [US Building Footprints](https://github.com/microsoft/USBuildingFootprints) without Alaska or Hawaii.

