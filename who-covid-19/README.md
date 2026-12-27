China reported 40 million Covid cases in a single week of December 2022. The World Health Organization's COVID-19 dashboard publishes the cases and deaths that countries have reported to it since January 2020, for 240 countries, territories and areas. By the week ending 6 December 2026 the running totals stood at about 780 million confirmed cases and 7.1 million deaths. Weekly reports peaked at 44 million cases in the week to 25 December 2022 and at 104,000 deaths in the week to 24 January 2021. Of those 44 million cases, 40 million came from China alone. In October 2026 about 15,000 cases and 230 deaths were reported each week; by the week to 6 December that had risen to 77,000 cases, most of them from Brazil, and 380 deaths. WHO refreshes most files weekly and the deaths-by-age file monthly; the copies we checked were updated on 22 December 2026.

![WHO COVID-19 dashboard data page](screenshot.png)

*Screenshot of [data.who.int/dashboards/covid19/data](https://data.who.int/dashboards/covid19/data), taken 13 Dec 2026.*

## What it's good for

- How did reported COVID-19 deaths in a country rise and fall across the waves of 2020 to 2022, and how does it compare with its neighbours?
- Which countries still report COVID-19 cases, hospital admissions and deaths to WHO, and how have those numbers moved since 2024?

## Getting the data

Hosted here: [world cases and deaths by week](data/world-weekly.csv), summed from the weekly country file on 22 December 2026.

All files are plain CSV, linked from the [dashboard's data page](https://data.who.int/dashboards/covid19/data), with no account needed:

- [Weekly cases and deaths](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-data.csv) by country (4 MB): new and cumulative counts by date reported, one row per country per week.
- [Daily cases and deaths](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-daily-data.csv) (28 MB): the same at daily resolution, mostly useful for the early years.
- [Latest totals table](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-table-data.csv) (12 KB): cumulative and last-seven-day counts per country, with rates per 100,000 people.
- [Weekly hospital and ICU admissions](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-hosp-icu-data.csv) (3 MB) and [monthly deaths by age group](https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-monthly-death-by-age-data.csv) (3 MB), for the countries that report them.
- The same page also has vaccine uptake and vaccination-policy files, which stop at the third quarter of 2024.
- Licence: CC BY 4.0, under WHO's [terms and conditions](https://data.who.int/about/data/terms-and-conditions), which add an arbitration clause and ask users not to imply WHO endorsement.

## Caveats

- The files hosted here are a snapshot taken on 22 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- These are confirmed cases and deaths as countries reported them, so they depend on each country's testing and reporting. They are well below the true toll and are not comparable across countries without care.
- Reporting has thinned out. WHO stopped asking for daily reports in August 2023, and about 60 countries reported cases in November 2026, against 220 in mid-2022. Falling numbers since 2023 partly reflect fewer reports, not just less disease.
- Cases and deaths now come from different sets of countries. The United States has given no weekly case figure since May 2023 but supplies most of the deaths, 306 of the 380 in the week to 6 December 2026.
- One-week spikes can be paperwork. Of the 70,000 deaths in the week to 5 February 2023, 48,000 are China reporting a backlog. A few country weeks are negative because of corrections, and our world totals include them.
- In the latest totals table, ignore the rates per 100,000 in the Global row: they are far too high to be right.
- WHO revises past weeks as countries send corrections, so totals change between downloads.
- Cases and deaths are counted by date reported to WHO, not by date of infection or death; hospital and ICU figures are by date of admission.

