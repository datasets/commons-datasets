A 1979 Peugeot took 25 seconds to reach 60 miles an hour. Auto MPG lists cars sold in the United States from 1970 to 1982, with their fuel economy in city driving and the facts that might explain it: weight, power, engine size, year and where the maker is from. The American Statistical Association used the data for its 1983 data exposition, and Ross Quinlan used this version in a well-known paper on machine learning in 1993. It is still one of the first datasets many people use to learn prediction.

![The dataset page at the UCI Machine Learning Repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/9/auto+mpg), taken 23 Dec 2026.*

## What it's good for

- How well can weight and power predict how far a car goes on a gallon?
- How did cars change after the oil shocks of the 1970s?

## Getting the data

- Hosted here: [every car](data/cars.csv) (24 KB), as a clean CSV with a header, and [the average by year](data/average-by-year.csv).
- At the source: [the UCI page](https://archive.ics.uci.edu/dataset/9/auto+mpg), a 15 KB zip with a text file split by spaces and tabs. It also holds the original list of 406 cars, 8 of them with no fuel economy.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Quinlan, R. (1993), [Auto MPG](https://doi.org/10.24432/C5859H), UCI Machine Learning Repository.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It is a selection of models, not a count of what people bought, so the averages are not those of all cars on the road.
- Imports sold under an American brand, such as the Dodge Colt, count as American.
- Car names have spelling mistakes, such as "chevroelt" and "toyouta". We left them as they are.
- Six cars have no horsepower.
- The gallon is the US gallon. For litres per 100 km, divide 235 by miles per gallon.
