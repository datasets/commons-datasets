More than a third of the customers who had owed this bank nothing for six months defaulted in the seventh. In 2005 Taiwan had a credit card crisis: banks had given cards to too many people who could not pay. I-Cheng Yeh and Che-hui Lien used customers of one bank to compare six ways to predict who would fail to pay. This file has 30,000 of them, without names.

![The page of this dataset at UCI](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), taken 23 Dec 2026.*

## What it's good for

- Learn to predict a yes or no, and how to judge the prediction when most answers are no.
- See how strongly a late payment warns of the next one.

## Getting the data

- Hosted here: [every customer](data/customers.csv) (3.6 MB) and [default by delay](data/default-by-delay.csv).
- At the source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the UCI page, [doi.org/10.24432/C55S3H](https://doi.org/10.24432/C55S3H).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It is one bank in one bad year. Overall 22% defaulted.
- The source explains only some of its codes. For late payments, 0 and -2 have no explanation. We count both as not late, and they make up three in four of that group. They defaulted a little less often than those marked as paid on time. Codes for education and marital status that it does not explain are blank here, 399 values in all.
- A bill below zero probably means the customer had paid too much.
- We gave the columns plainer names and turned codes into words.
