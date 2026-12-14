The City of Helsinki's hourly bicycle counts start on 1 January 2014. The workbook checked on 14 December 2026 has 21 named counter columns. The columns identify individual locations, including separate counters for different sides of some bridges.

![Catalogue record for Number of cyclists in Helsinki](screenshot.png)

*Screenshot of the [European Data Portal catalogue record](https://data.europa.eu/data/datasets/06d0c180-01c4-468e-8df7-ebda51297284~~1?locale=en), taken 14 December 2026 (UTC).*

## What it's good for

- Compare commuting-hour and weekend patterns at individual counters with usable coverage.
- Build a daily coverage report before comparing totals across counters or months. Keep empty cells separate from stored numeric zeros.

## Getting the data

- Download the [hourly workbook](https://www.hel.fi/static/avoindata/kymp/Helsingin_pyorailijamaarat.xlsx) directly from the City of Helsinki. The workbook was about 12.1 MB when checked. The [Avoindata.fi record](https://avoindata.suomi.fi/data/en_GB/dataset/helsingin-pyorailijamaarat) describes the hourly file and links to a separate annual sample-count dataset.
- For a reproducible example, [the May–June 2026 coverage exercise](https://spreadsheettoapp.ai/case-studies/helsinki-cycle-coverage#reproduce) provides a 1,281-row daily CSV, its Frictionless schema and the conversion script. It retains the workbook column and source row range for each result. The exercise is an independent derivative by Zuch Huang, developer at Spreadsheet to App.
- **Licence:** CC BY 4.0. Attribute the City of Helsinki Urban Environment Division for the source data and document any transformations.

## Caveats

- The catalogue documents counter outages, including construction-related interruptions affecting the Opera and the western side of Pitkäsilta in June 2026. A stored zero during an outage cannot establish that no cyclists passed.
- On 12 June 2026 the sampled workbook has 24 blank hourly cells on the eastern side of Pitkäsilta and 24 stored zeros on the western side. A daily sum that turns blanks into zeros erases that difference.
- Treat the hourly workbook as a changing source and record the version or download date used for an analysis.
