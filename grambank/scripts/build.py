"""How 2,467 languages work: 195 features of grammar, from Grambank. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
W = "https://raw.githubusercontent.com/grambank/grambank/master/cldf/"; v = pd.read_csv(src(W + "values.csv", 1), usecols=["Language_ID", "Parameter_ID", "Value"], dtype=str); p = pd.read_csv(src(W + "parameters.csv", 2)).set_index("ID"); l = pd.read_csv(src(W + "languages.csv", 3)).set_index("ID")
v = v[v.Value != "?"]; m = v.pivot(index="Language_ID", columns="Parameter_ID", values="Value"); L = l[["Name", "Macroarea", "Family_name", "level", "Latitude", "Longitude"]].copy(); L.columns = ["language", "region", "family", "level", "latitude", "longitude"]; L[["latitude", "longitude"]] = L[["latitude", "longitude"]].round(3); o = L.join(m, how="inner").rename_axis("glottolog_id").reset_index(); o.columns = [c.lower() if c.startswith("GB") else c for c in o]; save(o, "data/languages.csv"); print(o.shape, len(l), o.region.isna().sum(), o.family.isna().sum())
w = v[v.Value.isin(["0", "1"])]; bad = v[v.Value.isin(["2", "3"])].Parameter_ID.unique(); print("not yes/no", bad); g = v.groupby("Parameter_ID").Value.agg(languages="size", yes=lambda s: (s == "1").sum()).reset_index(); g["percent_yes"] = (100 * g.yes / g.languages).round(1).where(~g.Parameter_ID.isin(bad)); g["yes"] = g.yes.where(~g.Parameter_ID.isin(bad)).astype("Int64"); g["question"] = g.Parameter_ID.map(p.Name); g["feature"] = g.Parameter_ID.str.lower(); save(g[["feature", "question", "languages", "yes", "percent_yes"]], "data/features.csv")
z = o[o.gb030.notna()]; r = z.groupby("region").gb030.agg(languages="size", with_gender=lambda s: (s == "1").sum()).reset_index(); r["percent"] = (100 * r.with_gender / r.languages).round(1); save(r.sort_values("percent", ascending=False), "data/gender-by-region.csv"); print(r, (z.gb030 == "1").mean(), len(z)); c = codes = pd.read_csv(src(W + "codes.csv", 4)); print(c[c.Parameter_ID.isin(bad)].to_string())
