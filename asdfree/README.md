How do you know you have analysed a survey correctly? Here the code tells you. In the chapter on the international maths and science tests, it stops unless Australia's average comes out at 515.880, the published figure. Anthony Damico's free online book does this kind of work for 49 public datasets, from the American Community Survey to Brazil's school exams, with R code that downloads each one and gets the awkward parts right.

![The front page of Analyze Survey Data for Free](screenshot.png)

*Screenshot of [asdfree.com](https://asdfree.com/), taken 1 Jan 2027.*

## What it's good for

- Which free survey could answer my question about health, work, housing, crime or schools?
- How do I get the margin of error right in a survey with a complicated sample?

## Getting the data

- [The online book](https://asdfree.com/) has a chapter for each dataset: what to read first, how to download it, worked examples, and a check against a published figure.
- The chapters, in [R](https://www.r-project.org/), are also [on GitHub](https://github.com/ajdamico/asdfree), last updated in December 2026.
- The book doesn't hold the data. The code fetches it from the agency that ran the survey.
- Licence: [GPL-3.0](https://github.com/ajdamico/asdfree) for the code. Each survey has its own terms.

## Caveats

- Most of the surveys are American. Five are from Brazil, and a few, such as the European Social Survey and the international school tests, cover many countries.
- Some surveys want you to register before you can download.
- The code breaks when an agency moves its files. If a chapter fails, check the repository for a fix.
- You need some R. Most chapters use the `survey` package, and many show `srvyr` as well.
