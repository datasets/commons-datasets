"""Thirteen sets of points with nearly the same averages, and their statistics. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/jumpingrivers/datasauRus/main/inst/extdata/DatasaurusDozen-Long.tsv"), sep="\t").rename(columns={"dataset": "shape"}); save(d, "data/points.csv")
g = d.groupby("shape"); s = g.agg(points=("x", "size"), average_x=("x", "mean"), average_y=("y", "mean"), spread_x=("x", "std"), spread_y=("y", "std")); s["correlation"] = g[["x", "y"]].apply(lambda t: t.x.corr(t.y)); save(s.round(2).reset_index(), "data/statistics.csv")
print(len(d)); print(s.round(3)); print(d[["x", "y"]].describe())
