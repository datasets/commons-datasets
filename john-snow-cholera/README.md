In the late summer of 1854 cholera killed more than 600 people in Soho in a few weeks. Most doctors blamed bad air. John Snow looked into the deaths, found that they clustered around the water pump on Broad Street and got the parish to take its handle off. He drew the map a few months later to make his case, and it became a founding story of the study of disease. These are the positions of the deaths, pumps and streets on it, read off in 1992.

![The page for the data in the HistData package](screenshot.png)

*Screenshot of [friendly.github.io/HistData](https://friendly.github.io/HistData/reference/Snow.html), taken 23 Dec 2026.*

## What it's good for

- Draw the map yourself, or teach how a map can point to a cause.
- Test ideas on it, such as walking distance instead of straight lines.

## Getting the data

- Hosted here: [deaths](data/deaths.csv), [pumps](data/pumps.csv), [streets](data/streets.csv) and [all three in one table](data/map.csv) for drawing.
- At the source: the [HistData package](https://friendly.github.io/HistData/reference/Snow.html) for R, which also has deaths by day, a corrected table of deaths and the area around each pump. We took the files from the [Rdatasets](https://vincentarelbundock.github.io/Rdatasets/) copy.
- Licence: HistData is under the [GPL](https://www.gnu.org/licenses/gpl-3.0.html), with no version given. The map itself is long out of copyright. Rusty Dodson of NCGIA, Santa Barbara read the positions off the map, and Waldo Tobler shared them.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The outbreak was already fading when the pump handle came off, so taking it off is not what ended it.
- The map shows 578 deaths. Snow counted 616, but some had no house number.
- Where several people died in one house, their dots are stacked away from the street, so a dot can be up to about 20 metres off.
- Distances are ours: the HistData page says one unit is 100 metres, but [later work](https://cran.r-project.org/package=cholera) and our check against the streets of today give about 54.
- Three pairs of deaths sit on the same spot, which is probably a slip. With those corrected, 358 deaths are nearest to Broad Street.
- We measured straight lines. By foot, some deaths would be nearer to another pump.
- The data has no count of people living in each street, so it cannot give the risk of dying.
- There are no latitudes and longitudes. The zero point is arbitrary.
