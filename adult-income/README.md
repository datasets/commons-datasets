Married Americans were ten times as likely as those who had never married to make over $50,000. In 1996 two computer scientists took a sample from a US Census Bureau survey, the Current Population Survey of March 1994, and set a puzzle: from what you know about someone, can you tell whether they make over $50,000? It has since been used in hundreds of papers. It is also a standard test of whether a model is fair, because men and women, and people of different races, come out so differently.

![The dataset page at the UCI repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/2/adult), taken 23 Dec 2026.*

## What it's good for

- Learn how to predict a yes or no from a mix of numbers and words.
- See how a model picks up gaps between groups: 30% of the men here made over $50,000 and 11% of the women.

## Getting the data

- Hosted here: [every person](data/adults.csv) (5 MB) and [income by education](data/income-by-education.csv).
- At the source: [the UCI repository](https://archive.ics.uci.edu/dataset/2/adult), with the two files as first published and notes. For newer data, the [folktables](https://github.com/socialfoundations/folktables) project makes similar puzzles from recent surveys.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Becker and Kohavi (1996), [doi.org/10.24432/C5XW20](https://doi.org/10.24432/C5XW20).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It is over 30 years old and was picked for learning. Use newer surveys for facts about pay today.
- The survey was taken in March 1994 and asked about income in 1993. The line is drawn on all income before tax, not only on pay.
- We joined the two files, renamed the columns, turned "?" into blanks and the income label into true or false. Some country names are cut short or misspelt at the source, such as "South" and "Hong".
- It is not all Americans: only people over 16 who worked and had some income. Our shares count people in the sample. With the weights they come out about the same.
- About 7% of rows have a blank for employer, job or country of birth.
- The $50,000 line hides how much more or less people earned, and models trained on it behave differently at other lines.
- A few rows are exact repeats. They may be different people with the same answers.
