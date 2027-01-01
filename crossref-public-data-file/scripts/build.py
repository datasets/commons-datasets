"""Records in Crossref by year of publication and by type, from its public API. Run from the entry folder."""
import csv, io, json, sys, urllib.request
UA = {"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"}
def fetch(u, **h): return urllib.request.urlopen(urllib.request.Request(u, headers={**UA, **h}), timeout=600).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)

def facet(f): return json.loads(fetch(f"https://api.crossref.org/works?rows=0&facet={f}:*"))["message"]
m = facet("published"); v = m["facets"]["published"]["values"]; assert m["total-results"] > 1.8e8
save("data/records-by-year.csv", ["year", "records", "records_millions"], [[y, v[str(y)], round(v[str(y)] / 1e6, 3)] for y in range(1950, 2026)])
t = facet("type-name"); k = t["facets"]["type-name"]["values"]
save("data/records-by-type.csv", ["type", "records", "percent_of_all"], [[a, b, round(100 * b / t["total-results"], 2)] for a, b in sorted(k.items(), key=lambda x: -x[1])])
print(m["total-results"], sum(v.values()))
