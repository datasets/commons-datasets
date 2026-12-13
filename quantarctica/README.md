Quantarctica is a free, ready-made GIS for Antarctica: a single download that opens in the free QGIS software with maps of the continent, the Southern Ocean and the subantarctic islands already styled and layered. It is made by the Norwegian Polar Institute (NPI) with researchers abroad. Version 4, published on 28 October 2026 and the first major update since version 3 in 2017, holds nearly 640 data layers across nine scientific themes, from the atmosphere and biology to geophysics and the social sciences, plus terrain models of the ice surface and the rock beneath, satellite imagery and basemaps.

![NPI data catalogue page for Quantarctica Version 4](screenshot.png)

*Screenshot of [data.npolar.no/dataset/1da42c46-3e57-4b5e-aac5-f70e82194ddc](https://data.npolar.no/dataset/1da42c46-3e57-4b5e-aac5-f70e82194ddc), taken 13 Dec 2026.*

## What it's good for

- Where are the research stations operating today, and what lies around them?
- How high is the ice surface, and how deep is the rock beneath it, along a planned field traverse or flight line?

## Getting the data

- The whole package is one zip of about 10 GB from the [NPI data catalogue](https://doi.org/10.21334/NPOLAR.2026.1DA42C46) ([direct file](https://api.npolar.no/dataset/1da42c46-3e57-4b5e-aac5-f70e82194ddc/attachment/d28c9a82-921b-4c87-82b6-102e1f87a994/_blob)). The Polar Geospatial Center at the University of Minnesota keeps a [mirror](https://data.pgc.umn.edu/gis/packages/quantarctica/), with a Quantarctica4.zip dated 30 Oct 2026.
- Unzip and open the project file in QGIS; the package is built for QGIS 3.44. The layers inside are ordinary GeoTIFF, JPEG2000 and Shapefile files, so they also work in other GIS software.
- Version 3 (about 6 GB) is still offered at [media.npolar.no](https://media.npolar.no/download/quantarctica/).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Quantarctica and the original source of each layer you use; the citation is on the [catalogue page](https://doi.org/10.21334/NPOLAR.2026.1DA42C46).

## Caveats

- It is a curated collection of other people's data, not a new survey: each layer is only as current and accurate as its source, and the sources span 1975 to 2026.
- The NPI file and the PGC mirror differ slightly in size (10,283 million and 10,402 million bytes on 13 Dec 2026), so check which copy you have if exact reproducibility matters.

