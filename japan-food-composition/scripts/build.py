"""The main table as CSV, and salt in familiar foods with English names added by us.
Fills the few cells the flat CSV loses from the ministry's own workbook. Needs openpyxl. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
SRC = "https://github.com/w918968-sudo/jp-food-and-prefecture-data/releases/download/v2026.11/jp-food-composition-2023-8th-edition.csv"
import openpyxl
MEXT = "https://www.mext.go.jp/content/20260327-mxt_kagsei-mext-000029402_02.xlsx"
head, *rows = csv.reader(io.StringIO(fetch(SRC).decode("utf-8-sig")))
sheet = openpyxl.load_workbook(io.BytesIO(fetch(MEXT)), read_only=True, data_only=True)["表全体"]
cols = [c for c in range(62) if c not in (2, 14, 17, 32, 61)]  # skip index number, notes and marker columns
book = {str(r[1]).strip(): [str("" if r[c] is None else r[c]).strip() for c in cols] for r in sheet.iter_rows(min_row=13, max_col=62, values_only=True)}
filled = []
for r in rows:
    for i, x in enumerate(book[r[1]]):
        if i > 2 and ((x == "(Tr)" and r[i] == "Tr") or (r[i] == "" and x not in ("", "-"))): r[i] = x.replace("†", ""); filled.append((r[1], head[i], r[i]))
save("data/food-composition.csv", head, rows); print(len(filled), [f for f in filled if f[2] != "(Tr)"])
d = {r[1]: dict(zip(head, r)) for r in rows}
PICK = {"07022": "Umeboshi (salted plum)", "09022": "Shio kombu (seasoned dried kelp)", "17007": "Soy sauce, common", "17046": "Miso, red", "17051": "Curry roux", "17001": "Worcestershire sauce", "10358": "Shiokara (salted, fermented squid)", "10202": "Tarako (salted pollock roe)",
        "06138": "Takuan (pickled radish)", "17036": "Ketchup", "06236": "Kimchi", "13040": "Processed cheese", "11176": "Ham", "01137": "Corn flakes", "10139": "Salted salmon", "10070": "Grilled eel (kabayaki)", "01026": "White bread", "15103": "Potato crisps", "04046": "Natto (fermented soybeans)"}
save("data/salt-in-familiar-foods.csv", ["food", "food_japanese", "food_code", "salt_g_per_100g"], sorted(([e, d[k]["食品名"].replace("\u3000", " "), k, float(d[k]["食塩相当量（g）"])] for k, e in PICK.items()), key=lambda r: -r[3]))
print(len(d))
