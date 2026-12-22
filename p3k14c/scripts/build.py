"""Radiocarbon dates by country and continent, and a slim copy of every date, from p3k14c. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
from collections import Counter
d = list(csv.DictReader(io.StringIO(fetch("https://raw.githubusercontent.com/people3k/p3k14c/main/inst/p3k14c_scrubbed_fuzzed.csv").decode())))
xy = lambda v: round(float(v), 2) if v not in ("", "NA") else ""
save("data/radiocarbon-dates.csv", ["lab_id", "age_years_bp", "error_years", "country", "continent", "longitude", "latitude", "place_accuracy"],
     [[r["LabID"], r["Age"], r["Error"], r["Country"], r["Continent"], xy(r["Long"]), xy(r["Lat"]), r["LocAccuracy"]] for r in d])
SAME = {"CAR": "Central African Republic", "DRC": "Democratic Republic of the Congo", "Equat.Guinea": "Equatorial Guinea", "WesternSahara": "Western Sahara", "GranCanariaSpain": "Spain"}
for r in d:
    if r["Country"] == "GranCanariaSpain": r["Continent"] = next(x["Continent"] for x in d if x["Country"] == "Spain")
    r["Country"] = SAME.get(r["Country"], r["Country"]) or "Not recorded"
for f, k in (("data/dates-by-continent.csv", ("Continent",)), ("data/dates-by-country.csv", ("Country", "Continent"))):
    c = Counter(tuple(r[x] for x in k) for r in d)
    save(f, [x.lower() for x in k] + ["dates", "percent_of_all"], [[*a, n, round(100 * n / len(d), 1 if len(k) == 1 else 2)] for a, n in sorted(c.items(), key=lambda t: (-t[1], t[0]))])
print(len(d))
