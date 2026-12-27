At 2 in the morning, people in Washington hired six times as many bikes on days off as on working days. This is one of the best known practice datasets for forecasting. Hadi Fanaee-T took two years of hires from Capital Bikeshare in Washington DC, counted them by hour and by day, and added the weather and the holidays. There are 3.3 million hires in it. People use it to learn how to predict demand from the time, the season and the weather.

![The dataset page at the UCI Machine Learning Repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset), taken 23 Dec 2026.*

## What it's good for

- How much do rain, cold and holidays change demand?
- How well can a model predict the next day's hires, and which facts help most?

## Getting the data

- Hosted here: [every hour](data/hires-by-hour.csv) (1.3 MB) and [the average day](data/average-day.csv).
- At the source: [the UCI page](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset), with the original files by hour and by day (280 KB zip). For newer data, Capital Bikeshare publishes [every trip since 2010](https://capitalbikeshare.com/system-data).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Fanaee-T, Hadi (2013), [Bike Sharing](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository. In a publication, cite [Fanaee-T and Gama (2013)](https://doi.org/10.1007/s13748-013-0040-3).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It stops at the end of 2012, when the scheme was two years old and growing fast. Hires in the second year were nearly two-thirds higher than in the first.
- The source stores weather as numbers from 0 to 1. The page and the file that comes with the data describe the scaling and the seasons differently; we followed the page, which gives sensible values for Washington.
- 165 hours with almost no hires are left out rather than shown as 0. Some are in the small hours; about half are long gaps, mostly in storms such as Hurricanes Irene and Sandy.
- Two days have faulty weather in the source: "feels like" is 0 all day on 17 August 2012, and humidity is 0 all day on 10 March 2011.
