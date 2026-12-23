"""Concrete strength: 1,030 tests with the mix, age and strength. Needs pandas and xlrd. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(src("https://archive.ics.uci.edu/static/public/165/concrete+compressive+strength.zip")); d = pd.read_excel(io.BytesIO(z.read("Concrete_Data.xls"))); print(list(d)); d.columns = ["cement", "blast_furnace_slag", "fly_ash", "water", "superplasticizer", "coarse_aggregate", "fine_aggregate", "age_days", "strength_mpa"]; d = d.round(2); d["water_cement_ratio"] = (d.water / d.cement).round(2); save(d, "data/mixes.csv")
a = d.groupby("age_days").strength_mpa.agg(tests="size", average_mpa="mean").round(1).reset_index(); save(a, "data/strength-by-age.csv"); print(a, len(d), d.duplicated().sum(), z.read("Concrete_Readme.txt").decode("latin1")[:3500]); x = d[d.age_days == 28]; b = x.groupby(pd.cut(x.water / x.cement, [0, .4, .5, .6, .7, .8, 1, 2])).strength_mpa.agg(["size", "mean"]).round(1); b = b.reset_index(); b.columns = ["water_per_cement", "tests", "average_mpa"]; b["water_per_cement"] = ["0.4 or less", "0.4 to 0.5", "0.5 to 0.6", "0.6 to 0.7", "0.7 to 0.8", "0.8 to 1", "Over 1"]; save(b, "data/strength-by-water.csv"); print(b)
