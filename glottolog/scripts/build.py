"""Languages with place, family and endangerment status from the Glottolog CLDF release. Run from the entry folder."""
import csv, io, urllib.request
from collections import Counter
B = "https://raw.githubusercontent.com/glottolog/glottolog-cldf/master/cldf/"
def get(n):
    req = urllib.request.Request(B + n, headers={"User-Agent": "DataHub (datahub.io)"})
    return list(csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=100).read().decode("utf-8"))))
langs, vals, codes = get("languages.csv"), get("values.csv"), get("codes.csv")
name = {r["ID"]: r["Name"] for r in langs}
aes_name = {r["ID"]: r["Name"] for r in codes}
aes = {v["Language_ID"]: aes_name[v["Code_ID"]] for v in vals if v["Parameter_ID"] == "aes"}
cat = {v["Language_ID"]: v["Value"] for v in vals if v["Parameter_ID"] == "category"}
rows = [r for r in langs if r["Level"] == "language" and cat.get(r["ID"]) != "Bookkeeping"]
with open("data/languages.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["glottocode", "name", "iso_639_3", "category", "macroarea", "latitude", "longitude", "countries", "family", "endangerment_status"])
    for r in sorted(rows, key=lambda r: r["Glottocode"]):
        w.writerow([r["Glottocode"], r["Name"], r["ISO639P3code"], cat.get(r["ID"], ""), r["Macroarea"], r["Latitude"], r["Longitude"], r["Countries"], name.get(r["Family_ID"], ""), aes.get(r["ID"], "")])
ORDER = ["not endangered", "threatened", "shifting", "moribund", "nearly extinct", "extinct"]
# same scope as Glottolog's own GlottoScope table: spoken first languages and sign languages
c = Counter(aes[r["ID"]] for r in rows if r["ID"] in aes and cat.get(r["ID"]) in ("Spoken_L1_Language", "Sign_Language")); t = sum(c.values())
with open("data/languages-by-endangerment.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["rank", "status", "languages", "share_percent"])
    for i, s in enumerate(ORDER, 1): w.writerow([i, s.capitalize(), c[s], round(100 * c[s] / t, 1)])
print(Counter(cat.get(r["ID"]) for r in rows), t)
