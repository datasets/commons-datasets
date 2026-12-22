"""Tidy snapshot of the AnAge build: 'dataset.zip' to CSV with plain column names, plus the longest-lived animals.
Run from the entry folder: python3 scripts/build.py"""
import csv, io, urllib.request, zipfile
SRC = "https://genomics.senescence.info/species/dataset.zip"
req = urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"})
z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=60).read()))
rows = list(csv.DictReader(io.StringIO(z.read("anage_data.txt").decode("utf-8")), delimiter="\t"))
COLS = {"HAGRID": "hagrid", "Kingdom": "kingdom", "Phylum": "phylum", "Class": "class", "Order": "order", "Family": "family", "Genus": "genus",
 "Species": "species", "Common name": "common_name", "Maximum longevity (yrs)": "maximum_longevity_years", "Specimen origin": "specimen_origin",
 "Sample size": "sample_size", "Data quality": "data_quality", "Female maturity (days)": "female_maturity_days", "Male maturity (days)": "male_maturity_days",
 "Gestation/Incubation (days)": "gestation_incubation_days", "Weaning (days)": "weaning_days", "Litter/Clutch size": "litter_clutch_size",
 "Litters/Clutches per year": "litters_clutches_per_year", "Birth weight (g)": "birth_weight_g", "Adult weight (g)": "adult_weight_g",
 "Metabolic rate (W)": "metabolic_rate_w", "Body mass (g)": "body_mass_g", "Temperature (K)": "temperature_k"}
with open("data/anage.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(COLS.values())
    for r in rows: w.writerow([(r[c] or "").strip() for c in COLS])
# A readable pick from the animals with acceptable or better records, one per kind, plus people
PICK = {("Arctica", "islandica"): "Ocean quahog (clam)", ("Somniosus", "microcephalus"): "Greenland shark", ("Escarpia", "laminata"): "Tubeworm (Escarpia laminata)",
 ("Balaena", "mysticetus"): "Bowhead whale", ("Sebastes", "aleutianus"): "Rougheye rockfish", ("Strongylocentrotus", "franciscanus"): "Red sea urchin",
 ("Chelonoidis", "nigra"): "Galapagos tortoise", ("Acipenser", "fulvescens"): "Lake sturgeon", ("Homo", "sapiens"): "Human", ("Proteus", "anguinus"): "Olm (cave salamander)",
 ("Loxodonta", "africana"): "African elephant", ("Pan", "troglodytes"): "Chimpanzee", ("Heterocephalus", "glaber"): "Naked mole-rat", ("Canis", "familiaris"): "Dog", ("Mus", "musculus"): "House mouse"}
out = [(PICK[k], float(r["Maximum longevity (yrs)"]), r["Data quality"]) for r in rows if (k := (r["Genus"], r["Species"])) in PICK]
with open("data/longest-lived-animals.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["animal", "maximum_longevity_years", "data_quality"])
    w.writerows([a, round(y, 1), q] for a, y, q in sorted(out, key=lambda t: -t[1]))
