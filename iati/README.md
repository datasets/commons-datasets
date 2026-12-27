In December 2026 Kenya had more organisations publishing what they spend on aid than France, Germany and Denmark put together. The International Aid Transparency Initiative (IATI) is the shared format in which donor governments, development banks, UN agencies, charities and foundations publish what they spend on aid and development projects: who funds each activity, who carries it out, where, in which sector, with its budgets and transactions. On 9 December 2026 IATI's [home page](https://iatistandard.org/en/) counted 1,038,446 activities from 1,846 publishers, in 13,814 files mirrored by its Bulk Data Service. IATI's 70 codelists (sectors, organisation types, aid types and more), which make one publisher's data comparable with another's, are open data in their own right.

![IATI Bulk Data Service download page](screenshot.png)

*Screenshot of [bulk-data.iatistandard.org](https://bulk-data.iatistandard.org/), taken 9 Dec 2026.*

## What it's good for

- Which donors and agencies are funding health or education projects in a given country, and how much have they disbursed this year?
- How do you turn the codes in aid data, such as OECD DAC sector 12220 or organisation type 21, into plain names, in CSV or JSON?

## Getting the data

- Hosted here: [every publisher](data/publishers.csv) (0.2 MB) and [publishers by country](data/publishers-by-country.csv).
- Everything at once: the [Bulk Data Service](https://bulk-data.iatistandard.org/) keeps a copy of every registered file it can fetch, updated within an hour to a day of the publisher's change. [iati-data.zip](https://bulk-data.iatistandard.org/iati-data.zip) holds those copies as IATI XML (about 820 MB zipped, 9 Dec 2026). A [dataset index](https://bulk-data.iatistandard.org/datasets-full) (JSON, about 34 MB) lists each file with its publisher, source URL and licence, and a [reporting orgs index](https://bulk-data.iatistandard.org/reporting-orgs) (JSON, about 2 MB) lists the publishers.
- Search and filter: [Datastore Search](https://datastore.iatistandard.org/) exports matching activities as XML, JSON or CSV; the [Datastore API](https://docs.datastore.iatistandard.org/en/latest/api/) needs a free key from the [developer site](https://developer.iatistandard.org/). [d-portal](https://d-portal.org/) is a friendlier browser view by country and publisher.
- Codelists: [all 70](https://iatistandard.org/en/iati-standard/203/codelists/) for version 2.03 of the standard, each as CSV, JSON or XML, in English and French; for example the [sector list as CSV](https://cdn.iatistandard.org/prod-iati-website/reference_downloads/203/codelists/downloads/clv3/csv/en/Sector.csv) (333 DAC 5-digit codes). The source XML is on GitHub in [IATI-Codelists](https://github.com/IATI/IATI-Codelists) (core lists) and [IATI-Codelists-NonEmbedded](https://github.com/IATI/IATI-Codelists-NonEmbedded) (lists taken from others, such as countries and currencies).
- Licence: each publisher chooses its own, which IATI's [copyright terms](https://web-terms.iatistandard.org/en/latest/copyright/) say is the open licence listed when the file is registered. In the dataset index on 9 Dec 2026, by file: CC BY 33%, "other (attribution)" 17%, CC0 16%, "other (open)" 10%, ODC-BY 10% and PDDL 3%; 5% gave no licence and 19 files were non-commercial. The codelists are [CC BY 4.0](https://github.com/IATI/IATI-Guidance/blob/main/en/license.rst), credited as "IATI Standard (http://iatistandard.org/)", except the descriptions on lists taken from other bodies.

## Caveats

- The files hosted here are a snapshot taken on 23 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- Our list gives basic facts from the registry. IATI's terms cover the publishers' files and the codelists, but don't mention the list itself.
- IATI holds no copy of about 600 of the 13,800 files, mostly because the publisher's link is broken, so 63 publishers have no size.
- One publisher is listed under the Netherlands Antilles by mistake; it is an office in El Salvador.
- Check the licence of each file you reuse: it is in the `licence_id` field of the dataset index, and a few files are non-commercial or unlicensed.
- Publishers report their own data. Coverage, detail and timeliness vary a lot between them, and the same money can appear twice, once from the funder and once from the implementer.
- The headline counts differ by source: the home page's 1,846 publishers is lower than the 2,160 organisations in the reporting orgs index on the same day.
- The raw files are nested IATI XML. For tables, start from Datastore CSV exports rather than the ZIP.

