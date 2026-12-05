> A DataHub Commons entry: we describe and point to this dataset; Catalyst Cooperative maintains it.

US electricity data is public but scattered across agencies, formats and decades. The Public Utility Data Liberation project (PUDL), run by Catalyst Cooperative, gathers data from the EIA, FERC, EPA and others (power plants, generation, fuel use, costs and emissions), cleans it and links it into one database with over 300 tables ([PUDL viewer](https://data.catalyst.coop/)). Stable releases come out roughly quarterly, and there is a nightly build.

![PUDL Data Viewer](screenshot.png)

*Screenshot of [data.catalyst.coop](https://data.catalyst.coop/), taken 29 Nov 2026.*

## What it's good for

- Which US power plants burned the most coal last year, and what did they emit?
- How does the cost of fuel per megawatt-hour differ between states?

## Getting the data

- One file: [`pudl.duckdb`](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/nightly/pudl.duckdb) (about 9 GB), or `pudl_parquet.zip` (about 12 GB), from the free S3 bucket `pudl.catalyst.coop` (no account needed).
- Cached here: [`data/net-generation-by-fuel.csv`](data/net-generation-by-fuel.csv), US net generation by fuel from 2001 to 2025, summed from the stable [`out_eia923__yearly_generation_fuel_combined.parquet`](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia923__yearly_generation_fuel_combined.parquet) table on 5 Dec 2026.
- Browse and export tables: [data.catalyst.coop](https://data.catalyst.coop/).
- Docs and data dictionary: [docs.catalyst.coop/pudl](https://docs.catalyst.coop/pudl/en/latest/data_access.html). Licence: CC BY 4.0.

## Caveats

- Big files. Start with the viewer or a single Parquet table.
- Nightly builds are less checked; cite a stable release for published work.
- US only.
