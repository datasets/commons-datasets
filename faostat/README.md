The world grows more than a kilo of grain per person per day. FAOSTAT is the UN's database of food and farming: what every country grows and raises, what it trades, what food is available per person, land use, prices and agricultural emissions, mostly from 1961 onward. It is the standard source for global crop and livestock figures.

![FAOSTAT data domains](screenshot.png)

*Screenshot of [www.fao.org/faostat/en/#data](https://www.fao.org/faostat/en/#data), taken 29 Nov 2026.*

## What it's good for

- How has world wheat, rice and maize production changed since 1961?
- Which countries produce the most cassava, coffee or cocoa, and how has that shifted?

## Getting the data

- Browse and download by domain: [fao.org/faostat](https://www.fao.org/faostat/en/#data).
- Bulk files, one zip per domain: FAO's [list of bulk files](https://bulks-faostat.fao.org/production/datasets_E.json) gives the link for each of 69 domains (as of December 2026), for example [crops and livestock production](https://bulks-faostat.fao.org/production/Production_Crops_Livestock_E_All_Data_%28Normalized%29.zip) (about 34 MB).
- Cached here: [world cereal production by year](data/world-cereal-production.csv), 1961 to 2024 in million tonnes (item 1717 "Cereals, primary", World), taken from the crops and livestock bulk file on 5 Dec 2026.
- Licence: [CC BY 4.0](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) unless a dataset's metadata says otherwise. Cite the dataset, year and access date; do not imply FAO endorsement.

## Caveats

- Some figures come from third parties with their own terms; read each domain's metadata.
- Country figures are often FAO estimates where official data is missing (flagged in the data).

