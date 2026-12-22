"""The index level by month for Lithuania and its three largest cities, from the Bank of Lithuania's file on data.gov.lt.
Run from the entry folder: python3 scripts/build.py"""
import csv, io, urllib.request
SRC = "https://data.gov.lt/datasets/2056/distribution/12628/download/"
req = urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"})
rows = csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=60).read().decode("utf-8-sig")), delimiter=";")
AREA = {"LT0": "lithuania", "LT1": "vilnius", "LT2": "kaunas", "LT3": "klaipeda"}
t = {}
for r in rows:
    c = r["code"].split(".")  # PSBKI.M.<area>.N.RFT.<measure>.I.B15.SR ; PSBKI = index level
    if c[2] in AREA and c[5] == "PSBKI": t.setdefault(r["date"], {})[AREA[c[2]]] = r["value"]
with open("data/index-by-month.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["month", *AREA.values()])
    for m in sorted(t): w.writerow([m + "-01", *(t[m].get(a, "") for a in AREA.values())])
