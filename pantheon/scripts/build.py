"""The 10,000 best-known people in Pantheon's 2025 file, and women's share by period of birth. Run from the entry folder."""
import bz2, csv, io, urllib.request
from collections import Counter
SRC = "https://storage.googleapis.com/pantheon-public-data/person_2025_update.csv.bz2"
req = urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"})
rows = list(csv.DictReader(io.StringIO(bz2.decompress(urllib.request.urlopen(req, timeout=100).read()).decode("utf-8"))))
rows = [r for r in rows if r["is_group"].upper() != "TRUE"]
rows.sort(key=lambda r: -float(r["hpi"] or 0))
with open("data/top-10000-people.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["rank", "name", "wikidata_id", "occupation", "birth_year", "death_year", "birthplace", "birth_country", "wikipedia_languages", "popularity_index"])
    for i, r in enumerate(rows[:10000], 1):
        iy = lambda v: str(int(float(v))) if v else ""
        w.writerow([i, r["name"], r["wd_id"], r["occupation"].capitalize(), iy(r["birthyear"]), iy(r["deathyear"]), r["bplace_name"], r["bplace_country"], iy(r["l"]), round(float(r["hpi"]), 2)])
n, w_ = Counter(), Counter()
for r in rows:
    if r["birthyear"] and r["gender"] in "MF" and r["gender"]:
        d = int(float(r["birthyear"])) // 10 * 10
        if 1700 <= d < 2010: n[d] += 1; w_[d] += r["gender"] == "F"
with open("data/women-share-by-birth-decade.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["birth_decade", "people", "women", "women_percent"])
    for d in sorted(n): w.writerow([d, n[d], w_[d], round(100 * w_[d] / n[d], 1)])
print(len(rows))
