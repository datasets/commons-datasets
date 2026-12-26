In December 2026 the typical website's home page sent 2,900 kilobytes to a desktop computer, six times the 468 kilobytes of November 2010. On a phone it sent 2,565. Both peaked in May 2026 and have slipped by 4 to 5% since. The heavier a page, the longer it takes to load on a slow connection and the more of a phone's data allowance it uses. The HTTP Archive, a non-profit project, measures this by opening the home pages of popular websites, now millions of them each month, and adding up everything they send: text, pictures, code and fonts.

![The HTTP Archive's chart of total kilobytes per home page, desktop and mobile, 2010 to 2026](screenshot.png)

*Screenshot of [httparchive.org](https://httparchive.org/reports/page-weight?start=earliest&end=latest), taken 26 Dec 2026. The lines are the medians; the shading covers the middle half of pages. The letters mark changes to the test or the list of sites.*

## What it's good for

- Is my home page heavy? Compare it with the middle one, or with the heaviest tenth: over 12,300 kilobytes on desktop in November 2026. (December's figure, 13,600, jumped in the month the test changed.)
- How much lighter are the pages websites send to phones? The typical one was 12% lighter than on desktop in December 2026.

## Getting the data

- At the source: [the figures](https://cdn.httparchive.org/reports/bytesTotal.json), one JSON file (16 KB compressed), with a new month added after each run. It had 557 entries on 26 December 2026, one for each run on desktop or mobile. Runs were usually twice a month until the end of 2018 and have been monthly since. `p50` is the median; `p10`, `p25`, `p75` and `p90` are the sizes that 10, 25, 75 and 90% of home pages stay under. We don't host a copy, because the data has no formal licence.
- The [report](https://httparchive.org/reports/page-weight) draws the same figures as a chart, and splits the weight into images, code, fonts and video.
- For more detail: the results for every page are in a [public BigQuery database](https://httparchive.org/docs/guides/getting-started/), which needs a Google account. The yearly [Web Almanac](https://almanac.httparchive.org/en/2025/page-weight) explains the figures and covers pages other than home pages.
- Licence: none stated for the data. The [open licence on the project's code](https://github.com/HTTPArchive/httparchive.org/blob/main/LICENSE) (Apache 2.0) doesn't mention it. A maintainer [wrote in September 2026](https://discuss.httparchive.org/t/licence-and-preferred-attribution-for-technology-report-data/3117/2): “We’re happy (and encourage!) people to use the data and attribution is appreciated, but not required”, and “for the aggregate stats that the HTTP Archive produces we’re happy for it to be re-used.” Credit: HTTP Archive, httparchive.org.

## Caveats

- These are home pages only. Other pages are lighter: in July 2025 the typical one was 1,963 kilobytes on desktop, against 2,862 for a home page, says the [Web Almanac](https://almanac.httparchive.org/en/2025/page-weight).
- The list of websites has changed, so part of the rise may come from testing different sites. It [began](https://github.com/HTTPArchive/legacy.httparchive.org/blob/master/news.php) with about 17,000 sites on desktop, and on mobile with only the top 100 in May 2011. Since July 2018 it has come from Google's Chrome User Experience Report. The mobile median rose 30% between 15 December 2018 and 1 January 2019, when the list grew from [1.2 to 4 million sites](https://cdn.httparchive.org/reports/numUrls.json).
- The test has changed too. Until October 2012 it stopped counting once a page had loaded; since then it waits until the page goes quiet, and the desktop median rose 8% in the first run done that way. So part of the sixfold rise is the test. In December 2026 the desktop test stopped slowing its internet connection, so compare that month with care. The source keeps a [list of changes](https://github.com/HTTPArchive/httparchive.org/blob/main/public/static/json/changelog.json).
- Each page is opened as a first-time visitor would see it, from the United States. Whatever sits behind a login isn't measured.
- A few runs are missing, among them 1 December 2013, which the source removed because of a browser fault, and desktop in January 2017 and April 2019.
- A kilobyte here is 1,024 bytes. Sizes are as sent, so compressed files count at their compressed size.
- Dates in the file are written 2026_12_01, and a command-line download may arrive compressed: with `curl`, add `--compressed`.
