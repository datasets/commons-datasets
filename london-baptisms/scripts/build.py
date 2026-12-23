"""Baptisms, burials and plague deaths in London, 1629 to 1710, with boys per 100 girls. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/HistData/Arbuthnot.csv")).rename(columns={"Year": "year", "Males": "boys_baptised", "Females": "girls_baptised", "Plague": "plague_deaths", "Mortality": "burials"}); d["boys_per_100_girls"] = (100 * d.boys_baptised / d.girls_baptised).round(1); save(d[["year", "boys_baptised", "girls_baptised", "boys_per_100_girls", "burials", "plague_deaths"]], "data/baptisms-and-burials.csv")
print(len(d), d.boys_per_100_girls.describe(), (d.boys_baptised > d.girls_baptised).all(), 100 * d.boys_baptised.sum() / d.girls_baptised.sum()); print(d.nsmallest(3, "boys_per_100_girls")[["year", "boys_per_100_girls"]], d.nlargest(3, "boys_per_100_girls")[["year", "boys_per_100_girls"]], d.nlargest(4, "plague_deaths")[["year", "plague_deaths", "burials"]], d[d.duplicated(["boys_baptised", "girls_baptised"], keep=False)])
