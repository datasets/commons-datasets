FRED, short for Federal Reserve Economic Data, is the St. Louis Fed's free database of economic time series: GDP, inflation, unemployment, interest rates, exchange rates, house prices and much more, for the US and other countries. It [began in April 1991](https://www.stlouisfed.org/open-vault/2021/april/fred-database-marks-30th-anniversary) as a dial-in bulletin board with 30 series, and had more than 300 by 1993. On 13 December 2026 the [site](https://fred.stlouisfed.org/) said it held 853,000 series from 127 sources, gathered from agencies such as the Bureau of Economic Analysis, the Bureau of Labor Statistics, the Census Bureau and the Federal Reserve Board, as well as international and private publishers.

![FRED categories page listing groups of economic series with their counts](screenshot.png)

*Screenshot of [fred.stlouisfed.org/categories](https://fred.stlouisfed.org/categories), taken 13 Dec 2026.*

## What it's good for

- How have US inflation, unemployment and interest rates moved together since the 1950s?
- What were the figures as first published, before revisions? The companion archive [ALFRED](https://alfred.stlouisfed.org/) keeps past vintages of each series.

## Getting the data

- Each series has a page with a chart and download buttons, for example [GDP](https://fred.stlouisfed.org/series/GDP). Browse by [category](https://fred.stlouisfed.org/categories) or [source](https://fred.stlouisfed.org/sources).
- Any series downloads as CSV with no key from a fixed address, `fredgraph.csv?id=<series id>`; for example [US GDP](https://fred.stlouisfed.org/graph/fredgraph.csv?id=GDP), quarterly from 1947.
- The [FRED API](https://fred.stlouisfed.org/docs/api/fred/) returns series, observations, releases, sources and tags as JSON or XML. It needs an [API key](https://fred.stlouisfed.org/docs/api/api_key.html), which you request after creating a free FRED account. [Version 2](https://fred.stlouisfed.org/docs/api/fred/v2/index.html) adds a bulk call that returns every series in a release at once.
- Licence: there is no single licence. Under the [terms of use](https://fred.stlouisfed.org/legal/), each series keeps the rights of its original source and is labelled beneath its chart as "Public Domain: Citation requested", "Copyrighted: Citation required" or "Copyrighted: Pre-approval required". The St. Louis Fed says it cannot grant permission for third-party data.

## Caveats

- Check each series' label before reusing it: pre-approval series may only be used for personal or non-commercial educational purposes without the owner's permission, and the terms forbid using FRED content to train machine learning systems.
- FRED republishes other agencies' figures; for definitions and revisions, the original source's documentation is the reference.

