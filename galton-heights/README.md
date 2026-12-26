In the 1880s Francis Galton offered prizes to families in Britain who sent him their records, heights included. He saw that very tall parents have children who are tall, but less so, and that very short parents have children who are short, but less so. He called it regression towards mediocrity, and the word stuck to the whole method of fitting a line. These are the measurements in his notebook, typed up in 2001.

![The page for the data in the HistData package](screenshot.png)

*Screenshot of [friendly.github.io/HistData](https://friendly.github.io/HistData/reference/GaltonFamilies.html), taken 23 Dec 2026.*

## What it's good for

- Learn regression on the data it was named for.
- See why extremes tend to be followed by something more ordinary, in heights, exam marks or sport.

## Getting the data

- Hosted here: [every child](data/children.csv) and [averages by height of parents](data/averages.csv).
- At the source: [the HistData package](https://friendly.github.io/HistData/reference/GaltonFamilies.html) for R. James Hanley has [photographs of the notebook and the story](https://jhanley.biostat.mcgill.ca/galton/). Beverly Shipley, then a graduate student at University College London, found it and typed it up in 2001.
- We left out the size of the family and the order of the children, and added the scaled heights.
- Licence: the HistData package is under the [GNU General Public License](https://cran.r-project.org/package=HistData). The figures themselves are historical facts, long out of copyright. We took the file from the [Rdatasets](https://github.com/vincentarelbundock/Rdatasets) copy of the package.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The notebook has 963 children. The 29 with no height in numbers, most with a word such as "tall", are not in the data.
- Heights were sent in by the families, many of them rounded, and the families were not a random sample.
- Brothers and sisters are not independent cases: some families have up to 15 children.
- Galton collected this to study how traits are passed on. He coined the word eugenics and campaigned for it, and his work was used to justify great harm.
