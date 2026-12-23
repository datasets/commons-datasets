The National Gallery of Art in Washington DC publishes its collection as open data: every work, its title, artist, date, size, material and how it came to the gallery. The set updates about once a day and covers 147,000 works, from Leonardo da Vinci's *Ginevra de' Benci* to photographs by Robert Frank.

![The open data repository on GitHub](screenshot.png)

*Screenshot of [github.com/NationalGalleryOfArt/opendata](https://github.com/NationalGalleryOfArt/opendata), taken 23 Dec 2026.*

## What it's good for

- Which artists does the gallery hold most of, and who gave the works?
- How has a national collection grown? Nearly a fifth of it arrived in 1943, most of that the Index of American Design.

## Getting the data

- Hosted here: [paintings and sculpture](data/paintings-and-sculpture.csv) (1.6 MB), and counts [by kind](data/works-by-kind.csv) and [by year acquired](data/works-by-year-acquired.csv).
- At the source: [the data folder](https://github.com/NationalGalleryOfArt/opendata/tree/main/data), with separate tables for objects (83 MB), artists, texts, places on display and links to images, and a [data dictionary](https://github.com/NationalGalleryOfArt/opendata/tree/main/documentation).
- Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/) for the data. The pictures are not part of it; many are free to use on [nga.gov](https://www.nga.gov/).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- A work is what the gallery gives a number. A portfolio or a book can hold many prints that are also counted one by one.
- About one in five sculpture rows is part of another, mostly the back of a medal. The column `part_of` marks them, so leave them out if you want to count whole works.
- The artist column holds a place and period where no name is known, such as "American 19th Century".
- We left out sizes, inscriptions and the history of ownership.
