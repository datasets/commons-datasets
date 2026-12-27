One client was phoned 63 times in a single campaign and still said no. A bank in Portugal phoned its clients to sell them a savings deposit that locks money away for a fixed time. Three researchers used the records to see whether a computer could pick out in advance who would say yes, so that the bank could make fewer calls. Only one approach in eight or nine ended in a yes. The clients are not named.

![The dataset page at the UCI repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/222/bank+marketing), taken 23 Dec 2026.*

## What it's good for

- Learn to predict a rare yes.
- Who is worth calling? Students and pensioners said yes most often, manual workers least.

## Getting the data

- Hosted here: [every approach](data/calls.csv) (4 MB) and [who said yes by last result](data/yes-by-last-result.csv).
- At the source: [the UCI repository](https://archive.ics.uci.edu/dataset/222/bank+marketing), with this file, a sample of a tenth, and a later version with fewer rows and more about the economy at the time.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Moro, Rita and Cortez (2014), [doi.org/10.24432/C5K306](https://doi.org/10.24432/C5K306). The notes in the file also ask you to cite Moro, Laureano and Cortez (2011), Using Data Mining for Bank Direct Marketing.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Each row is one client in one campaign. Some clients are in it more than once, and there is no number to link them. The same person can end up in both your training and your test data.
- Leave out the length of the call if you want to predict who will say yes. You only know it once the call is over, and about half of the calls over ten minutes ended in a yes.
- The year of each call is not given, but the rows are in order of date, from May 2008 to November 2010. By that order 5% said yes in 2008, 17% in 2009 and 52% in 2010, so the 12% is mostly about 2008. Clients called before come later, which makes part of the gap in the chart.
- It is one bank and clients it already had.
- We turned "unknown" and the code for "never called" into blanks. Five clients were called before but have no result, and are left out of the small table.
