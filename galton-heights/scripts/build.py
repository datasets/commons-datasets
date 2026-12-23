"""Heights of 934 grown children and their parents from Galton's notebook, and averages by height of parents. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/HistData/GaltonFamilies.csv"), dtype={"family": str}).rename(columns={"father": "father_inches", "mother": "mother_inches", "midparentHeight": "parents_inches", "gender": "sex", "childHeight": "child_inches"}); d["parents_inches"] = ((d.father_inches + 1.08 * d.mother_inches) / 2).round(2)
d["child_scaled_inches"] = d.child_inches.where(d.sex == "male", 1.08 * d.child_inches).round(2); save(d[["family", "father_inches", "mother_inches", "parents_inches", "sex", "child_inches", "child_scaled_inches"]], "data/children.csv")
b = d.assign(k=d.parents_inches.round().clip(65, 73)).groupby("k"); a = b.agg(children=("k", "size"), parents_inches=("parents_inches", "mean"), child_scaled_inches=("child_scaled_inches", "mean")).round(1).reset_index(drop=True); save(a, "data/averages.csv")
import numpy as np; print(len(d), d.family.nunique(), d[["parents_inches", "child_scaled_inches"]].mean(), np.polyfit(d.parents_inches, d.child_scaled_inches, 1), d.parents_inches.corr(d.child_scaled_inches)); print(a, d.parents_inches.describe(), d.child_scaled_inches.describe())
