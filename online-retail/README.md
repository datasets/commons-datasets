This is a well known set of shop data for learning. It has a year of orders from a British firm that sells gifts for all occasions and has no shop on the street. Many of its customers are wholesalers. People use it to practise finding groups of customers and, with the full file, things that are bought together.

![The Online Retail page at UCI](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/352/online+retail), taken 23 Dec 2026.*

## What it's good for

- How much of the year depends on the weeks before Christmas?
- How few customers make up most of the sales?

## Getting the data

- Hosted here: [every order](data/invoices.csv) (1.7 MB), [by month](data/months.csv) and [every product](data/products.csv). The sums are ours.
- At the source: [the full file at UCI](https://archive.ics.uci.edu/dataset/352/online+retail), with a line for each product in each order: 542,000 lines, 23 MB. [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) has two years.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Daqing Chen and the UCI Machine Learning Repository.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Three huge entries were cancelled within minutes: £77,000 on 18 January, £39,000 on 10 June and £168,000 on 9 December 2011. They swell those months.
- About one order in 14 has no customer number, but those make up a sixth of the value.
- The shop also used invoices to correct its stock. We mark those 2,100 as stock adjustments. They have no value.
- Values include postage, fees and corrections. The list of products has codes that start with five digits, so it leaves out most codes that are not products, and a few that are.
- The customer numbers stand for real customers, but nothing here says who they are.
