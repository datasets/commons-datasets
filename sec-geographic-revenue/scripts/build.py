"""Copy of the revenue lines, and each company's share of revenue from China, from the Zenodo record. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
import re
BASE = "https://zenodo.org/records/25126033/files/"
raw = fetch(BASE + "geo_revenue_lines_filtered.csv"); open("data/geo-revenue-lines.csv", "wb").write(raw.replace(b"\r\n", b"\n"))
name = {r["ticker"]: r["name"] for r in csv.DictReader(io.StringIO(fetch(BASE + "geo_revenue_directory.csv").decode()))}
rows = [[name.get(r["ticker"], r["ticker"]), r["ticker"], int(r["fiscal_year"]), r["period_end"], r["label"], r["amount"], r["currency"], round(float(r["pct"]), 1)]
        for r in csv.DictReader(io.StringIO(raw.decode())) if r["line_type"] == "revenue" and r["pct"] and re.match(r"(?i)(mainland |greater )?china\b", r["label"])]
last = {}
for r in rows: last[r[1], r[3]] = max(r[2], last.get((r[1], r[3]), 0))
for r in rows:
    if r[2] < last[r[1], r[3]]: r[3] = ""  # the source repeats a later year's end date
rows.sort(key=lambda r: (-r[2], -r[7], r[1]))
save("data/china-share-of-revenue.csv", ["company", "ticker", "fiscal_year", "year_ended", "label_in_filing", "revenue", "currency", "percent_of_revenue"], rows)
PICK = {"BHP": "BHP (mining)", "RIO": "Rio Tinto (mining)", "QCOM": "Qualcomm (chips)", "AMAT": "Applied Materials (chip machines)", "ASML": "ASML (chip machines)", "EL": "Estée Lauder (cosmetics)", "INTC": "Intel (chips)", "AMD": "AMD (chips)", "TSLA": "Tesla (cars)", "NVDA": "Nvidia (chips)", "AAPL": "Apple (phones)", "SBUX": "Starbucks (coffee)"}
save("data/china-share-selected.csv", ["company", "ticker", "fiscal_year", "year_ended", "percent_of_revenue"], [[PICK[r[1]], r[1], r[2], r[3], r[7]] for r in rows if r[2] == 2025 and r[1] in PICK])
print(len(rows), len({r[1] for r in rows if r[2] == 2025}), len(raw))
