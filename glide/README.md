GLIDE, the GLobal IDEntifier number, gives each disaster a code that agencies can quote so their reports on the same event link up: two letters for the hazard, the year, a running number and the country, as in EQ-2001-000033-IND for the 2001 earthquake in western India. It was proposed by the Asian Disaster Reduction Center (ADRC) in Kobe, which still runs [GLIDEnumber.net](https://glidenumber.net/glide/public/about.jsp), and is quoted by ReliefWeb, the Red Cross, the European Commission, UNDRR and others. On 9 December 2026 the [search page](https://glidenumber.net/glide/public/search/search.jsp) listed 8,860 events. Floods are the most common (about 2,400), then tropical cyclones, technological disasters and epidemics. About 250 new numbers have been issued a year lately (251 for 2025), and new ones were still being added in December 2026.

![GLIDEnumber search page with a map of recent disasters](screenshot.png)

*Screenshot of [glidenumber.net/glide/public/search/search.jsp](https://glidenumber.net/glide/public/search/search.jsp), taken 9 Dec 2026.*

## What it's good for

- Which ReliefWeb reports, Red Cross appeals and database records refer to the same disaster?
- Which floods, droughts and epidemics in a country have been given GLIDE numbers since 2000?

## Getting the data

- Full set as [JSON](https://glidenumber.net/glide/jsonglideset.jsp) (about 7 MB) or [XML](https://glidenumber.net/glide/xmlglideset.jsp) (about 53 MB), no key needed: one record per GLIDE number with hazard, country, date, place, coordinates, a short description and a status flag. The 9 Dec 2026 file held 9,151 records, 8,860 of them active.
- Filter with query parameters for continent, country, hazard type, date range, bounding box or keywords; see the [API documentation](https://glidenumber.net/glide/public/GLIDEnumber%20API.docx) (Word file).
- The [search page](https://glidenumber.net/glide/public/search/search.jsp) browses the same records on a map, with statistics and tabular reports.
- Licence: none stated. The [API documentation](https://glidenumber.net/glide/public/GLIDEnumber%20API.docx) asks software owners to confirm in writing to ADRC (gliderep@adrc.asia) that they will follow its terms before using it.

## Caveats

- The records include killed, injured, affected and homeless fields, but ADRC treats these as internal, often blank estimates and asks that they are not republished.
- GLIDE is an identifier, not a statistical database: the [disclaimer](https://glidenumber.net/glide/public/disclaimer.jsp) makes no claim to completeness and discourages secondary analysis. For counts of disasters and losses, use a dataset such as EM-DAT.
- The site has issued numbers for new events since the start of 2004; the 3,200 or so earlier events, most from 2000 to 2002, were numbered before then, so coverage over time is uneven.
- Use records with status "A" (active); the full set also holds deleted and inactive ones.

