On Open Library, more than 60,000 people have said they want to read *Atomic Habits*. Fewer than 2,000 say they have read it. Across all books there are about six "want to read" for every "already read". These lists are one small file in the monthly dumps of Open Library, the Internet Archive's catalogue of books that anyone can edit.

![The data dumps page on Open Library](screenshot.png)

*Screenshot of [openlibrary.org/developers/dumps](https://openlibrary.org/developers/dumps), taken 1 Jan 2027.*

## What it's good for

- Which books do people mean to read and never finish?
- Match a messy list of titles or ISBNs to works, authors and editions, without paying for a library catalogue.

## Getting the data

- At the source: [the dumps page](https://openlibrary.org/developers/dumps), made new every month. [Editions](https://openlibrary.org/data/ol_dump_editions_latest.txt.gz) is about 12.7 GB, [works](https://openlibrary.org/data/ol_dump_works_latest.txt.gz) 4.1 GB, [authors](https://openlibrary.org/data/ol_dump_authors_latest.txt.gz) 0.8 GB, and the [reading log](https://openlibrary.org/data/ol_dump_reading-log_latest.txt.gz) 128 MB. All are gzipped, tab-separated text.
- [Older dumps](https://archive.org/details/ol_exports?sort=-publicdate) are on the Internet Archive, also as torrents, which can be faster.
- Terms: there is no formal licence. The [licensing page](https://openlibrary.org/developers/licensing) says the Internet Archive "does not assert any new copyright or other proprietary rights over any of the material in the Open Library database", and warns that some contributions may have rights attached. So we link to the data and don't host it.

## Caveats

- The counts are from the reading log of 30 November 2026, with 13.5 million entries since 2017.
- People who use Open Library's lists are not typical readers, and few go back to mark a book as read.
- Anyone can edit the catalogue, so expect duplicates and odd titles.
- Most files hold JSON in the last column of a tab-separated table. Dates and names are as contributors typed them.
