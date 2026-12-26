Behind the Panama Papers, the Pandora Papers and three other leaks lies one searchable database: 810,000 companies, foundations and trusts in places such as the Bahamas and the British Virgin Islands, and the officers, agents and addresses tied to them. The International Consortium of Investigative Journalists built it from the leaked files and lets anyone download it.

![The Offshore Leaks Database, with its notice to readers](screenshot.png)

*Screenshot of [offshoreleaks.icij.org](https://offshoreleaks.icij.org/pages/database), taken 22 Dec 2026.*

## What it's good for

- Does a company, address or agent you are looking into appear in the leaks?
- Which places and which agents handled the most companies, and when?

## Getting the data

- Hosted here: counts by [year](data/companies-by-year.csv), [place](data/companies-by-jurisdiction.csv) and [leak](data/companies-by-leak.csv). We host no names of people or companies.
- At the source: [search the database](https://offshoreleaks.icij.org/) or [download it all](https://offshoreleaks.icij.org/pages/database) as CSV (73 MB zipped) or for Neo4j.
- Licence: database under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/), contents under [Creative Commons Attribution-ShareAlike 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Our counts carry the same terms. Always cite the International Consortium of Investigative Journalists.

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- **Being listed is not evidence of wrongdoing.** ICIJ says so plainly: there are legitimate uses for offshore companies and trusts, and many people share a name.
- The database is what leaked, not the whole offshore world. The Bahamas, Malta, Saint Kitts and Nevis, Aruba and Barbados rank high mainly because their company registers were among the leaks.
- Each leak covers its own years, so the totals say more about the leaks than about trends after 2010.
- 26,000 companies have no usable date and 61,000 no known place. The yearly file covers 1970 to 2017 and leaves out about 16,000 dated outside those years.
- Some companies are listed more than once and are counted each time. That adds about 20,000, of which 15,000 are in more than one leak. The peak in 2000 holds without them.
- We merged a few double spellings of places, such as Cayman and Cayman Islands.
