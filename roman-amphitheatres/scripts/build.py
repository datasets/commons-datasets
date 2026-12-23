"""Roman amphitheatres with place, date and seating, flattened from the project GeoJSON, and counts by modern country. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
f = json.load(src("https://raw.githubusercontent.com/roman-amphitheaters/roman-amphitheaters/main/roman-amphitheaters.geojson"))["features"]
r = []
for x in f:
    p = x["properties"]; d = p.get("dimensions") or {}; lon, lat = x["geometry"]["coordinates"][:2]
    num = lambda v: v if isinstance(v, (int, float)) else None
    txt = lambda v: v if isinstance(v, str) else None
    r.append(dict(id=x["id"], name=p["title"], place=p["label"], latin_name=txt(p.get("latintoponym")), country=p["moderncountry"], province=p.get("province"), latitude=lat, longitude=lon, kind=p["buildingtype"].replace("-", " "), period=p["chronogroup"].replace("-", " "), year_built=num(p.get("created")), seats=num((p.get("capacity") or {}).get("quantity")), length_m=num(d.get("exteriormajor")), width_m=num(d.get("exteriorminor")), arena_length_m=num(d.get("arenamajor")), arena_width_m=num(d.get("arenaminor")), remains=p["visibility"].replace("-", " "), not_in_main_count=str(bool(p.get("exclude"))).lower(), pleiades=txt(p.get("pleiades"))))
d = pd.DataFrame(r); d["country"] = d.country.replace({"Turkey": "Türkiye"})
for c in ("year_built", "seats"): d[c] = d[c].round().astype("Int64")
save(d.sort_values(["country", "place"]), "data/amphitheatres.csv")
k = d.groupby("country").agg(amphitheatres=("id", "size"), with_seats_known=("seats", "count"), largest_seats=("seats", "max")).reset_index().sort_values(["amphitheatres", "country"], ascending=[False, True]); save(k, "data/by-country.csv")
print(len(d), d.id.is_unique, len(k)); print(k.head(12).to_string()); print(d.nlargest(8, "seats")[["place", "country", "seats"]]); print(d.notna().sum().to_dict()); print(d.not_in_main_count.value_counts().to_dict(), d[d.not_in_main_count == "false"].country.value_counts().head(3).to_dict(), d[d.not_in_main_count == "true"][["place", "kind", "country"]].head(12)); print(d[["latitude", "longitude"]].describe()); print(d.kind.value_counts().to_dict())
