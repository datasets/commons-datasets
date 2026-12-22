"""Carbon footprint and other impacts of 2,451 foods, from the AGRIBALYSE 3.2 food summary. Run from the entry folder."""
import csv, io, sys, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
SRC = "https://data.ademe.fr/data-fair/api/v1/datasets/agribalyse-31-synthese/lines?size=10000&format=csv"
G = {"viandes, œufs, poissons": "Meat, eggs and fish", "fruits, légumes, légumineuses et oléagineux": "Fruit, vegetables, pulses and nuts", "produits céréaliers": "Cereal products", "entrées et plats composés": "Starters and dishes",
 "lait et produits laitiers": "Milk and dairy", "aides culinaires et ingrédients divers": "Cooking ingredients", "boissons": "Drinks", "matières grasses": "Fats and oils", "produits sucrés": "Sweets", "aliments infantiles": "Baby food", "glaces et sorbets": "Ice cream"}
d = list(csv.DictReader(io.StringIO(fetch(SRC).decode("utf-8-sig"))))
C = [("Changement climatique", "kg_co2e_per_kg"), ("Utilisation du sol", "land_use_points_per_kg"), ("Épuisement des ressources eau", "water_m3_deprived_per_kg"), ("Score unique EF", "single_score_mpt_per_kg")]
rows = [[r["Code AGB"], r["LCI Name"].strip(), r["Nom du Produit en Français"].strip(), G[r["Groupe d'aliment"]], *[r[a] for a, _ in C]] for r in d]
rows.sort(key=lambda r: -float(r[4]))
save("data/foods.csv", ["agribalyse_code", "food", "food_french", "food_group", *[b for _, b in C]], rows)
PICK = {"Lamb, leg, roasted/baked": "Lamb, roast leg", "Beef, minced steak, 15% fat, cooked": "Beef burger", "Shrimp or prawn, cooked": "Prawns", "Dark chocolate bar, less than 70% cocoa": "Dark chocolate", "Pork, chop, grilled": "Pork chop", "Butter, 82% fat, unsalted": "Butter",
 "Chicken, breast, without skin, cooked": "Chicken breast", "Salmon, farmed, roasted/baked": "Salmon, farmed", "Egg, hard-boiled": "Boiled egg", "Avocado, pulp, raw": "Avocado", "Milk, semi-skimmed, UHT": "Milk", "Tofu, plain": "Tofu", "Rice, cooked, unsalted": "Rice, cooked",
 "Banana, pulp, raw": "Banana", "Tomato, raw": "Tomato", "Apple, pulp, raw": "Apple", "Lentil, cooked": "Lentils, cooked", "Camembert cheese, from cow's milk": "Camembert"}
F = {r[1]: r[4] for r in rows}; print(len(rows), [k for k in PICK if k not in F])
save("data/familiar-foods.csv", ["food", "source_name", "kg_co2e_per_kg"], sorted(([v, k, round(float(F[k]), 1)] for k, v in PICK.items() if k in F), key=lambda r: -r[2]))
