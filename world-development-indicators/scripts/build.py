"""Under-five mortality (SH.DYN.MORT) by country and year from the World Bank API. Run from the entry folder: python3 scripts/build.py"""
import csv, json, urllib.request
def get(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=100).read())
B = "https://api.worldbank.org/v2/"
cs = get(B + "country?format=json&per_page=400")[1]
region, iso3 = {c["id"]: c["region"]["value"] for c in cs}, {c["iso2Code"]: c["id"] for c in cs}
rows = [r for r in get(B + "country/all/indicator/SH.DYN.MORT?format=json&per_page=20000&date=1990:2025")[1] if r["value"] is not None]
with open("data/child-mortality-by-country.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["country_code", "country", "is_group", "year", "deaths_per_1000_births"])
    for r in rows: r["countryiso3code"] = r["countryiso3code"] or iso3[r["country"]["id"]]
    for r in sorted(rows, key=lambda r: (r["countryiso3code"], r["date"])):
        w.writerow([r["countryiso3code"], r["country"]["value"], str(region.get(r["countryiso3code"]) == "Aggregates").lower(), r["date"], r["value"]])
