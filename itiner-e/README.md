We know the exact course of less than 3% of the Roman Empire's roads. Itiner-e is the most detailed open map of the roads of the Roman Empire. The team identified roads from archaeological and historical sources, located them on modern and historical maps and remote-sensing imagery, and digitised them segment by segment, with a certainty grade for each. The result comes to 299,000 km, against 189,000 km in the main dataset before it, and shows how little is certain: the exact course is known for only 2.7% of it. The dataset is described in [Scientific Data (2025)](https://www.nature.com/articles/s41597-025-06140-z) by de Soto, Pažout, Brughmans and colleagues, and the static 2024 version is on [Zenodo](https://zenodo.org/records/17122148).

![Itiner-e, the digital atlas of ancient roads](screenshot.png)

*Screenshot of [itiner-e.org](https://itiner-e.org/), taken 29 Nov 2026.*

## What it's good for

- How long did it take to travel between two Roman cities, and which routes did people use?
- How did the road network shape trade, administration or the spread of disease across the empire?

## Getting the data

- Hosted here: [every road segment](data/roads.csv) with its length and certainty (1 MB), [length by certainty](data/length-by-certainty.csv) and [points along the main roads](data/main-road-points.csv) for a quick map.
- Full shapes at the source ([Zenodo](https://zenodo.org/records/17122148)): GeoJSON (about 78 MB), GeoPackage (about 34 MB) and shapefile, plus a field description and bibliography.
- Explore online: [itiner-e.org](https://itiner-e.org/).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It is shown on the Zenodo page, and the paper is under it too. Credit de Soto, Pažout, Brughmans and colleagues (2025).

## Caveats

- Each road segment carries a certainty category. Most of the network is inferred, not known.
- Our tables were made on 23 Dec 2026 from the version on Zenodo. We don't maintain them: go to the source for updates and corrections. We left out some columns, such as notes on each road and the ancient lists of stops it is in.
- Only about one segment in five has a date or a builder, so this does not show how the network grew.
- Some of the gain in length comes from drawing the bends in roads that older maps showed as straight lines.
- "Certain" means placed to within about 50 m in mountains and 200 m on plains.
- The Zenodo version is a static 2024 snapshot. The online atlas may be newer.
- [NYT coverage, Dec 2025](https://www.nytimes.com/2025/12/09/science/archaeology-roman-empire-roads.html).

