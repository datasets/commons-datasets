To find the age of an abalone you cut the shell, stain it and count the rings under a microscope, which is slow. Biologists in Tasmania measured these animals, blacklip abalone from Bass Strait, for a study of the wild population. Since 1995 the data has been used to teach prediction: can size and weight do the job instead?

![The page of this dataset at UCI](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/1/abalone), taken 23 Dec 2026.*

## What it's good for

- Learn to predict a number, and learn where a prediction must fail.
- See how an animal grows and then stops.

## Getting the data

- Hosted here: [every abalone](data/abalones.csv) (0.2 MB) and [weight by rings](data/weight-by-rings.csv).
- At the source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/1/abalone).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the UCI page, [doi.org/10.24432/C55C7W](https://doi.org/10.24432/C55C7W).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The source divided sizes and weights by 200. We multiplied them back, so the numbers here differ from the file at UCI and are in millimetres and grams.
- Two have a height of zero at the source, blank here. One has a height of 226 mm, which must be a mistake, and a few other rows look wrong too: four have meat that weighs more than the whole animal.
- Animals with values missing were taken out before the data was shared.
- Each animal was measured once, so the chart compares animals of different ages and does not follow any as they grow.
- Only 36 have more than 20 rings and two have fewer than 3. The chart leaves them out.
