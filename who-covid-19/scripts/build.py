"""World and WHO-region totals by week from WHO's weekly file. Run from the entry folder: python3 scripts/build.py"""
import csv, io, urllib.request
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=100).read()
SRC = "https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/WHO-COVID-19-global-data.csv"
rows = list(csv.DictReader(io.StringIO(get(SRC).decode("utf-8-sig"))))
num = lambda v: int(float(v)) if v not in ("", None) else 0
w = {}
for r in rows:
    t = w.setdefault(r["Date_reported"], [0, 0, 0, 0]); t[0] += num(r["New_cases"]); t[1] += num(r["New_deaths"]); t[2] += r["New_cases"] != ""; t[3] += r["New_deaths"] != ""
with open("data/world-weekly.csv", "w", newline="") as f:
    o = csv.writer(f, lineterminator="\n"); o.writerow(["week_ending", "new_cases", "new_deaths", "new_deaths_thousands", "countries_reporting_cases", "countries_reporting_deaths"])
    for d in sorted(w): o.writerow([d, w[d][0], w[d][1], round(w[d][1] / 1000, 3), w[d][2], w[d][3]])
