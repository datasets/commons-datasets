"""Tax lost and tax loss caused, by country, from the State of Tax Justice 2026 workbook. Needs openpyxl. Run from the entry folder: python scripts/build.py <workbook.xlsx>"""
import csv, re, sys
import openpyxl
# Download the workbook by hand (the site's terms bar automated access) and pass its path:
# "https://taxjustice.net/wp-content/uploads/2026/11/State-of-Tax-Justice-2026-results.xlsx"
wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
def sheet(n):
    t = {}
    for r in list(wb[n].iter_rows(values_only=True))[6:]:
        if r[0] and len(str(r[0])) < 60: t[re.sub(r"[*§‡¶†]", "", str(r[0])).strip()] = (r[1], r[6])
    return t
tot, corp, ind = sheet("Total tax abuse"), sheet("Corporate tax abuse"), sheet("Individual tax abuse")
f = lambda v: "" if v is None or v == "" else round(float(v), 1)
rows = [[k, f(corp.get(k, (None,))[0]), f(ind.get(k, (None,))[0]), f(tot[k][0]), f(tot[k][1])] for k in tot if "multinationals" not in k]  # drops the world and region totals
# The workbook adds alternative lines for Canada and Japan that are not part of its totals: keep the main lines
rows = [r for r in rows if "more accurate" not in r[0]]
rows.sort(key=lambda r: -(r[3] or 0))
with open("data/tax-lost-by-country.csv", "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["country", "corporate_tax_lost_usd_m", "offshore_wealth_tax_lost_usd_m", "total_tax_lost_usd_m", "total_tax_lost_usd_bn", "losses_caused_elsewhere_usd_m"])
    for c, a, b, t, k in rows: w.writerow([c, a, b, t, "" if t == "" else round(t / 1000, 1), k])
print(len(rows), sum(r[3] or 0 for r in rows), sum(r[4] or 0 for r in rows))
