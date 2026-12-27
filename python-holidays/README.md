Nepal has 32 public holidays in 2027 and Ukraine, under martial law, has none. holidays is a free, open-source Python library that works out public holiday dates. Release 0.111, of [15 December 2026](https://pypi.org/project/holidays/0.111/), covers [250 countries and territories](https://holidays.readthedocs.io/en/latest/#available-countries) and [51 financial markets](https://holidays.readthedocs.io/en/latest/#available-financial-markets), such as the New York Stock Exchange. By our count of its source code, 39 of those countries also carry their own states, provinces or regions, 660 codes in all, so you can ask for Bavaria or Puerto Rico rather than just Germany or the US. Many countries also have extra categories such as bank, school, government or religious holidays, and holiday names in several languages. It is run by the [Vacanza](https://github.com/vacanza/holidays) team and volunteer contributors, ships a new release about every two weeks, and was downloaded about [31 million times in the past month](https://pypistats.org/packages/holidays).

![holidays documentation: Available Countries table](screenshot.png)

*Screenshot of the [Available Countries](https://holidays.readthedocs.io/en/latest/#available-countries) table in the holidays documentation, taken 9 Dec 2026.*

## What it's good for

- Which days are public holidays in each Australian state in 2027, so a payroll system can count working days correctly?
- On which days next year are the London and New York stock exchanges closed?

## Getting the data

- Hosted here: [every national public holiday in 2027](data/public-holidays-2027.csv) and [the number by country](data/holidays-by-country-2027.csv), worked out with version 0.111.
- Python: `pip install holidays` ([PyPI](https://pypi.org/project/holidays/), 2.1 MB wheel, Python 3.11 or later). Dates are computed from rules for any year you ask for, for example `holidays.country_holidays("US", subdiv="PR", years=2027)`.
- Calendar files: the [Download Holiday Calendars](https://holidays.readthedocs.io/en/latest/downloads/) page gives `.ics` files by country or subdivision, market, language and category for 2015 to 2035; the bundled `holidays-ics` command-line tool makes files for other years.
- Source: [github.com/vacanza/holidays](https://github.com/vacanza/holidays), with each release's code on its [releases page](https://github.com/vacanza/holidays/releases).
- Not using Python? [Nager.Date](https://date.nager.at/) is a separate open-source project (MIT) with a free JSON API, for example [date.nager.at/api/v3/PublicHolidays/2027/GB](https://date.nager.at/api/v3/PublicHolidays/2027/GB); it lists [204 countries](https://date.nager.at/api/v3/AvailableCountries) as of 9 Dec 2026.
- Licence: MIT, covering the code and the holiday rules in it.

## Caveats

- The files hosted here are a snapshot taken on 22 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- The counts are not always days off work. In China, five of the 18 weekday holidays are repaid by working at a weekend; in Nepal some are for women or for certain districts only; in Iran the weekend is Friday, as it is Friday and Saturday in Egypt, Saudi Arabia and about 17 others. China, Nepal and Iran are off the chart for this reason. Ukraine shows none because the library lists no days off there under martial law.
- The US count includes Friday 31 December 2027, taken in place of New Year's Day 2028. India's 12 includes one day (Ambedkar's birthday, 14 April) that press copies of the 2027 government list leave out.
- It is a library, not a fixed table: dates come from rules written by contributors, so check them against official announcements where it matters.
- Holidays fixed by lunar sighting or announced late, such as Eid in many countries, are computed ahead of time and usually marked "(estimated)" in their names. One-off holidays appear only after someone adds them, so keep the package up to date.
- Coverage of subdivisions and extra categories varies widely: many countries have national holidays only.

