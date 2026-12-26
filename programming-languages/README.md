PLDB is a free database about programming languages, started by Breck Yunits. It gathers facts from Wikipedia, GitHub, older lists of languages and people who send in corrections. We kept the entries it tags first as a programming language. That leaves out file formats and markup, and also some well known names it puts in other groups, such as SQL and Scratch.

![The home page of PLDB](screenshot.png)

*Screenshot of [pldb.io](https://pldb.io/), taken 23 Dec 2026.*

## What it's good for

- How has the number of new languages changed since the 1950s?
- Look up when a language came out and who made it.

## Getting the data

- Hosted here: [every language](data/languages.csv) (0.3 MB), [by year](data/languages-by-year.csv) and [by five years](data/languages-by-five-years.csv).
- At the source: [PLDB](https://pldb.io/) has [one big file](https://pldb.io/csv.html) of about 5,200 languages, formats and notations with 400 columns.
- Licence: public domain, as PLDB says on [its about page](https://pldb.io/pages/about.html).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- No list has every language. This one has gaps, and early years rest on old surveys that may have looked harder than people do now.
- The years are sometimes a guess or differ from other sources.
- The country is known for three in four and the makers for three in ten. Some countries are doubtful: R is given as from the United States, though it began in New Zealand.
- 24 names appear twice. Most are different languages, but a few are the same one entered twice, so the total is slightly high.
- Most of the languages of 2015 to 2019 are little known: only 24 of the 418 have a page on Wikipedia or a count of projects. Before 1990 that was far more common. So the peak may partly show how the list was put together.
- After 2022 the list is thin: 10 languages for 2023, 11 for 2024, 7 for 2025 and 30 for 2026, which is not over.
- The numbers of projects on GitHub are old and too low by now. We blanked those of C++, C# and Q#, where the source had the number of C or Q.
