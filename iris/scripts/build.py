"""Snapshot iris.data from the UCI repository, with a header row and plain species names. Run from the entry folder."""
import csv, io, urllib.request, zipfile
SRC = "https://archive.ics.uci.edu/static/public/53/iris.zip"
req = urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"})
z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=60).read()))
rows = [r for r in csv.reader(io.StringIO(z.read("iris.data").decode())) if r]
with open("data/iris.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["sepal_length_cm", "sepal_width_cm", "petal_length_cm", "petal_width_cm", "species"])
    w.writerows([r[:4] + [r[4].replace("Iris-", "").capitalize()] for r in rows])
