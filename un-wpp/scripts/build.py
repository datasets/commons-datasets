"""Population and four headline indicators by country and year, from WPP 2024 (17 MB gzipped CSV), with the January 2026 correction for Togo. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
import gzip
SRC = "https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz"
FIX = "https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/WPP2024_CSV_files_update.zip"
KEEP = {"World": "World", "Geographic region": "Region", "Country/Area": "Country or area"}
n = lambda v, d: round(float(v), d) if v else ""
import zipfile
z = zipfile.ZipFile(io.BytesIO(fetch(FIX))); f = [x for x in z.namelist() if x.endswith("Demographic_Indicators_Medium_Update.csv")][0]
new = {(r["Location"], r["Time"]): r for r in csv.DictReader(io.TextIOWrapper(z.open(f), encoding="utf-8-sig"))}
print("corrected:", {k[0] for k in new}, len(new))
rows, world = [], []
for r in csv.DictReader(io.TextIOWrapper(gzip.GzipFile(fileobj=io.BytesIO(fetch(SRC))), encoding="utf-8-sig")):
    if r["LocTypeName"] not in KEEP or not r["TPopulation1July"] or r["Location"] == "Americas": continue  # Americas repeats two other regions
    r = new.get((r["Location"], r["Time"]), r) if r["LocTypeName"] == "Country/Area" else r
    y = int(r["Time"]); rows.append([r["Location"], r["ISO3_code"], KEEP[r["LocTypeName"]], y, round(float(r["TPopulation1July"]) * 1000), n(r["MedianAgePop"], 1), n(r["TFR"], 2), n(r["LEx"], 1)])
    if r["LocTypeName"] == "World": world.append([y, "projected" if y >= 2024 else "estimated", round(float(r["TPopulation1July"]) * 1000), round(float(r["TPopulation1July"]) / 1e6, 3)])
rows = sorted({(r[0], r[1], r[2], r[3]): r for r in rows}.values(), key=lambda r: (["World", "Region", "Country or area"].index(r[2]), r[0], r[3]))
save("data/population-by-country.csv", ["location", "iso3", "type", "year", "population", "median_age", "children_per_woman", "life_expectancy"], rows)
save("data/world-population.csv", ["year", "status", "population", "population_billions"], sorted({r[0]: r for r in world}.values()))
print(len(rows), len({r[0] for r in rows}))
