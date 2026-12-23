"""Every brewery in Open Brewery DB and working US breweries by city and state. Needs pandas. Run from the entry folder."""
import io, json, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
b = pd.read_csv(src("https://raw.githubusercontent.com/openbrewerydb/openbrewerydb/master/breweries.csv"), dtype=str)
b = b.rename(columns=dict(id="brewery_id", brewery_type="kind", address_1="address", state_province="state", website_url="website"))
for c in ("name", "address", "city", "state", "country"): b[c] = b[c].str.replace(r"\s+", " ", regex=True).str.strip()
save(b.sort_values(["country", "state", "city", "name"])[["brewery_id", "name", "kind", "address", "city", "state", "postal_code", "country", "latitude", "longitude", "website"]], "data/breweries.csv")
b["city"] = b.city.replace({"INDIANAPOLIS": "Indianapolis", "Grand rapids": "Grand Rapids"}); b["state"] = b.state.replace({"MIssouri": "Missouri"})  # spelling fixed for the counts only
w = b[~b.kind.isin(["closed", "planning"])]; u = w[w.country == "United States"]
k = u.groupby(["city", "state"]).size().rename("breweries").reset_index().sort_values(["breweries", "city"], ascending=[False, True]); save(k[k.breweries >= 5], "data/us-breweries-by-city.csv")
s = w.groupby("country").size().rename("breweries").reset_index().sort_values("breweries", ascending=False); save(s, "data/breweries-by-country.csv")
print(len(b), len(w), len(u)); print(k.head(18).to_string()); print(s.head(12).to_string(), len(s)); print(b.kind.value_counts().to_dict(), b.brewery_id.is_unique); print(k[k.duplicated("city", keep=False)].head(8))
