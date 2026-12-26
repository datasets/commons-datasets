ClinicalTrials.gov lists medical studies in people: what is being tested, on whom, where, by whom and, for some, what was found. US law requires many trials to be on it, and studies from more than 200 countries and territories are. The US National Library of Medicine runs it, and anyone can search or download it.

![ClinicalTrials.gov home page](screenshot.png)

*Screenshot of [clinicaltrials.gov](https://clinicaltrials.gov/), taken 23 Dec 2026.*

## What it's good for

- What is being tested for a disease, and is it recruiting?
- How many trials finish, stop early or never report what they found?

## Getting the data

- Hosted here: counts of [studies by year](data/studies-by-year.csv) and [by status, phase and kind](data/studies-by-group.csv).
- At the source: [the API](https://clinicaltrials.gov/data-api/api), which needs no key and returns JSON or CSV, and downloads of any search. For the whole register as a database, use [AACT](https://aact.ctti-clinicaltrials.org/).
- Licence: public data from the US government. The [terms](https://clinicaltrials.gov/about-site/terms-conditions) ask you to credit ClinicalTrials.gov, give the date of the data and say what you changed. They say the data is under copyright outside the US, and that some of it may belong to others.
- These files are our own counts, not the original records. The data is as of 22 December 2026.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The people running a study write the record. The library checks for obvious errors only, not that the record is right or the study sound.
- About 100,000 studies have the status "unknown", which means nobody has updated them for a long time.
- A trial in two phases at once counts under both. Observational studies, and most studies of behaviour or devices, have no phase.
- About 1,000 records are blanked out, so their kind is not given. They test devices that US regulators have not yet approved, and the law keeps those details back until then unless the company agrees to show them.
- The year is when the study was posted, which can be after it started or even finished.
