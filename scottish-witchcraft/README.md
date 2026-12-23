Between 1563 and 1736 witchcraft was a crime in Scotland, and could be punished with death. In a project at the University of Edinburgh four historians went through court, church and government records and listed everyone they could find who was accused. They count 3,837, of whom about 3,200 have a name. They were mostly ordinary women, and for most of them nothing is known but a name, a place and a year.

![The page of the dataset at the University of Edinburgh](screenshot.png)

*Screenshot of [datashare.ed.ac.uk](https://doi.org/10.7488/ds/100), taken 23 Dec 2026.*

## What it's good for

- Where and when did panics break out?
- Look up a village or a surname.

## Getting the data

- Hosted here: [everyone whose name is known](data/accused.csv) (0.4 MB), [cases by year](data/cases-by-year.csv) and [accused by county](data/accused-by-county.csv).
- At the source: [Edinburgh DataShare](https://doi.org/10.7488/ds/100), with 38 tables on trials, torture, confessions, the devil and fairies, and a long guide. The [website](https://witches.hca.ed.ac.uk/) has a search and an introduction for general readers.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Goodare, Yeoman, Martin and Miller (2010), Survey of Scottish Witchcraft, 1563-1736.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- We know the sentence of only about 300 people. Two in three of those were to be executed, but the authors warn that these cases are not typical, so nobody knows the share for all.
- Many records are lost, above all those of local courts. Low years can be years with poor records. The team read church minutes only for the known panic years, which may add a little to the peaks.
- Names come from old handwriting and the same person can be in it twice.
- The year is when the case began. For nearly a quarter of cases that is not known, and we used the year the case ended.
- A group of unnamed people counts as one case. That is part of why there are 3,400 cases and 3,837 people. 17 cases with no year or from before 1560 are not in the list by year, and 115 people with no known county are not in the list by county.
- The list of names starts in 1507: eight people are from before the law of 1563.
- We joined four of the 38 tables and kept the main columns. Trial dates, charges, class and other names are at the source.
- "Executed" is true only where a record says so. It does not always match the sentence: 43 people marked as executed have no known sentence.
