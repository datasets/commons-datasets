The Annual Technology Baseline (ATB) puts the lifetime cost of electricity from a new US solar farm at about $45 per megawatt-hour in 2025, from onshore wind at about $37 and from offshore wind at about $104, before tax credits and in 2023 dollars. Its middle projections bring solar and onshore wind down to about $21 by 2050. The ATB comes from the US National Laboratory of the Rockies, called the National Renewable Energy Laboratory (NREL) until December 2025. The 2025 edition, published in September 2026 and corrected in November, gives cost and performance figures for 20 technologies, from gas and nuclear to batteries and geothermal.

![The Electricity ATB data download page, with links to the Excel workbook, summary CSV files and Tableau workbooks](screenshot.png)

*Screenshot of [atb.nlr.gov/electricity/2025/data](https://atb.nlr.gov/electricity/2025/data), taken 18 Dec 2026.*

## What it's good for

- How much does a battery add to the cost of power from a new solar farm, and how fast will that shrink? (To compare with gas, add your own gas price to the ATB's figures for a gas plant.)
- How fast do analysts expect the cost of offshore wind, geothermal or nuclear power to fall, and how wide is the range between cautious and optimistic cases?

## Getting the data

- Hosted here: [cost of electricity by technology](data/lcoe-by-technology.csv), 2023 to 2050, for the case described under Caveats.
- The [data page](https://atb.nlr.gov/electricity/2025/data) links every file. All are stored on the Open Energy Data Initiative (OEDI).
- The [2025 Excel workbook](https://data.openei.org/files/8759/2025_v2_Workbook_11-11-2026.xlsx) (about 8 MB) has a sheet of data and calculations for each technology.
- The summary as one long table: [ATBe.csv](https://oedi-data-lake.s3.amazonaws.com/ATB/electricity/csv/2025/v2.0.0/ATBe.csv) (about 320 MB), with one row per technology, site class, scenario, financial case, metric and year. The same data are on the [OEDI data lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=ATB%2Felectricity%2F) as Parquet, with earlier editions back to 2019.
- The [OEDI submission](https://data.openei.org/submissions/8759) holds earlier versions, model parameters and a Jupyter notebook; the [ATB-calc](https://github.com/NatLabRockies/ATB-calc) code reproduces the calculations.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as stated on the OEDI submission. The ATB site also asks users to accept its [disclaimer](https://atb.nlr.gov/electricity/2025/disclaimer), which offers the data as is.

## Caveats

- The files hosted here are a snapshot taken on 22 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- Every figure depends on the case you pick: three innovation scenarios (conservative, moderate, advanced), financial cases with and without tax credits, cost-recovery periods and site classes. The numbers above are the moderate scenario, with costs falling through research and development only, no tax credits and a 30-year recovery period, for the case the data file flags as default. State your case when you quote one.
- The default case can be an odd one. For hydropower it is a small turbine added to an existing dam, at $172; the 12 hydropower cases run from $78 to $246. For geothermal it is a binary plant, at $94, while the ATB's own definitions page treats a cheaper flash plant ($65) as typical.
- Counting 30 years only is hard on plants that last longer: over 100 years that hydropower case falls to $125.
- These are US costs for a representative new plant, not prices paid on any one project.
- Lazard's widely cited levelized cost of energy report is published only as a PDF, with no downloadable data.
