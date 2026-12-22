"""Jeans pocket measurements from The Pudding, with average front depth by brand. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
from collections import defaultdict
d = list(csv.DictReader(io.StringIO(fetch("https://raw.githubusercontent.com/the-pudding/data/master/pockets/measurements.csv").decode())))
for r in d: r["brand"] = r["brand"].strip().replace("7 for All", "7 for all")
cols = ["brand", "menWomen", "style", "name", "fabric", "price", "maxHeightFront", "minHeightFront", "rivetHeightFront", "maxWidthFront", "minWidthFront", "maxHeightBack", "minHeightBack", "maxWidthBack", "minWidthBack", "cutout"]
head = ["brand", "made_for", "style", "name", "fabric", "price_usd", "front_depth_cm", "front_depth_side_seam_cm", "front_rivet_drop_cm", "front_width_cm", "front_opening_width_cm", "back_depth_cm", "back_depth_shallow_cm", "back_opening_width_cm", "back_narrowest_width_cm", "has_cutout"]
save("data/jeans-pockets.csv", head, [[r[c].strip().lower() if c == "cutout" else r[c].strip() for c in cols] for r in d])
g = defaultdict(lambda: defaultdict(list))
for r in d: g[r["brand"]][r["menWomen"]].append(float(r["maxHeightFront"]))
out = [[b, round(sum(v["women"]) / len(v["women"]), 2), round(sum(v["men"]) / len(v["men"]), 2)] for b, v in g.items()]
save("data/front-pocket-depth-by-brand.csv", ["brand", "womens_cm", "mens_cm"], sorted(out, key=lambda r: r[1]))
print(len(d), len(out), {b: {k: len(x) for k, x in v.items()} for b, v in g.items() if any(len(x) != 2 for x in v.values())})
for s in ("women", "men"): x = [float(r["maxHeightFront"]) for r in d if r["menWomen"] == s]; print(s, len(x), sum(x) / len(x))
