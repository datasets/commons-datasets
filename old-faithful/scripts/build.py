"""Old Faithful: length of 272 eruptions and the wait until the next one. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/faithful.csv")); d.columns = ["number", "eruption_minutes", "wait_minutes"]; save(d, "data/eruptions.csv"); d["long"] = d.eruption_minutes >= 3; print(len(d), d.groupby("long").wait_minutes.agg(["mean", "size", "min", "max"]), d.eruption_minutes.agg(["min", "max"]), d.wait_minutes.agg(["min", "max", "mean"])); print(d[d.eruption_minutes.between(2.5, 3.5)].shape)
