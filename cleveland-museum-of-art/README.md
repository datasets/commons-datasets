The Cleveland Museum of Art opened in 1916 and is known for its Asian and medieval art. Since 2019 it has given away its records of the collection, and images of the works that are out of copyright, for any use and without asking. This is a trimmed table of those records.

![The Open Access page of the museum](screenshot.png)

*Screenshot of [clevelandart.org](https://www.clevelandart.org/open-access), taken 23 Dec 2026.*

## What it's good for

- Find free images of art by date, artist or culture.
- What does a big museum hold, and from which places and times?

## Getting the data

- Hosted here: [every work](data/works.csv) (9 MB) with the ten most useful columns, and [works by kind](data/works-by-kind.csv).
- At the source: [the full table on GitHub](https://github.com/ClevelandMuseumArt/openaccess) (130 MB as CSV), with links to images, sizes, descriptions, past owners and exhibitions. There is also an [API](https://openaccess-api.clevelandart.org/), which needs no key.
- Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/) for the data. Images are free only where the last column says so; the other works may be in copyright.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Records are uneven: 20,000 works name no artist in this table, and where there are several we kept only the first.
- Dates are often ranges, some of them centuries wide. Use the two year columns together. The last year is blank for about 120 works, and one vase is dated 10920 by mistake.
- "Culture" mixes countries, regions and periods, as the museum writes them.
- Most works are in storage: about 6,400 were on view in December 2026.
