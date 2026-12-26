Tate runs four galleries, in London, Liverpool and St Ives. In 2013 it put its catalogue on GitHub for anyone to use, and it became a favourite for learning to work with data. It holds British art since 1500 and modern art from around the world. The last update was in October 2014.

![The Tate collection on GitHub](screenshot.png)

*Screenshot of [github.com/tategallery](https://github.com/tategallery/collection), taken 23 Dec 2026.*

## What it's good for

- How has what a museum collects changed over time?
- How many of the artists are women? In this data, 15%.

## Getting the data

- Hosted here: [every work](data/works.csv) (7 MB), [every artist](data/artists.csv) (0.2 MB) and [works by artist](data/works-by-artist.csv).
- A fuller copy: [Tate Art Collection on DataHub Core](https://datahub.io/core/tate-collection), with sizes, credit lines, and Tate's swapped heights and widths put right.
- At the source: [Tate on GitHub](https://github.com/tategallery/collection), with sizes, credit lines, inscriptions, links to pictures, and subjects as JSON files. The live catalogue is at [tate.org.uk](https://www.tate.org.uk/art).
- Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/). Tate asks you to credit it. The pictures are not included and have their own terms.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It stops in October 2014, and Tate says it has no plans to update it.
- Turner makes up more than half of the rows, so leave him out for most questions about the collection.
- The source gives no year for 5,400 works and no medium for 6,400. Most of those with no medium are blank pages in Turner's sketchbooks; most with no year are by other artists.
- Turner's 39,000 rows include about 1,400 prints and copies that others made after his work. Use the role to leave them out.
- It includes the ARTIST ROOMS works that Tate owns together with the National Galleries of Scotland.
