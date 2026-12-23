"""New York street trees in 2015, counted by species, borough and neighbourhood by the city data service. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
Y = "https://data.cityofnewyork.us/resource/uvpi-gqnh.json?"
s = pd.read_json(src(Y + "$select=spc_common,spc_latin,boroname,status,count(*)%20as%20trees&$group=spc_common,spc_latin,boroname,status&$limit=5000", 1)); n = pd.read_json(src(Y + "$select=nta_name,nta,boroname,status,count(*)%20as%20trees&$group=nta_name,nta,boroname,status&$limit=5000", 2))
a = s[s.status == "Alive"].copy(); a["species"] = a.spc_common.fillna("not recorded"); a["latin_name"] = a.spc_latin.fillna("")
k = a.pivot_table(index=["species", "latin_name"], columns="boroname", values="trees", aggfunc="sum", fill_value=0); k.columns = [c.lower().replace(" ", "_") for c in k.columns]; b = list(k.columns); k["trees"] = k[b].sum(axis=1); k["percent"] = (100 * k.trees / k.trees.sum()).round(1); k = k.sort_values("trees", ascending=False).reset_index(); k["species"] = k.species.str[:1].str.upper() + k.species.str[1:]; save(k[["species", "latin_name", "trees", "percent"] + b], "data/trees-by-species.csv")
n["trees"] = n.trees.astype(int); n["boroname"] = n.nta.map(n.groupby(["nta", "boroname"]).trees.sum().reset_index().sort_values("trees").groupby("nta").boroname.last()); q = n.pivot_table(index=["nta_name", "nta", "boroname"], columns="status", values="trees", aggfunc="sum", fill_value=0).reset_index().rename(columns={"nta_name": "neighbourhood", "nta": "area_code", "boroname": "borough", "Alive": "alive", "Dead": "dead", "Stump": "stumps"}).sort_values("alive", ascending=False); save(q[["neighbourhood", "area_code", "borough", "alive", "dead", "stumps"]], "data/trees-by-neighbourhood.csv")
print(s.trees.sum(), s.groupby("status").trees.sum().to_dict(), len(k), k.trees.sum()); print(k.head(13).to_string()); print(k[b].sum()); print(len(q), q.head(3), q.alive.sum())
