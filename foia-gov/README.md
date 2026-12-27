The US government gets a freedom of information request about every 18 seconds. FOIA.gov is its central site for the Freedom of Information Act, run by the Department of Justice's Office of Information Policy. It publishes two things worth having as data: a directory of every federal FOIA office with its contacts, and the numbers each agency must report every year on the requests it gets and how it handles them. In fiscal year 2025, 117 agencies received a record 1,707,197 FOIA requests and ended the year with 339,671 backlogged, according to DOJ's [FY2025 summary](https://www.justice.gov/oip/media/1450791/dl?inline).

![FOIA.gov data set downloads page](screenshot.png)

*Screenshot of [foia.gov/foia-dataset-download.html](https://www.foia.gov/foia-dataset-download.html), taken 9 Dec 2026.*

## What it's good for

- Which federal agencies get the most FOIA requests, and which have the worst backlogs or slowest response times?
- Where do I send a FOIA request to a particular office, such as an FBI field office or a Veterans Affairs component, and who is its public liaison?

## Getting the data

- Annual report data: [foia.gov/foia-dataset-download.html](https://www.foia.gov/foia-dataset-download.html) has one zip per fiscal year from 2008 to 2025 in two forms. The All Agency CSV sets (77 to 132 KB each; 32 tables for 2025) have one row per agency plus an "All agencies" total, covering requests received, processed and pending, dispositions, exemptions used, response times, backlogs, appeals, fees and staff. The full XML sets (about 455 to 710 KB each) hold every agency's report in the FOIA Annual Report schema, with component detail. Charts and per-agency CSV extracts are on [foia.gov/data.html](https://www.foia.gov/data.html), and quarterly figures on [foia.gov/quarterly.html](https://www.foia.gov/quarterly.html).
- FOIA offices: the button on [foia.gov/foia-contact-download.html](https://www.foia.gov/foia-contact-download.html) builds `FOIA-Agency-Contacts.csv` in the browser: 977 contact rows for about 370 offices in 123 departments and agencies (9 Dec 2026), with name, title, email, address, phone and fax.
- API: the [agency components API](https://www.foia.gov/developer/) (JSON:API) returns each FOIA office with its officers, liaisons and request form, and `/api/annual-report-xml/<agency>/<year>` returns one annual report. Both need a free [api.data.gov key](https://api.data.gov/signup/); without one they return 403.
- Cached here: [`data/foia-requests-by-year.csv`](data/foia-requests-by-year.csv), government-wide requests received, processed and backlogged for fiscal years 2010 to 2025, from the "All agencies" rows of the CSV sets, collected 9 Dec 2026.
- Licence: public domain. DOJ's [legal policies](https://www.justice.gov/legalpolicies) say information on its websites is in the public domain unless marked otherwise; DOJ asks for credit as the source.

## Caveats

- The FY2008 and FY2009 CSV sets cover only 71 and 73 agencies, and their totals fall short of DOJ's published figures (560,978 against 605,941 for 2008), so the cached series starts in 2010. The 2016 CSV zip also carries a stray copy of the FY2018 received and processed table.
- A few totals in the data sets differ slightly from DOJ's annual summaries: FY2022 requests received are 928,261 in the data set and 928,353 in the summary.
- The figures are agencies' own reports. A "backlogged" request is one pending past the 20 working-day statutory limit (up to 30 in unusual circumstances), and five departments (Homeland Security, Justice, Veterans Affairs, War and Health and Human Services) received 84% of all requests in 2025.

