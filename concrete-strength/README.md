Put too much water in concrete and it loses more than half its strength. Concrete is cement, water, sand and gravel, and it gets harder for months after it is poured. How strong it ends up depends on the mix in ways that are hard to put in a formula. In 1998 I-Cheng Yeh in Taiwan gathered the results of lab tests to see whether a computer could learn the pattern. It has been a favourite for practice ever since.

![The dataset page at the UCI repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength), taken 23 Dec 2026.*

## What it's good for

- Learn to predict a number from several others.
- How much does strength grow with age, and what do slag and ash do?

## Getting the data

- Hosted here: [every mix](data/mixes.csv) (0.1 MB), [strength by water](data/strength-by-water.csv) and [strength by age](data/strength-by-age.csv).
- At the source: [the UCI repository](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength), as an Excel file with notes.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Yeh (1998), [doi.org/10.24432/C5PK67](https://doi.org/10.24432/C5PK67). The author asks you to keep his copyright notice and name his paper: "Modeling of strength of high performance concrete using artificial neural networks", Cement and Concrete Research 28(12).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- About 180 of the 430 mixes were tested at more than one age, and they fill three quarters of the table. Keep the tests of a mix together if you split the data for machine learning.
- The file does not say where each test was done.
- 25 rows are the same as another one.
- Averages by age mix different recipes. That is why some of the later ages look weaker than earlier ones.
- We rounded the figures to two decimals.
