US-listed companies have to say where their sales come from, but each one does it in its own words and its own table inside the annual report. This dataset pulls those splits out of SEC EDGAR 10-K and 20-F filings into one table: for each company and fiscal year, the revenue it reported for each country or region and its share of the total. Our copy, version 1.4.0 of 12 December 2026, covers 410 companies over fiscal years 2023 to 2026 in about 9,900 rows; nearly 80 of the companies report a separate China line. The source has grown since: version 1.9.1, of 26 December, covers about 580 companies back to fiscal 2016 in about 24,000 rows. It is built by MetricsHour with an open-source parser.

![Zenodo record for the SEC EDGAR geographic revenue dataset](screenshot.png)

*Screenshot of [zenodo.org/records/25126033](https://zenodo.org/records/25126033), taken 13 Dec 2026.*

## What it's good for

- Which large US-listed companies get the biggest share of their revenue from China, and how has that share moved since fiscal 2023?
- How exposed is a sector, such as semiconductors or medical devices, to sales outside the United States, and so to tariffs and exchange rates?

## Getting the data

- Hosted here: [China's share of revenue](data/china-share-of-revenue.csv) for every company and year that reports it, [the 12 companies on the chart](data/china-share-selected.csv), and [the full table](data/geo-revenue-lines.csv) (1.2 MB).
- From the [Zenodo record](https://doi.org/10.5281/zenodo.24744818) (this link always resolves to the latest version, where the main file is now a compressed .csv.gz), no sign-up. The version 1.4.0 files: [geo_revenue_lines_filtered.csv](https://zenodo.org/records/25126033/files/geo_revenue_lines_filtered.csv) (about 1.2 MB), one row per reported line with ticker, CIK, fiscal year, line type, label as reported, amount, share of total, change in share from the year before, ISO country codes where the label is a country, and the filing's accession number and date; and [geo_revenue_directory.csv](https://zenodo.org/records/25126033/files/geo_revenue_directory.csv) (about 60 KB), one row per company at its latest fiscal year with name and total revenue.
- The parser that builds it, which can be run on other tickers, is [edgar-geo-revenue on GitHub](https://github.com/Metricshour/edgar-geo-revenue) (MIT). It reads the filings from SEC EDGAR's public APIs.
- Licence: MIT, as stated on the Zenodo record and in its LICENSE file.

## Caveats

- The files hosted here are a snapshot taken on 23 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- China's share depends on how each company counts. Many chip firms go by where the customer has its head office, is billed or takes delivery, and the goods may be sold on elsewhere. The same company can also change its method: Nvidia first reported 13% for its 2025 year, counting by billing address, then 19%, counting by head office.
- Our copy is version 1.4.0. For more companies, or years before 2023, get version 1.9.1 or later from Zenodo. The figures on our chart are the same in 1.9.1.
- For companies that don't report in dollars, such as ASML, TSMC, Sony and Novo Nordisk, the amounts look converted to US dollars even though the currency column says otherwise. The shares are not affected.
- For 44 company-years the source gives the end date of a later year. We blanked those in the China file and left them in the full table.
- Not every row is revenue by place: about 4,900 rows are geographic revenue, about 2,800 are business-segment revenue and about 2,200 are long-lived assets by location. Filter on `line_type`.
- Labels are as each company reports them, so one firm splits by country and another only into "United States" and "International". Shares from different firms are not always comparable, and catch-all lines such as "Other" can be large.
- Fiscal years are the company's own: Nvidia's fiscal 2025 ended in January 2025, Apple's in September 2025.
- The 410 companies are a selection, not every listed company, and the parser's own audit found that many filers give no usable geographic split.

