"""CO2 by country and year from Our World in Data (21 MB CSV): the columns that come from the Global Carbon Budget. Needs pandas. Run from the entry folder."""
import csv, io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://catalog.ourworldindata.org/emissions/owid_co2/owid_co2.csv"), low_memory=False)
C = ["co2", "co2_per_capita", "cumulative_co2", "coal_co2", "oil_co2", "gas_co2", "cement_co2", "flaring_co2", "land_use_change_co2", "consumption_co2"]
e = d[d.co2.notna()][["country", "iso_code", "year"] + C]
e = e.round(3)
save(e, "data/co2-by-country.csv")
NAME = {"United States": "United States", "European Union (27)": "European Union", "China": "China", "India": "India"}
c = d[d.country.isin(NAME) & d.cumulative_co2.notna() & (d.year >= 1850)][["country", "year", "cumulative_co2"]]
save(c.assign(country=c.country.map(NAME), cumulative_co2_billion_tonnes=(c.cumulative_co2 / 1000).round(2)).drop(columns="cumulative_co2"), "data/cumulative-co2.csv")
print(len(e), e.country.nunique(), e.year.min(), e.year.max()); print(c[c.year == 2025])
