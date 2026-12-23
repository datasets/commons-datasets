The same university can appear under many spellings in papers and grant records. The Research Organization Registry fixes that by giving each organisation a permanent ID, such as [ror.org/052gg0110](https://ror.org/052gg0110) for the University of Oxford. Each record has the names, kind and place and, where known, the website, year founded and links to other IDs. Publishers, funders and data archives use it to say where a paper or dataset came from.

![ROR home page](screenshot.png)

*Screenshot of [ror.org](https://ror.org/), taken 23 Dec 2026.*

## What it's good for

- Which organisation is meant by this name, and what is its ID?
- How many funders, hospitals or research companies does a country have on the register?

## Getting the data

- Hosted here: [universities, colleges and schools](data/education.csv) (3 MB), and counts [by country](data/organisations-by-country.csv) and [by kind](data/organisations-by-type.csv).
- At the source: [the full registry on Zenodo](https://doi.org/10.5281/zenodo.6347574) as JSON and CSV (about 40 MB zipped), with a new release about once a month, and a [free API](https://ror.readme.io/docs/rest-api).
- Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/), except place names and coordinates, which come from [GeoNames](https://www.geonames.org/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit GeoNames if you reuse those.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- We count only active records. About 4,000 more are marked as closed or withdrawn.
- Coverage is uneven: a country with more records may just have been checked more carefully.
- "Education" includes high schools and school districts as well as universities. The place is the town, not the street, and only the first is given for the few that have several.
- A year founded can refer to an older institution on the same site.
