"""The biggest single emitter of each kind in 2025, from the Climate TRACE API. Run from the entry folder."""
import csv, io, json, sys, urllib.request
UA = {"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"}
def fetch(u, **h): return urllib.request.urlopen(urllib.request.Request(u, headers={**UA, **h}), timeout=600).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)

import time
K = [("road-transportation", "Road traffic", "Los Angeles"), ("iron-and-steel", "Steelworks", "POSCO Gwangyang"), ("electricity-generation", "Power station", "Vindhyachal"), ("international-shipping", "Port, international ships", "Singapore"), ("international-aviation", "Airport, international flights", "Dubai"), ("oil-and-gas-refining", "Oil refinery", "Jamnagar"), ("coal-mining", "Coal mine", "North Antelope Rochelle"), ("cement", "Cement works", "Changzhou"), ("solid-waste-disposal", "Landfill", "Sudokwon")]
rows = []
for s, k, short in K:
    a = json.loads(fetch(f"https://api.climatetrace.org/v6/assets?year=2025&gas=co2e_100yr&limit=5&subsectors={s}"))["assets"]; time.sleep(1)
    a = max(a, key=lambda x: x["EmissionsSummary"][0]["EmissionsQuantity"]); assert a["Sector"] == s and short in a["Name"], a["Name"]
    rows.append([k, short, a["Name"], a["Country"], round(a["EmissionsSummary"][0]["EmissionsQuantity"] / 1e6, 1), a["Id"]])
assert 1 < rows[-1][4] < rows[0][4] < 200
save("data/biggest-emitters.csv", ["kind", "place", "source_name", "country_code", "million_tonnes_co2e", "climate_trace_id"], sorted(rows, key=lambda r: -r[4]))
