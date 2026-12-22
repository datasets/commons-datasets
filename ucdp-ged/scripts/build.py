"""Deaths and events by country, year and type of violence, from UCDP GED 26.1 (39 MB zip). Needs pandas.
Run from the entry folder: python3 scripts/build.py [local copy of the zip]"""
import io, sys, urllib.request, zipfile
import pandas as pd
SRC = "https://ucdp.uu.se/downloads/ged/ged261-csv.zip"
z = zipfile.ZipFile(sys.argv[1] if len(sys.argv) > 1 else io.BytesIO(urllib.request.urlopen(urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read()))
d = pd.read_csv(z.open(z.namelist()[0]), usecols=["id", "year", "type_of_violence", "country", "country_id", "region", "best", "low", "high", "deaths_civilians"], low_memory=False)
d["type"] = d.type_of_violence.map({1: "State-based", 2: "Non-state", 3: "One-sided"})
A = dict(events=("id", "size"), deaths_best=("best", "sum"), deaths_low=("low", "sum"), deaths_high=("high", "sum"))
c = d.groupby(["country", "country_id", "region", "year", "type"], as_index=False).agg(**A, civilian_deaths=("deaths_civilians", "sum"))
c.to_csv("data/deaths-by-country-year.csv", index=False, lineterminator="\n")
y = d.groupby("year", as_index=False).agg(**A)
for k, n in (("State-based", "state_based"), ("Non-state", "non_state"), ("One-sided", "one_sided")): y[n] = y.year.map(d[d.type == k].groupby("year").best.sum())
y["deaths_best_thousands"] = (y.deaths_best / 1000).round(1)
y.to_csv("data/deaths-by-year.csv", index=False, lineterminator="\n")
print(len(d), len(c), d.best.sum()); print(y.tail(6).to_string())
