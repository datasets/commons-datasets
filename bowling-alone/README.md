In 1975 more than six in ten married Americans went to a club meeting at least once a year. By 1998 fewer than four in ten did. Numbers like these made Robert Putnam's *Bowling Alone* famous: Americans were drifting away from clubs, neighbours and each other. His website still shares the data. It has a yearly survey, 85,000 people in all, of how Americans spent their time, and a score for each state, from North Dakota at the top to Nevada at the bottom.

![The research page of Robert Putnam's website](screenshot.png)

*Screenshot of [robertdputnam.com](http://robertdputnam.com/bowling-alone/research/), taken 1 Jan 2027.*

## What it's good for

- Which habits faded fastest: picnics, card games, dinner parties or bowling?
- Do states with stronger communities also have better schools, health or turnout?

## Getting the data

- State scores, with the 14 measures behind them: [Excel](http://robertdputnam.com/wp-content/uploads/2016/06/StateMeasures.xls) or [text](http://robertdputnam.com/wp-content/uploads/2016/06/StateMeasures.txt).
- The DDB Life Style survey, 1975 to 1998: [SPSS file](http://robertdputnam.com/wp-content/uploads/2016/06/DDBSPSS9.zip) (11 MB zipped), [portable SPSS](http://robertdputnam.com/wp-content/uploads/2016/06/DDBPortableSPSS-1.zip) (16 MB) and a [codebook](http://robertdputnam.com/wp-content/uploads/2016/06/codebook-1.doc).
- A third source, the Roper Social and Political Trends surveys, comes only from the Roper Center, on its own terms.
- Terms: the survey belongs to the advertising firm DDB. The page says it keeps its rights, "including copyright, on these data, while allowing fair use for scholarly and academic research". So we don't host a copy.

## Caveats

- The link marked "Tab-Delimited" gives the portable SPSS file, not text.
- In pandas or R the SPSS file needs its text encoding set to Latin-1, or it fails to open.
- Before 1985 the survey covered only married households, and `MARITAL` is blank for most of those years. To compare over time, take everyone before 1985 and married people (`MARITAL` = 1) from then on. The figures above do this.
- Use the `WEIGHT` column. Our figures do.
- Alaska and Hawaii have no score, and the data stops before the web took off.
