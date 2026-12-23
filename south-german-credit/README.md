The German credit data has been used to teach credit scoring and machine learning since 1994. In 2019 the statistician Ulrike Groemping went back to German sources and found that many of its codes were wrong. For example, people with a healthy checking account had been labelled as having none. This version puts that right.

![The page of this dataset at UCI](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/573/south+german+credit+update), taken 23 Dec 2026.*

## What it's good for

- Learn how a bank might score a loan.
- Compare with the old version, and see how wrong labels lead to wrong lessons.

## Getting the data

- Hosted here: [every loan](data/loans.csv) (0.3 MB) and [bad loans by account](data/bad-by-account.csv).
- At the source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/573/south+german+credit+update), with the names of the columns in German and English and a script for R.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the UCI page, [doi.org/10.24432/C5QG88](https://doi.org/10.24432/C5QG88).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- 300 of the 1,000 loans are bad because that many were picked. In the bank as a whole it was about 5%. People the bank turned down are not in it.
- These loans are 50 years old. German law and banking have changed since.
- For 310 of the loans you cannot tell women from men: one code covers both single men and women who are not single.
- The amounts were changed by the source, in a way that keeps only their order. You can say which loan is bigger, but not by how much.
- We kept the wording of the codes. "..." stands for the figure.
