"""Every layer in the OpenAddresses index and address points by country. Needs pandas. Run from the entry folder."""
import io, json, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
c = pd.read_csv(fetch("https://raw.githubusercontent.com/datasets/country-codes/main/data/country-codes.csv"), keep_default_na=False)
NAME = dict(zip(c["ISO3166-1-Alpha-2"], c["CLDR display name"])) | {"XK": "Kosovo", "": "Not given"}
d = pd.json_normalize(json.load(src("https://batch.openaddresses.io/api/data")))
d["country_code"] = d.source.str.split("/").str[0].str.upper(); d["country"] = d.country_code.map(NAME); assert d.country.notna().all(), d[d.country.isna()].country_code.unique()
d["updated"] = d.updated.str[:10]; d = d.rename(columns={"id": "layer_id", "count": "features"})
save(d.sort_values(["source", "layer", "layer_id"])[["layer_id", "source", "name", "layer", "country", "country_code", "features", "updated"]], "data/layers.csv")
a = d[d.layer == "addresses"].groupby(["country", "country_code"]).agg(address_points=("features", "sum"), layers=("layer_id", "size")).reset_index().sort_values("address_points", ascending=False)
a["millions"] = (a.address_points / 1e6).round(1); save(a[["country", "country_code", "address_points", "millions", "layers"]], "data/address-points-by-country.csv")
print(len(d), d.source.nunique(), len(a), a.address_points.sum(), a.layers.sum()); print(a.head(16).to_string()); print(d.isna().sum().to_dict())
