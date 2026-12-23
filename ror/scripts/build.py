"""Organisations by country and type, and every university, school and college, from the Research Organization Registry (39 MB zip). Needs pandas. Run from the entry folder."""
import io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(src("https://zenodo.org/api/records/25205091/files/v2.17-2026-12-14-ror-data.zip/content"))
r = pd.read_csv(z.open([n for n in z.namelist() if n.endswith(".csv")][0]), low_memory=False, keep_default_na=False, na_values=[""])  # "NA" is Namibia
G = "locations.geonames_details."
r = r[r.status == "active"].rename(columns={"id": "ror_id", "names.types.ror_display": "name", G + "country_name": "country", G + "country_code": "country_code", G + "name": "city", G + "lat": "latitude", G + "lng": "longitude", "links.type.website": "website"})
r["t"] = r.types.str.split(r"[;,]\s*", regex=True)
t = r[["ror_id", "country", "country_code", "t"]].explode("t"); t["t"] = t.t.str.strip()
c = t.groupby(["country", "country_code"]).t.value_counts().unstack(fill_value=0); c.insert(0, "organisations", r.groupby(["country", "country_code"]).size())
c.columns.name = None; c = c.reset_index().sort_values("organisations", ascending=False); save(c, "data/organisations-by-country.csv")
save(t.t.value_counts().rename_axis("type").rename("organisations").reset_index(), "data/organisations-by-type.csv")
e = r[r.t.map(lambda x: "education" in [i.strip() for i in x])].copy(); e["established"] = pd.to_numeric(e.established, errors="coerce").astype("Int64")
save(e.sort_values(["country", "name"])[["ror_id", "name", "city", "country", "country_code", "established", "latitude", "longitude"]], "data/education.csv")
print(len(r), len(c), len(e)); print(c.head(12).to_string()); print(open("data/organisations-by-type.csv").read()); print(e.nsmallest(8, "established")[["name", "established"]])
