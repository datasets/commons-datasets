"""Halloween candy: 85 sweets and how often each beat another in an online vote. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/fivethirtyeight/data/master/candy-power-ranking/candy-data.csv"), encoding="utf-8"); d = d.rename(columns={"competitorname": "candy", "peanutyalmondy": "nuts", "crispedricewafer": "wafer", "pluribus": "many_in_a_bag", "sugarpercent": "sugar_rank", "pricepercent": "price_rank", "winpercent": "percent_won"}); d["candy"] = d.candy.str.replace("\u00d5", "'").str.replace("Õ", "'"); B = ["chocolate", "fruity", "caramel", "nuts", "nougat", "wafer", "hard", "bar", "many_in_a_bag"]
for b in B: d[b] = d[b].map({1: "true", 0: "false"})
d[["sugar_rank", "price_rank"]] = (100 * d[["sugar_rank", "price_rank"]]).round().astype(int); d["percent_won"] = d.percent_won.round(1); d = d.sort_values("percent_won", ascending=False); save(d, "data/candies.csv"); r = [(n, int((d[b] == "true").sum()), round(d[d[b] == "true"].percent_won.mean(), 1), round(d[d[b] == "false"].percent_won.mean(), 1)) for b, n in zip(B, ["Chocolate", "Fruit flavour", "Caramel", "Nuts or peanut butter", "Nougat", "Wafer or crisped rice", "Hard candy", "Bar", "Many in a bag"])]; r = pd.DataFrame(r, columns=["feature", "candies", "percent_won_with", "percent_won_without"]).sort_values("percent_won_with", ascending=False); save(r, "data/won-by-feature.csv"); print(r); print(d[["candy", "chocolate", "percent_won"]].to_string())
