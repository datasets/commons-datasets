"""Diamonds: price, weight and quality of 53,940 cut diamonds. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/tidyverse/ggplot2/main/data-raw/diamonds.csv")); d.columns = ["carat", "cut", "colour", "clarity", "depth_percent", "table_percent", "price_usd", "length_mm", "width_mm", "height_mm"]; Z = ["length_mm", "width_mm", "height_mm"]; print((d[Z] == 0).sum(), (d[Z] > 20).sum(), d.duplicated().sum()); d[Z] = d[Z].mask(d[Z] == 0); save(d, "data/diamonds-list.csv")
K = ["Fair", "Good", "Very Good", "Premium", "Ideal"]; g = d.groupby("cut").agg(diamonds=("price_usd", "size"), average_price_usd=("price_usd", "mean"), average_carat=("carat", "mean")).reindex(K); one = d[d.carat.between(1, 1.05)]; g["one_carat_diamonds"] = one.groupby("cut").size(); g["one_carat_price_usd"] = one.groupby("cut").price_usd.mean(); g = g.round({"average_price_usd": 0, "average_carat": 2, "one_carat_price_usd": 0}).astype({"average_price_usd": int, "one_carat_price_usd": int}).reset_index(); save(g, "data/price-by-cut.csv"); print(g.to_string()); print(one.groupby("cut").price_usd.median(), d.price_usd.agg(["min", "max", "median"]), d.carat.agg(["min", "max"])); h = d.groupby(d.carat.round(1)).price_usd.agg(["size", "median"]); print(h.head(25))
