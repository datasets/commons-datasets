"""Levelized cost of electricity by technology from the 2025 ATB (v2.0.0): moderate scenario, costs falling through R&D only, no tax credits,
30-year recovery, the case flagged as default in the data file. Needs pandas and pyarrow. Run from the entry folder: python3 scripts/build.py"""
import io, urllib.request
import pandas as pd
SRC = "https://oedi-data-lake.s3.amazonaws.com/ATB/electricity/parquet/2025/v2.0.0/ATBe.parquet"
req = urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"})
a = pd.read_parquet(io.BytesIO(urllib.request.urlopen(req, timeout=100).read()))
NAME = {"LandbasedWind": "Onshore wind", "UtilityPV": "Solar farm", "Utility-Scale PV-Plus-Battery": "Solar farm with battery", "CommPV": "Commercial rooftop solar",
 "CSP": "Concentrated solar", "Geothermal": "Geothermal (binary plant)", "OffShoreWind": "Offshore wind", "ResPV": "Home rooftop solar", "Hydropower": "Small hydro at an existing dam", "Biopower": "Biomass", "Nuclear": "Nuclear (large reactor)"}
q = a[(a.core_metric_parameter == "LCOE") & (a.scenario == "Moderate") & (a.core_metric_case == "R&D") & (a.crpyears.astype(int) == 30) & (a.default.astype(int) == 1) & a.technology.isin(NAME)]
q = q[(q.technology != "OffShoreWind") | (q.techdetail == "Class3")]  # fixed-bottom turbines, not floating
q = q.assign(technology=q.technology.map(NAME), year=q.core_metric_variable.astype(int))
print(q.groupby(["technology", "year"]).size().max())
o = q.groupby(["technology", "display_name", "year"], as_index=False).value.first().rename(columns={"display_name": "atb_case", "value": "lcoe_usd_per_mwh"})
o["lcoe_usd_per_mwh"] = o.lcoe_usd_per_mwh.round(1)
o["lcoe_whole_usd"] = o.lcoe_usd_per_mwh.round().astype(int)
o = o[o.year <= 2050].sort_values(["technology", "year"])
o.to_csv("data/lcoe-by-technology.csv", index=False, lineterminator="\n")
print(o[o.year.isin([2025, 2030, 2050])].pivot(index="technology", columns="year", values="lcoe_usd_per_mwh"))
