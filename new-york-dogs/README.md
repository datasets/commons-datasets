Dog owners in New York must have a licence for their dog, and the city publishes each one with the dog's name, breed, sex and year of birth. We counted them up. Some names tell you the sex of the dog: nearly every Bella is female and nearly every Max male. Bailey is split down the middle.

![The dataset page at NYC Open Data](screenshot.png)

*Screenshot of [data.cityofnewyork.us](https://data.cityofnewyork.us/Health/NYC-Dog-Licensing-Dataset/nu7n-tubp), taken 23 Dec 2026.*

## What it's good for

- What should I call my dog, or what should I avoid?
- Which breeds are gaining or fading?

## Getting the data

- Hosted here: [names](data/names.csv), [the top 100 names by year](data/top-names-by-year.csv), [breeds](data/breeds.csv) and [the top 50 breeds by year](data/top-breeds-by-year.csv).
- At the source: [NYC Open Data](https://data.cityofnewyork.us/Health/NYC-Dog-Licensing-Dataset/nu7n-tubp), with all 819,000 rows (about 80 MB) and the postcode of each owner.
- Licence: the page names none. New York's [open data law](https://codelibrary.amlegal.com/codes/newyorkcity/latest/NYCadmin/0-0-0-216807) says the city's public data comes without restrictions on use, though the city may ask you to name the source and version and to say what you changed.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It counts licences and not dogs. A licence is renewed each year or so, so a dog can be counted several times.
- The city put out several yearly lists that overlap. We removed rows that were the same in all but the list they came from, and the few licences issued in 2014, when the list starts. That left 662,000.
- Many owners never get a licence, so this is not all dogs in the city.
- Names and breeds are what the owners put down. We only evened out capitals and spaces, so Coco and Cocoa are two names here.
- We left out 30,000 licences with no real name from the counts of names, and 70,000 with no breed from the counts of breeds. Names and breeds on fewer than 20 licences are not listed.
- The lists for some years are missing, so the numbers for one year do not compare with another. Use the share.
