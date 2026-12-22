"""Snapshot results.csv from github.com/martj42/international_results and sum goals by year.
Run from the entry folder: python3 scripts/build.py"""
import csv, io, urllib.request
from collections import defaultdict
SRC = "https://raw.githubusercontent.com/martj42/international_results/master/results.csv"
req = urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"})
rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=60).read().decode("utf-8"))))
rows = [r for r in rows if r["home_score"] not in ("", "NA")]  # drops fixtures not yet played
with open("data/results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader()
    for r in rows:
        r["neutral"] = r["neutral"].lower(); w.writerow(r)
n, g = defaultdict(int), defaultdict(int)
for r in rows:
    y = int(r["date"][:4]); n[y] += 1; g[y] += int(r["home_score"]) + int(r["away_score"])
with open("data/goals-per-match-by-year.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["year", "matches", "goals", "goals_per_match"])
    for y in sorted(n): w.writerow([y, n[y], g[y], round(g[y] / n[y], 3)])
