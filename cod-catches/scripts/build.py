"""Cod caught off Newfoundland and Labrador each year, 1508 to 2019. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://ourworldindata.org/grapher/long-term-cod-catch.csv")).iloc[:, 1:]; d.columns = ["year", "tonnes"]; save(d, "data/cod-catches.csv")
print(len(d), d.year.min(), d.year.max(), d.year.is_unique, d.nlargest(3, "tonnes"), d.tonnes.sum()); q = d.groupby(d.year // 50 * 50).tonnes.agg(["mean", "max"]).round(); print(q); print(d[d.year.between(1960, 1996)].to_string()); print(d[(d.year < 1950)].nlargest(5, "tonnes"))
