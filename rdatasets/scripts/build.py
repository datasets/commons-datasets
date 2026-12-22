"""Datasets per R package, from the Rdatasets index. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
from collections import defaultdict
from statistics import median
g = defaultdict(list)
for r in csv.DictReader(io.StringIO(fetch("https://vincentarelbundock.github.io/Rdatasets/datasets.csv").decode())): g[r["Package"]].append((int(r["Rows"]), int(r["Cols"])))
N = sum(map(len, g.values()))
rows = [[p, len(v), round(100 * len(v) / N, 2), float(median(a for a, _ in v)), max(a for a, _ in v)] for p, v in g.items()]
save("data/datasets-by-package.csv", ["package", "datasets", "percent_of_all", "median_rows", "largest_rows"], sorted(rows, key=lambda r: (-r[1], r[0])))
print(N, len(rows))
