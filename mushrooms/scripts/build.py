"""Mushrooms: 8,124 made-up samples of 23 species, with the letters written out. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import io, zipfile
def z(p, n):
    f = zipfile.ZipFile(p); return f.read(n)

p = src("https://archive.ics.uci.edu/static/public/73/mushroom.zip"); t = z(p, "agaricus-lepiota.names").decode("latin1"); t = t[t.index("7. Attribute Information"):t.index("8. Missing Attribute")]; M = []
for m in re.finditer(r"\d+\. ([a-z\-]+)\??:\s+(.*?)(?=\n\s+\d+\. |\Z)", t, re.S): M.append((m[1].replace("-", "_"), {v: k.replace("-", " ") for k, v in re.findall(r"([a-z\-]+)=(.)", m[2])}))
d = pd.read_csv(io.BytesIO(z(p, "agaricus-lepiota.data")), header=None, names=["edible"] + [k for k, _ in M]); d["edible"] = d.edible.map({"e": "true", "p": "false"})
for k, v in M: assert set(d[k]) - {"?"} <= set(v), (k, set(d[k]) - set(v)); d[k] = d[k].map(v)
d["bruises"] = d.bruises.map({"bruises": "true", "no": "false"}); d["stalk_root"] = d.stalk_root.replace("missing", None); save(d, "data/mushrooms.csv")
e = d.assign(e=d.edible == "true").groupby("odor").e.agg(samples="size", edible="sum").reset_index(); e["poisonous"] = e.samples - e.edible; e["percent_poisonous"] = (100 * e.poisonous / e.samples).round().astype(int); e = e.sort_values(["percent_poisonous", "samples"], ascending=False); e["odor"] = e.odor.str.capitalize().replace({"None": "No smell"}); save(e.rename(columns={"odor": "smell"}), "data/poisonous-by-smell.csv")
print(len(M), len(d), d.edible.value_counts().to_dict(), e, d.isna().sum()[lambda s: s > 0]); print({c: d[c].nunique() for c in d}); n = d[d.odor == "none"]; print(pd.crosstab(n.spore_print_color, n.edible))
