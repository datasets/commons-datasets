"""Animal genera per geological stage, from the Paleobiology Database API (about 30 seconds). Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
from concurrent.futures import ThreadPoolExecutor
API = "https://paleobiodb.org/data1.2/occs/diversity.csv?count=genera&reso=stage&recent&base_name="
get = lambda q: {r["interval_name"]: r for r in csv.DictReader(io.StringIO(fetch(API + q).decode()))}
with ThreadPoolExecutor(2) as ex: d, noins = ex.map(get, ["Animalia", "Animalia%5EInsecta%5EArachnida"])
I = lambda r, *k: sum(int(r[x]) for x in k)
rows = []
for k, r in d.items():
    if k in ("Greenlandian", "Late Pleistocene"): continue  # too short or too recent to compare
    n = noins[k]; carried = I(n, "X_bL", "X_bt")
    rows.append([k, float(r["max_ma"]), float(r["min_ma"]), round((float(r["max_ma"]) + float(r["min_ma"])) / 2, 2), I(r, "sampled_in_bin"), I(n, "sampled_in_bin"), carried, I(n, "X_bL"), round(100 * I(n, "X_bL") / carried, 1) if carried else "", I(r, "n_occs")])
rows.sort(key=lambda r: -r[1])
save("data/animal-genera-by-stage.csv", ["stage", "start_million_years_ago", "end_million_years_ago", "midpoint_million_years_ago", "genera_found", "genera_found_excluding_insects_and_spiders", "genera_carried_over", "genera_last_seen", "percent_last_seen", "fossil_records"], rows)
print(len(rows), sum(r[-1] for r in rows))
