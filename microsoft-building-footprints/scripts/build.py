"""Size and number of map tiles by country, from the tile index. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
import re
from collections import defaultdict
SRC = "https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv"
U = {"B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3}  # the index counts in 1,024s: checked against real file sizes
g = defaultdict(lambda: [0, 0.0])
for r in csv.DictReader(io.StringIO(fetch(SRC).decode())):
    m = re.fullmatch(r"([\d.]+)([KMG]?B)", r["Size"]); g[r["Location"]][0] += 1; g[r["Location"]][1] += float(m[1]) * U[m[2]]
T = sum(v[1] for v in g.values()); FIX = {"CongoDRC": "Congo (DRC)", "IsleofMan": "Isle of Man", "KingdomofSaudiArabia": "Saudi Arabia", "RepublicofYemen": "Yemen", "BosniaandHerzegovina": "Bosnia and Herzegovina",
       "DemocraticRepublicoftheCongo": "Democratic Republic of the Congo", "RepublicoftheCongo": "Republic of the Congo", "SultanateofOman": "Oman", "StateofQatar": "Qatar", "TrinidadandTobago": "Trinidad and Tobago",
       "StVincentandtheGrenadines": "St Vincent and the Grenadines", "AntiguaandBarbuda": "Antigua and Barbuda", "SoTomandPrncipe": "São Tomé and Príncipe", "StKittsandNevis": "St Kitts and Nevis",
       "TurksandCaicosIslands": "Turks and Caicos Islands", "leSaint-Martin": "Saint-Martin (French part)", "SaintBarthlemy": "Saint Barthélemy", "SaintHelenaAscensionandTristandaCunha": "Saint Helena, Ascension and Tristan da Cunha",
       "FYROMakedonija": "North Macedonia", "Curacao": "Curaçao", "Reunion": "Réunion", "Swaziland": "Eswatini", "USVirginIslands": "US Virgin Islands"}
name = lambda s: FIX.get(s) or re.sub(r"(?<=[a-z])(?=[A-Z])", " ", s)
save("data/size-by-country.csv", ["location", "name_in_index", "tiles", "gigabytes", "percent_of_all"], [[name(k), k, n, round(b / 1e9, 1 if b >= 1e9 else 6), round(100 * b / T, 4)] for k, (n, b) in sorted(g.items(), key=lambda t: -t[1][1])])
print(len(g), sum(v[0] for v in g.values()), T / 1e9, sorted(name(k) for k in g))
