Vinho verde is a young wine from the north-west of Portugal. For this dataset, a lab measured 11 things in each of 6,500 wines, such as acidity, sugar and alcohol, and at least three tasters scored it blind; the score is the middle one. The wines were tested between 2004 and 2007. The question is whether the lab can predict the tasters. It is one of the most used datasets for learning statistics and machine learning.

![The dataset page at the UCI Machine Learning Repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/186/wine+quality), taken 23 Dec 2026.*

## What it's good for

- How well do lab tests predict a taster's score?
- What sets red wines apart from white ones in the lab?

## Getting the data

- Hosted here: [every wine](data/wines.csv) (0.4 MB), red and white in one table, and [the average by score](data/average-by-score.csv).
- At the source: [the UCI page](https://archive.ics.uci.edu/dataset/186/wine+quality), a small zip with one file for red and one for white, split by semicolons.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Cortez et al. (2009), [Wine Quality](https://doi.org/10.24432/C56S3T), UCI Machine Learning Repository.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Most wines scored 5, 6 or 7, so there are few good or bad ones to learn from.
- There is no grape, brand or price, which the authors left out for privacy and practical reasons.
- About 1,200 rows repeat an earlier row exactly. The authors say each row is a separate wine, but copies in both training and test data flatter a model, so consider dropping them.
- These are all vinho verde, so the results may not hold for other wines.
