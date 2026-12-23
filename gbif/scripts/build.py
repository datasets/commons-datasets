"""Records in GBIF by group of living things, by year and by country, counted with its public API. Needs pandas. Run from the entry folder."""
import json, urllib.request
import pandas as pd
def get(p): return json.load(urllib.request.urlopen(urllib.request.Request("https://api.gbif.org/v1/" + p, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=90))
f = get("occurrence/search?limit=0&occurrenceStatus=PRESENT&facet=kingdomKey&facet=year&facet=country&facet=license&facetLimit=400"); T = f["count"]; F = {x["field"]: {c["name"]: c["count"] for c in x["counts"]} for x in f["facets"]}
def n(k): return get(f"occurrence/search?limit=0&occurrenceStatus=PRESENT&taxonKey={k}")["count"]
G = {"Birds": 212, "Plants": 6, "Insects": 216, "Fungi": 5, "Mammals": 359, "Molluscs": 52, "Bacteria": 3, "Amphibians": 131}
v = {g: n(k) for g, k in G.items()}
v["Other animals"] = n(1) - sum(v[g] for g in ("Birds", "Insects", "Mammals", "Molluscs", "Amphibians")); v["Everything else"] = T - sum(v.values())
g = pd.DataFrame(sorted(v.items(), key=lambda x: -x[1]), columns=["group", "records"]); g["millions"] = (g.records / 1e6).round().astype(int); g["percent"] = (100 * g.records / T).round(1); g.to_csv("data/records-by-group.csv", index=False, lineterminator="\n")
y = pd.DataFrame(sorted((int(a), b) for a, b in F["YEAR"].items()), columns=["year", "records"]); y[y.year.between(1900, 2026)].to_csv("data/records-by-year.csv", index=False, lineterminator="\n")
c = pd.DataFrame(F["COUNTRY"].items(), columns=["country_code", "records"]); c.to_csv("data/records-by-country.csv", index=False, lineterminator="\n", na_rep="NA")
print(T, y.records.sum(), c.records.sum(), y[y.year < 1900].records.sum(), g.to_string(), c.head(8), len(c), y.tail(5), F["LICENSE"], sep="\n")
