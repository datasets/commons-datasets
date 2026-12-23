Google has scanned tens of millions of books. The ngram files count words, and phrases of up to five words, that appear in at least 40 of them, by the year the book came out, in English and several other languages. The Ngram Viewer draws the counts as lines, so you can see a word arrive, spread and fade.

![The Ngram Viewer](screenshot.png)

*Screenshot of [books.google.com/ngrams](https://books.google.com/ngrams/graph?content=he,she&year_start=1850&year_end=2022&corpus=en&smoothing=3), taken 23 Dec 2026.*

## What it's good for

- When did a word come into use, and when did it overtake the word it replaced?
- How did writing change after an event or an invention?

## Getting the data

- Hosted here: ["he" for every "she"](data/he-for-every-she.csv) and [nine words by year](data/words-by-year.csv).
- At the source: [the Ngram Viewer](https://books.google.com/ngrams) for a handful of words at a time, and [the raw files](https://storage.googleapis.com/books/ngrams/books/datasetsv3.html), which are very large. The newest raw files are from February 2020; the viewer, which we used, has a later version that runs to 2022.
- Licence: the raw files are [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Google says graphs and data from the viewer [may be used for any purpose](https://books.google.com/ngrams/info); it would like credit and a link.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The mix of books changes from year to year, with more science and textbooks in some periods and more fiction in others. A change in a word can be a change in the shelf.
- Each book counts once, however many copies it sold.
- We added up lower case and capital first letter for each word, but not words all in capitals. "His", "him" and "her" are not counted.
- Old print is hard for a computer to read, so early years have mistakes. Words that appear in fewer than 40 books are left out.
