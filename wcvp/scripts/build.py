"""Accepted plant species by family and by region, from Kew's World Checklist of Vascular Plants (88 MB zip). Needs pandas.
Run from the entry folder: python3 scripts/build.py [local copy of wcvp.zip]"""
import csv, io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(src("https://sftp.kew.org/pub/data-repositories/WCVP/wcvp.zip")); rd = lambda f, c: pd.read_csv(z.open(f), sep="|", dtype=str, quoting=3, usecols=c)
n = rd("wcvp_names.csv", ["plant_name_id", "taxon_rank", "taxon_status", "family", "genus", "species_hybrid", "genus_hybrid"])
a = n[(n.taxon_rank == "Species") & (n.taxon_status == "Accepted") & n.species_hybrid.isna() & n.genus_hybrid.isna()]
f = a.groupby("family").agg(species=("plant_name_id", "size"), genera=("genus", "nunique")).reset_index(); f["percent_of_species"] = (100 * f.species / len(a)).round(2)
f = f.sort_values(["species", "family"], ascending=[False, True])
EN = {"Asteraceae": "Daisies", "Orchidaceae": "Orchids", "Fabaceae": "Peas and beans", "Rubiaceae": "Coffee", "Poaceae": "Grasses", "Lamiaceae": "Mints", "Apocynaceae": "Dogbanes", "Euphorbiaceae": "Spurges", "Myrtaceae": "Myrtles", "Cyperaceae": "Sedges", "Melastomataceae": "Melastomes", "Rosaceae": "Roses", "Malvaceae": "Mallows", "Acanthaceae": "Acanthus", "Araceae": "Arums"}
f.insert(1, "common_name", f.family.map(EN).fillna("")); save(f, "data/species-by-family.csv")
d = rd("wcvp_distribution.csv", ["plant_name_id", "continent", "region", "area_code_l3", "area", "introduced", "extinct", "location_doubtful"])
d = d[d.plant_name_id.isin(a.plant_name_id) & (d.extinct == "0") & (d.location_doubtful == "0")]; nat = d[d.introduced == "0"]
only = nat.groupby("plant_name_id").area_code_l3.transform("nunique") == 1
K = ["area_code_l3", "area", "region", "continent"]
g = nat.groupby(K).plant_name_id.nunique().rename("native_species").to_frame().join(nat[only].groupby(K).plant_name_id.nunique().rename("found_nowhere_else")).join(d[d.introduced == "1"].groupby(K).plant_name_id.nunique().rename("introduced_species")).fillna(0).astype(int).reset_index().rename(columns=dict(area_code_l3="area_code"))
save(g.sort_values("native_species", ascending=False), "data/species-by-area.csv")
print(len(n), len(a), len(f), len(g)); print(f.head(16).to_string()); print(g.nlargest(8, "native_species")); print(only.groupby(nat.plant_name_id).first().mean())
