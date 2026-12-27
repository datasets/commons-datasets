One flood in China in 1931 killed more people than all the world's earthquakes since 1900. EM-DAT, the Emergency Events Database, is the standard global record of disasters and what they cost in lives and money. It has been kept since 1988 by the Centre for Research on the Epidemiology of Disasters (CRED) at UCLouvain in Belgium, and lists events from 1900 onwards, country by country. An event goes in if at least 10 people died or went missing, affected at least 100, or led to an emergency declaration or a call for international help. The archived snapshot of 30 April 2026 holds about 27,000 records running to 2024, 16,000 of them since 2000: around 600 a year lately. Floods are the most common, then storms and road accidents.

![Public EM-DAT portal with login and register options](screenshot.png)

*Screenshot of [public.emdat.be](https://public.emdat.be/), taken 13 Dec 2026.*

## What it's good for

- How many people died or were affected by floods, droughts or earthquakes in a given country, and in which years?
- Which disasters since 2000 caused the largest recorded economic damage, adjusted for inflation?

## Getting the data

- The live table is at [public.emdat.be](https://public.emdat.be/): register, log in and download one Excel (.xlsx) file, one row per disaster per country, with type, place, dates, deaths, injured, affected, homeless and damage figures. CRED says it is updated weekly.
- An [archived snapshot](https://doi.org/10.14428/DVN/I0LTPH) on the UCLouvain Dataverse needs no account: the [Excel file](https://dataverse.uclouvain.be/api/access/datafile/38893) (about 8 MB, 26,946 records, downloaded from the portal on 30 Apr 2026) and its [column descriptions](https://dataverse.uclouvain.be/api/access/datafile/38894) as CSV. CRED recommends the archive for research, since it does not change.
- [Documentation](https://doc.emdat.be/docs/introduction/) covers [entry criteria](https://doc.emdat.be/docs/protocols/entry-criteria/), the [public table's columns](https://doc.emdat.be/docs/data-structure-and-content/emdat-public-table/) and [known biases](https://doc.emdat.be/docs/known-issues-and-limitations/specific-biases/).
- Terms: under the [EM-DAT Database License Agreement](https://doc.emdat.be/docs/legal/database-license-agreement/), access is free for non-commercial organisations (universities, non-profit research institutes) for non-commercial use, after registration. The database or a substantial part of it may not be redistributed, and any use by a for-profit organisation needs a paid licence. The archive is released under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). Cite EM-DAT as its [citation policy](https://doc.emdat.be/docs/legal/citation-policy/) sets out.

## Caveats

- Coverage improves sharply over time, so the rise in recorded disasters partly reflects better reporting. CRED strongly recommends leaving out pre-2000 data from trend analyses.
- Economic losses are patchy: only about one in five records since 2000 has a total damage figure. Epidemics, heatwaves, drought deaths and sub-Saharan Africa are less well covered.
- Records are per country: Cyclone Idai in 2019 is three rows, for Madagascar, Mozambique and Zimbabwe, sharing the number 2019-0110.
- Only about one in five records since 2000 carries a [GLIDE](https://datahub.io/commons/glide) number (in External IDs), so linking to other agencies' reports often means matching on country, type and date.

