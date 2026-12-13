The World Health Organization's COVID-19 dashboard publishes the cases and deaths that countries have reported to it since January 2020, for 240 countries, territories and areas. By the week ending 22 November 2026 the running totals stood at about 780 million confirmed cases and 7.1 million deaths. Weekly reports peaked at 44 million cases in the week to 25 December 2022 and at 104,000 deaths in the week to 24 January 2021. In October and November 2026, 15,000 to 30,000 cases and about 230 deaths were still being reported each week. WHO refreshes most files weekly and the deaths-by-age file monthly; the copies we checked were updated on 10 December 2026.

![WHO COVID-19 dashboard data page](screenshot.png)

*Screenshot of [data.who.int/dashboards/covid19/data](https://data.who.int/dashboards/covid19/data), taken 13 Dec 2026.*

## What it's good for

- How did reported COVID-19 deaths in a country rise and fall across the waves of 2020 to 2022, and how does it compare with its neighbours?
- Which countries still report COVID-19 cases, hospital admissions and deaths to WHO, and how have those numbers moved since 2024?

## Getting the data

All files are plain CSV, linked from the [dashboard's data page](https://data.who.int/dashboards/covid19/data), with no account needed:

- [Weekly cases and deaths](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-data.csv) by country (4 MB): new and cumulative counts by date reported, one row per country per week.
- [Daily cases and deaths](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-daily-data.csv) (27 MB): the same at daily resolution, mostly useful for the early years.
- [Latest totals table](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-table-data.csv) (12 KB): cumulative and last-seven-day counts per country, with rates per 100,000 people.
- [Weekly hospital and ICU admissions](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-hosp-icu-data.csv) (3 MB) and [monthly deaths by age group](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-monthly-death-by-age-data.csv) (3 MB), for the countries that report them.
- The same page also has vaccine uptake and vaccination-policy files, which stop at the third quarter of 2024.
- Licence: CC BY 4.0, under WHO's [terms and conditions](https://data.who.int/about/data/terms-and-conditions), which add an arbitration clause and ask users not to imply WHO endorsement.

## Caveats

- These are confirmed cases and deaths as countries reported them, so they depend on each country's testing and reporting. They are well below the true toll and are not comparable across countries without care.
- Reporting has thinned out. WHO stopped asking for daily reports in August 2023, and about 60 countries reported cases in November 2026, against 220 in mid-2022. Falling numbers since 2023 partly reflect fewer reports, not just less disease.
- WHO revises past weeks as countries send corrections, so totals change between downloads.
- Cases and deaths are counted by date reported to WHO, not by date of infection or death; hospital and ICU figures are by date of admission.

