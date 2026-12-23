"""All ESCO occupations with their titles in 28 languages, from the ESCO API (31 calls). Needs pandas. Run from the entry folder."""
import io, json, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
URL = "https://ec.europa.eu/esco/api/search?type=occupation&language=en&selectedVersion=v1.2.1&limit=100&offset="
r = []
for i in range(31):  # offset counts pages, not records
    r += json.load(open(f"{sys.argv[1]}/p{i}.json") if len(sys.argv) > 1 else fetch(URL + str(i)))["_embedded"]["results"]
G = {"0": "Armed forces", "1": "Managers", "2": "Professionals", "3": "Technicians and associate professionals", "4": "Clerical support workers", "5": "Service and sales workers", "6": "Skilled farm, forestry and fishery workers", "7": "Craft and related trades workers", "8": "Plant and machine operators", "9": "Elementary occupations"}
L = sorted(r[0]["preferredLabel"], key=lambda l: (l != "en", l))
d = pd.DataFrame([dict(code=x["code"], isco_code=x["code"].split(".")[0], group=G[x["code"][0]], uri=x["uri"]) | {l: " ".join(x["preferredLabel"][l].split()) for l in L} for x in r]).sort_values("code")
assert d.uri.is_unique and len(d) == 3039; save(d, "data/occupations.csv")
g = d.group.value_counts().rename_axis("group").rename("occupations").reset_index(); g["percent"] = (100 * g.occupations / len(d)).round(1); save(g, "data/occupations-by-group.csv")
print(len(d), len(L), L, d.code.is_unique, d.isco_code.nunique(), d.isco_code.str.len().value_counts().to_dict()); print(g.to_string()); print(d.isna().sum().sum(), {l: int((d[l] == d.en).sum()) for l in L})
