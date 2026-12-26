In December 2026 the typical website's home page sent about 2,900 kilobytes to a desktop computer, six times the 470 or so of November 2010. On a phone it sent about 2,600. Both peaked in May 2026 and had slipped by 2 to 3% by November. The heavier a page, the longer it takes to load on a slow connection and the more of a phone's data allowance it uses. The HTTP Archive, a non-profit project, measures this by opening the home pages of popular websites, now millions of them each month, and adding up everything they send: text, pictures, code and fonts.

![The HTTP Archive's chart of total kilobytes per home page, desktop and mobile, 2010 to 2026](screenshot.png)

*Screenshot of [httparchive.org](https://httparchive.org/reports/page-weight?start=earliest&end=latest), taken 26 Dec 2026. The lines are the medians; the shading covers the middle half of pages. The letters mark changes to the test or the list of sites.*

## What it's good for

- Is my home page heavy? Compare it with the middle one, or with the heaviest tenth: over 12,300 kilobytes on desktop in November 2026. (December's figure, 13,600, jumped in the month the test changed.)
- How much lighter are the pages websites send to phones? The typical one was about 12% lighter than on desktop in late 2026.

## Getting the data

- Hosted here: [page weight by date and device](data/page-weight.csv), one row for each test run on desktop or mobile, 557 in all. It gives the median, the sizes that a tenth, a quarter, three quarters and nine tenths of home pages stay under, and how many pages were tested.
- At the source: the same [sizes](https://cdn.httparchive.org/reports/bytesTotal.json) (JSON, 16 KB compressed) and [numbers of pages tested](https://cdn.httparchive.org/reports/numUrls.json) (JSON), with a new month added after each run.
- The [report](https://httparchive.org/reports/page-weight) draws the same figures as a chart, and splits the weight into images, code, fonts and video.
- For more detail: the results for every page are in a [public BigQuery database](https://httparchive.org/docs/guides/getting-started/), which needs a Google account and bills by the amount of data your query scans, beyond a free monthly amount. The [Web Almanac](https://almanac.httparchive.org/en/2025/page-weight), published most years, explains the figures and covers pages other than home pages.
- Licence: no formal one, but the makers allow reuse. The [open licence on the project's code](https://github.com/HTTPArchive/httparchive.org/blob/main/LICENSE) (Apache 2.0) doesn't mention the data. A maintainer [wrote in September 2026](https://discuss.httparchive.org/t/licence-and-preferred-attribution-for-technology-report-data/3117/2): “for the aggregate stats that the HTTP Archive produces we’re happy for it to be re-used.” Credit is appreciated, not required: HTTP Archive, httparchive.org. Content copied from the websites themselves may have its own terms.

## Caveats

- Our copy is a snapshot taken on 26 Dec 2026. We don't maintain it: go to the source for updates.
- These are home pages only. Other pages are lighter: in July 2025 the typical one was about 2,000 kilobytes on desktop, against 2,900 for a home page, says the [Web Almanac](https://almanac.httparchive.org/en/2025/page-weight).
- The list of websites has changed, so part of the rise may come from testing different sites. It [began](https://github.com/HTTPArchive/legacy.httparchive.org/blob/master/news.php) with about 17,000 sites on desktop, and on mobile with only the top 100 in May 2011. Since July 2018 it has come from Google's Chrome User Experience Report; that switch cut the medians by 12% on desktop and 20% on mobile. The mobile median rose 30% between 15 December 2018 and 1 January 2019, when its list grew from 1.2 to 4 million sites. The desktop list had grown in the same way a run earlier, and its median rose 17%.
- The test has changed too. Until October 2012 it stopped counting once a page had loaded; since then it waits until the page goes quiet, and the desktop median rose 8% in the first run done that way. So part of the sixfold rise is the test.
- The rise is more than those changes, though. Leave out every run where the test or the list changed, and the desktop median still grew roughly four to six times, depending on which runs you count. From January 2019, after the biggest jumps, to November 2026 the median grew by about 60% on both desktop and mobile, though the list of sites kept growing.
- Don't read much into mobile's rise before 2019: it started with 100 sites, and the test and list changed several times.
- Compare December 2026 with care. The desktop test stopped slowing its internet connection, and the test machines moved to a different type of processor (ARM), which may affect mobile too. Both medians fell by about 2% that month. The source keeps a [list of changes](https://github.com/HTTPArchive/httparchive.org/blob/main/public/static/json/changelog.json).
- Each page is opened as a first-time visitor would see it, from the United States. Whatever sits behind a login isn't measured.
- The dip in 2017 is probably the test, not the web. In May 2017 the test machines moved to Linux and the desktop median fell 13%; it jumped back 15% in August, with no change recorded.
- Runs were usually twice a month until the end of 2018 and have been monthly since. A few are missing, among them 1 December 2013, which the source removed because of a browser fault, and desktop in January 2017 and April 2019.
- A kilobyte here is 1,024 bytes. Sizes are as sent, so compressed files count at their compressed size.
- Our changes: we put the two source files together, gave the columns plain names (`p50` is `median_kb`, `client` is `device`) and wrote dates as 2026-12-01. No values were changed.
