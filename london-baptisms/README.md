John Arbuthnot was physician to Queen Anne. In 1710 he looked at 82 years of baptisms in London and saw that boys outnumbered girls in every one. He worked out how unlikely that would be by chance and took it as proof of God's hand. The conclusion has not lasted, but the reasoning has: it is often called the first test of statistical significance.

![The page for the data in the HistData package](screenshot.png)

*Screenshot of [friendly.github.io/HistData](https://friendly.github.io/HistData/reference/Arbuthnot.html), taken 23 Dec 2026.*

## What it's good for

- Repeat the first significance test, and ask what it does and does not show.
- See the Great Plague: by the official count it killed 69,000 of the 97,000 people buried in London in 1665.

## Getting the data

- Hosted here: [baptisms, burials and plague deaths](data/baptisms-and-burials.csv), 82 years.
- At the source: [the HistData package](https://friendly.github.io/HistData/reference/Arbuthnot.html) for R. Arbuthnot's [paper](https://doi.org/10.1098/rstl.1710.0011) is at the Royal Society.
- Licence: the HistData package is under the [GNU General Public License](https://cran.r-project.org/package=HistData). The figures themselves are historical facts, long out of copyright. We took the file from the [Rdatasets](https://github.com/vincentarelbundock/Rdatasets) copy of the package.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- These are baptisms in the Church of England, not births. Babies who died first and families of other faiths are missing.
- The figures for 1704 are the same as for 1674 and were probably copied from them by mistake, so treat 1704 as wrong. The slip is in the paper itself.
- Between 1642 and 1660, in the Civil War and under Cromwell, many baptisms went unrecorded.
- Burials and plague deaths were added later from other sources, and plague deaths were often put down to something else at the time.
