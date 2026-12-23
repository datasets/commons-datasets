Jonathan McDowell is an astronomer who keeps track of everything sent into space. His catalogue is one of the fullest there is, and he gives it away. This is the part that lists launches meant for orbit or for the Moon, the planets and beyond. For most of the Cold War the Soviet Union launched the most. Launches fell to 54 in 2004, well under half the peak of 1967, and took off again with SpaceX and China.

![The front page of the catalogue](screenshot.png)

*Screenshot of [planet4589.org](https://planet4589.org/space/gcat/), taken 23 Dec 2026.*

## What it's good for

- Who launches the most, from where, and how did that change?
- How often do rockets fail? In 1958 most did.

## Getting the data

- Hosted here: [every launch](data/launches.csv) (0.8 MB), [by year](data/launches-by-year.csv) and [by country](data/launches-by-country.csv).
- At the source: [the catalogue](https://planet4589.org/space/gcat/), with 76,000 launches including missiles and research rockets, plus satellites, stages and debris. It is updated often.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The author asks for this citation: McDowell, Jonathan C., 2020. General Catalog of Artificial Space Objects, https://planet4589.org/space/gcat.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It counts what the source counts as a try, with flights that blew up in the air and nine that blew up on the pad. We left out 17 others that blew up in tests or were stopped on the pad.
- The country is that of the organisation in charge, not of the launch site. Rocket Lab counts as New Zealand when it flies from there and as the United States when it flies from Virginia. 37 flights by Starsem, a company in France, used Russian rockets and count as France. For launches run by two organisations together we give only the first.
- 16 flights that the source calls near orbital are left out. The first three tests of Starship are among them. Later tests are in, five of them in 2025, though the source says it is not clear they belong. Partial successes count by which side the source puts them on.
- Recent rows can change as more becomes known.
- We turned the codes for countries and sites into names and those for organisations into short names, and left out some columns.
