In 1973 the University of California, Berkeley, let a larger share of men than of women into its graduate school, and there were complaints of bias. The statistician Peter Bickel and two colleagues went department by department and the gap went away. A few leaned against women, about as many against men, and overall women did slightly better than you would expect. Women had applied more to departments that turned most people down. That a pattern can vanish or turn round when you split the data is called Simpson's paradox.

![The page about this data in the R manual](screenshot.png)

*Screenshot of [stat.ethz.ch](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/UCBAdmissions.html), taken 23 Dec 2026.*

## What it's good for

- Show Simpson's paradox with real numbers.
- Ask which comparison is the fair one, and why women applied where they did.

## Getting the data

- Hosted here: [admissions by department and sex](data/admissions.csv).
- At the source: the data comes with the language R as [UCBAdmissions](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/UCBAdmissions.html). The [paper in Science](https://doi.org/10.1126/science.187.4175.398) is about the whole graduate school, and does not print this table.
- Licence: it comes with R, which is under the [GNU General Public License](https://www.r-project.org/Licenses/). The numbers themselves are plain facts. We took the file from the [Rdatasets](https://github.com/vincentarelbundock/Rdatasets) copy.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It is six departments of 101. For the whole graduate school the paper gives 44% for men and 35% for women.
- It shows who was let in and not how good the applications were.
- That departments treated men and women much alike overall does not mean there was no bias earlier on, such as in who was steered to which subject. The authors say so too.
