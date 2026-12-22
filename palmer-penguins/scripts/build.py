"""Snapshot penguins.csv from the palmerpenguins repo; NA becomes empty. Run from the entry folder."""
import csv, io, urllib.request
SRC = "https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv"
req = urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"})
rows = list(csv.reader(io.StringIO(urllib.request.urlopen(req, timeout=60).read().decode())))
with open("data/penguins.csv", "w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows([["" if v == "NA" else v for v in r] for r in rows])
