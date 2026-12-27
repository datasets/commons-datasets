A child born in China is now less likely to die before the age of five than one born in the United States. The World Development Indicators (WDI) are the World Bank's main collection of country statistics: population, GDP, poverty, health, education, energy, emissions, trade, debt and more, gathered mostly from national statistical offices and international agencies and put on a common footing. The version the World Bank published on 16 December 2026 holds about 1,500 indicators (1,498 in its [API](https://api.worldbank.org/v2/source/2/indicator?format=json&per_page=1)) for 217 economies and more than 40 regional and income groups, yearly from 1960 to 2025.

![World Bank Data Catalog page for the World Development Indicators](screenshot.png)

*Screenshot of [the WDI page in the World Bank Data Catalog](https://datacatalog.worldbank.org/search/dataset/0037712/World-Development-Indicators), taken 13 Dec 2026.*

## What it's good for

- How have life expectancy, child mortality and income per head changed in a given country since 1960, and how does it compare with its region?
- Which countries have cut extreme poverty or carbon emissions per head fastest since 2000?

## Getting the data

- Hosted here, as a sample: [child mortality by country](data/child-mortality-by-country.csv), 1990 to 2024, from the API.
- The whole database in one [CSV zip](https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0095335/WDI_CSV_2026_12_16.zip) (about 280 MB, dated 16 Dec 2026): the main values file `WDICSV.csv` (about 200 MB, one row per country and indicator, one column per year) plus country and series metadata and footnotes. The same is in an [Excel zip](https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0095336/WDI_EXCEL_2026_12_16.zip) (about 80 MB). The file names change with each release; the [catalog page](https://datacatalog.worldbank.org/search/dataset/0037712/World-Development-Indicators) always links the latest.
- The [Indicators API](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation) needs no key; for example, [total population for every country](https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json).
- [DataBank](https://databank.worldbank.org/source/world-development-indicators) builds custom tables and charts in the browser, and the [WDI site](https://datatopics.worldbank.org/world-development-indicators/) explains the indicators by theme.
- Licence: [Creative Commons Attribution 4.0](https://datacatalog.worldbank.org/public-licenses), as stated on the catalog page.

## Caveats

- The file hosted here is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections. It holds one indicator only, from 1990, for the 196 countries that have figures.
- Recent years are patchy: many indicators lag by a year or more, and some countries report only every few years, so the latest column is often blank.
- Regional and income-group aggregates sit in the same files as countries; drop them before ranking countries.
- Some indicators come from third parties such as the IMF, WHO or UNESCO; check each indicator's source note. A handful on military spending come under SIPRI's own terms.

