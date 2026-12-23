"""Average PISA scores by country, 2000 to 2025, from the OECD by way of Our World in Data. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://ourworldindata.org/grapher/average-performance-of-15-year-olds-in-mathematics-reading-and-science.csv?csvType=full")); d.columns = ["place", "code", "year", "mathematics", "science", "reading"]
d["code"] = d.code.replace("OECD_MEMBERS", None); d = d[["place", "code", "year", "mathematics", "reading", "science"]].round(1).sort_values(["place", "year"]); save(d, "data/scores.csv")
print(len(d), d.place.nunique(), d.year.value_counts().sort_index().to_dict()); print(d[d.year == 2025].sort_values("mathematics", ascending=False).head(12)); print(d[d.place.isin(["Finland", "OECD countries", "United Kingdom", "Singapore", "Estonia"])].pivot(index="year", columns="place", values="mathematics")); print(d[d.code.isna()].place.unique())
p = d.pivot(index="place", columns="year", values="mathematics"); print((p[2025] - p[2006]).dropna().sort_values()); print((p[2025] - p[2012]).dropna().lt(0).agg(["sum", "size"]))
