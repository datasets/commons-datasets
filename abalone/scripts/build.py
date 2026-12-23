"""Abalone: size, weight and rings of 4,177 sea snails. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://archive.ics.uci.edu/static/public/1/data.csv")); d.columns = ["sex", "length_mm", "diameter_mm", "height_mm", "whole_weight_g", "meat_weight_g", "gut_weight_g", "shell_weight_g", "rings"]; X = d.columns[1:8]; d[X] = (d[X] * 200).round(1); d["sex"] = d.sex.map({"M": "male", "F": "female", "I": "infant"}); print(d.describe().round(1), d.duplicated().sum()); d["height_mm"] = d.height_mm.mask(d.height_mm == 0); save(d, "data/abalones.csv")
g = d.groupby("rings").whole_weight_g.agg(abalones="size", lightest_tenth_g=lambda s: s.quantile(.1), middle_g="median", heaviest_tenth_g=lambda s: s.quantile(.9)).round(0).astype(int).reset_index(); g = g[g.rings.between(3, 20)]; save(g, "data/weight-by-rings.csv"); print(g)
