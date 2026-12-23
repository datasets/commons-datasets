"""Places of the ancient world with kind, coordinates and dates, from the daily dump of Pleiades. Needs pandas. Run from the entry folder."""
import io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
p = pd.read_csv(src("https://atlantides.org/downloads/pleiades/dumps/pleiades-places-latest.csv.gz"), low_memory=False, compression="gzip")
p = p.rename(columns=dict(id="place_id", title="name", featureTypes="kinds", reprLat="latitude", reprLong="longitude", locationPrecision="precision", minDate="from_year", maxDate="to_year"))
p["kinds"] = p.kinds.str.strip(" ,"); p["name"] = p.name.str.replace(r"\s+", " ", regex=True).str.strip()
for c in ("from_year", "to_year"): p[c] = p[c].astype("Int64")
save(p.sort_values("place_id")[["place_id", "name", "kinds", "latitude", "longitude", "precision", "from_year", "to_year"]].round({"latitude": 5, "longitude": 5}), "data/places.csv")
S = {"settlement": "Settlement", "villa": "Villa", "river": "River", "fort": "Fort", "archaeological-site": "Archaeological site", "people": "People or tribe", "station": "Road station", "road": "Road", "cemetery": "Cemetery", "temple": "Temple", "temple-2": "Temple", "island": "Island", "mine": "Mine", "bridge": "Bridge", "church": "Church", "mountain": "Mountain", "sanctuary": "Sanctuary", "province": "Province", "tumulus": "Burial mound", "port": "Port", "theatre": "Theatre", "bath": "Baths", "region": "Region", "fort-2": "Fort", "church-2": "Church", "mine-2": "Mine", "province-2": "Province"}
k = p[["place_id", "kinds"]].assign(kinds=p.kinds.str.split(r",\s*", regex=True)).explode("kinds"); print(k.kinds.value_counts().head(45).to_dict())
k = k.assign(kind=k.kinds.map(S)).dropna(subset=["kind"]).drop_duplicates(["place_id", "kind"]).kind.value_counts().rename_axis("kind").rename("places").reset_index(); save(k, "data/places-by-kind.csv")
m = p[p.kinds.fillna("").str.contains(r"(?:^|, ?)settlement(?:,|$)") & p.latitude.notna()]; m = m[m.longitude.between(-11, 46) & m.latitude.between(26, 54)][["name", "latitude", "longitude"]].round(1).drop_duplicates(["latitude", "longitude"]); save(m, "data/settlements-map.csv")
print(len(p), p.latitude.notna().sum(), len(m), m.describe().to_string()); print(k.to_string()); print(((m.longitude.between(-12, 45)) & m.latitude.between(22, 58)).mean(), p.precision.value_counts().to_dict())
