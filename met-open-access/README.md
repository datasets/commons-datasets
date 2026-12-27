The Met in New York has 12 times as many costumes as European paintings: 32,000 against 2,650. The Metropolitan Museum of Art in New York publishes records of about half a million objects in its collection as open data, and refreshes them every week. The [MetObjects.csv](https://github.com/metmuseum/openaccess) file of 7 December 2026 lists 503,588 objects across 19 curatorial departments, from prehistoric tools to contemporary photographs. Of these, 260,568 (about half) are flagged public domain, which means their images are free to use too. The [Collection API](https://metmuseum.github.io/) serves the same records as JSON, with links to those images.

![The Met's openaccess repository on GitHub](screenshot.png)

*Screenshot of [github.com/metmuseum/openaccess](https://github.com/metmuseum/openaccess), taken 9 Dec 2026.*

## What it's good for

- Which cultures, periods and artists does the Met hold most of, and which of those works can you reuse freely?
- How has the museum's collecting changed since 1870, by accession year and department?

## Getting the data

- [MetObjects.csv](https://media.githubusercontent.com/media/metmuseum/openaccess/master/MetObjects.csv) (about 341 MB, UTF-8, stored with Git LFS): one row per object with 54 columns, including department, accession year, title, culture, period, artist (with ULAN and Wikidata links), dates, medium, dimensions, geography, classification, tags, the public-domain flag and a link to the object's page. A new version is committed each week.
- API: [collectionapi.metmuseum.org](https://metmuseum.github.io/), no key needed. It lists object IDs (503,666 on 9 Dec 2026), returns one object at a time as JSON with image URLs for public-domain works, and supports search. The Met asks callers to stay under 80 requests a second.
- Cached here: [`data/objects-by-department.csv`](data/objects-by-department.csv), objects and public-domain objects in each department, counted from the 7 Dec 2026 CSV on 9 Dec 2026.
- Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/) for the data, as stated in the [repository README](https://github.com/metmuseum/openaccess/blob/master/README.md). The Met asks for attribution as a courtesy and that changed copies say they have been changed.

## Caveats

- The CSV carries no images. Image URLs come from the API, and only for public-domain objects; records of works still in copyright are included but their images are not open.
- Public-domain share varies widely by department: 97% of Medieval Art but 6% of Modern and Contemporary Art and 18% of Photographs.
- Drawings and Prints makes up 186,000 rows, over a third of the file, so counts of "objects" lean heavily towards works on paper.
- Records are incomplete in places (blank accession years, placeholder dates), and the Met does not take pull requests; corrections go to openaccess@metmuseum.org.

