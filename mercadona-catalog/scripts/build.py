"""Price change by shop section between two weekly snapshots of datania/mercadona-catalog (git history on Hugging Face).
Compares price per kilo, litre or unit for products on sale in both weeks. Run from the entry folder: python3 scripts/build.py [clone-dir]"""
import csv, json, os, statistics, subprocess, sys, tempfile
FIRST, LAST = "2026-02-16", "2026-12-21"
repo = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()
if not os.path.exists(os.path.join(repo, ".git")):
    subprocess.run(["git", "clone", "-q", "--no-checkout", "https://huggingface.co/datasets/datania/mercadona-catalog", repo], check=True)
git = lambda *a, **k: subprocess.run(["git", "-C", repo, *a], capture_output=True, check=True, **k).stdout
def last_commit(day):
    for l in git("log", "--format=%H %ad", "--date=short").decode().splitlines():
        if l.endswith(day): return l.split()[0]
def load(rev):
    ls = git("ls-tree", "-r", rev, "products/").decode().splitlines()
    blob = git("cat-file", "--batch", input=("\n".join(l.split()[2] for l in ls) + "\n").encode()); out, i = {}, 0
    for l in ls:
        j = blob.index(b"\n", i); n = int(blob[i:j].split()[2]); out[l.split("/")[-1][:-5]] = json.loads(blob[j + 1:j + 1 + n]); i = j + n + 2
    now = set(json.loads(git("show", rev + ":product_ids.json"))["product_ids"])
    return {k: v for k, v in out.items() if k in now and "price_instructions" in v}
EN = {"Agua y refrescos": "Water and soft drinks", "Fruta y verdura": "Fruit and vegetables", "Limpieza y hogar": "Cleaning and home", "Carne": "Meat", "Panadería y pastelería": "Bread and cakes", "Marisco y pescado": "Fish and seafood", "Bebé": "Baby", "Fitoterapia y parafarmacia": "Pharmacy and herbal", "Postres y yogures": "Desserts and yoghurt", "Arroz, legumbres y pasta": "Rice, pulses and pasta", "Conservas, caldos y cremas": "Tins, stocks and soups", "Cereales y galletas": "Cereals and biscuits", "Maquillaje": "Make-up", "Zumos": "Juice", "Congelados": "Frozen food", "Mascotas": "Pets", "Cuidado facial y corporal": "Skin and body care", "Pizzas y platos preparados": "Pizza and ready meals", "Aceite, especias y salsas": "Oil, spices and sauces", "Charcutería y quesos": "Cold meats and cheese", "Huevos, leche y mantequilla": "Eggs, milk and butter", "Aperitivos": "Snacks", "Bodega": "Wine, beer and spirits", "Azúcar, caramelos y chocolate": "Sugar, sweets and chocolate", "Cacao, café e infusiones": "Coffee, cocoa and tea", "Cuidado del cabello": "Hair care"}
a, b = load(last_commit(FIRST)), load(last_commit(LAST)); g = {}
for k in a.keys() & b.keys():
    p, q = a[k]["price_instructions"], b[k]["price_instructions"]
    if p["reference_format"] != q["reference_format"] or not float(p["reference_price"]): continue
    g.setdefault(b[k]["categories"][0]["name"], []).append(100 * (float(q["reference_price"]) / float(p["reference_price"]) - 1))
rows = [[EN[s], s, len(v), sum(x > .01 for x in v), sum(x < -.01 for x in v), sum(abs(x) <= .01 for x in v), round(statistics.mean(v), 1)] for s, v in g.items()]
rows.sort(key=lambda r: (-r[6], r[0]))
with open("data/price-change-by-section.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["section", "section_spanish", "products", "dearer", "cheaper", "unchanged", "average_change_percent"]); w.writerows(rows)
print(len(a), len(b), [sum(r[i] for r in rows) for i in (2, 3, 4, 5)], statistics.mean(x for v in g.values() for x in v))
