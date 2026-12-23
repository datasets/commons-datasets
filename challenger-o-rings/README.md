On 28 January 1986 the space shuttle Challenger broke up 73 seconds after launch and its crew of seven died. The rubber seal in one joint of a booster rocket had failed, and cold makes that more likely. The night before, engineers had argued that it was too cold to fly, and managers overruled them. This small table is what the earlier flights had shown. It is often used to teach how to weigh a risk from few data.

![The dataset page at the UCI repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/92/challenger+usa+space+shuttle+o+ring), taken 23 Dec 2026.*

## What it's good for

- Fit a simple model of damage against temperature, and see how far you can trust it at 31°F.
- Show why you should plot all flights and not only those with damage.

## Getting the data

- Hosted here: [every flight](data/flights.csv) and [flights by temperature](data/flights-by-temperature.csv).
- At the source: [the UCI repository](https://archive.ics.uci.edu/dataset/92/challenger+usa+space+shuttle+o+ring), with two small files and notes. The report of the Rogers Commission tells [what went wrong](https://www.nasa.gov/history/rogersrep/v1ch4.htm) and lists [the damage flight by flight](https://www.nasa.gov/history/rogersrep/v1ch6.htm).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Draper (1993), [doi.org/10.24432/C5PW2T](https://doi.org/10.24432/C5PW2T).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Only 23 flights, none colder than 53°F. Any figure for 31°F is a guess far outside the data.
- 31°F is the forecast given in the notes at the source. The Rogers report says the air was at 36°F when Challenger took off, 15 degrees below the coldest launch before.
- The temperatures are for the joints, worked out after the fact, and can be off by five degrees. For two warm flights, the third and the thirteenth, the Rogers report has other figures: 80°F and 67°F where this table has 69°F and 78°F.
- The source has two files, one that counts erosion and one that also counts gas blown past the rings. They differ for one flight, number 21. The chart uses the wider count.
- It counts only the six main O-rings in the field joints of the boosters. The joints at the nozzle had damage on five more of the warm flights, which is not in this table.
- We joined the two files, added degrees Celsius and counted flights by temperature.
