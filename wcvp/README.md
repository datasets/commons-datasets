The World Checklist of Vascular Plants is Kew's list of every known plant with veins to carry water: flowering plants, conifers, ferns and their relatives, but not mosses. It covers 1.4 million published plant names, showing which are accepted and which are synonyms, and says where in the world each species grows. More than half of all species are found in only one of its 368 areas. It is the data behind [Plants of the World Online](https://powo.science.kew.org/).

![Kew's download folder for the checklist](screenshot.png)

*Screenshot of [sftp.kew.org](https://sftp.kew.org/pub/data-repositories/WCVP/), taken 23 Dec 2026.*

## What it's good for

- Which plant species are native to a place, and which grow nowhere else?
- Is this plant name the accepted one, and if not, what is?

## Getting the data

- Hosted here: [species in each family](data/species-by-family.csv) and [species in each part of the world](data/species-by-area.csv).
- At the source: [wcvp.zip](https://sftp.kew.org/pub/data-repositories/WCVP/wcvp.zip) (88 MB), with every name (301 MB unpacked) and every place (142 MB). The files are split by `|`, not commas.
- Licence: [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), as stated in the file that comes with the data. Credit Govaerts R (ed.) 2026, WCVP, Royal Botanic Gardens, Kew.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Our counts leave out about 7,700 hybrids. The file by area also leaves out places where a species has died out or is only doubtfully recorded, but the 358,000 total includes about 800 species recorded as extinct everywhere they grew.
- Big countries are split into parts, so don't compare a part of China or Brazil with the whole of Colombia.
- Botanists disagree about what counts as a species, and the list changes as they revise it. This is version 16, from June 2026.
- The year in Kew's own file of names is when the current name was published, which can be long after the plant was first described.
