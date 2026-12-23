In 1987 Jeff Schlimmer took the descriptions of 23 kinds of gilled mushroom from an American field guide and turned them into thousands of made-up samples, to test whether a computer could learn which are safe. His program got 95% right. Others later found that smell alone gets nearly 99%. That makes it a favourite first dataset for learning how to classify things.

![The dataset page at the UCI repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/73/mushroom), taken 23 Dec 2026.*

## What it's good for

- Learn to classify with features that are words and not numbers.
- Show how a simple rule can match a complex model.

## Getting the data

- Hosted here: [every sample](data/mushrooms.csv) (1 MB) and [a count by smell](data/poisonous-by-smell.csv).
- At the source: [the UCI repository](https://archive.ics.uci.edu/dataset/73/mushroom), with notes and simple rules that others found. Each feature there is a single letter, and we wrote the letters out in words. The download also has a longer file of 8,416 rows, which is the same samples with 292 of them repeated. A [newer version](https://archive.ics.uci.edu/dataset/848/secondary+mushroom+dataset) from 2020 covers 173 kinds.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite it as Mushroom (1981), [doi.org/10.24432/C5959T](https://doi.org/10.24432/C5959T).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Do not use this to decide what to eat. It covers 23 kinds out of many thousands, and the guide itself says there is no simple rule.
- The samples are not real mushrooms that someone picked. The source calls them hypothetical samples that match the 23 kinds.
- It does not say which of the 23 kinds a sample is.
- "Poisonous" also covers kinds that are unknown or not recommended.
- The root is missing for 2,480 samples.
