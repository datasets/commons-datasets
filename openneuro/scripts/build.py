"""Public OpenNeuro datasets by year, from its GraphQL API. Run from the entry folder: python3 scripts/build.py"""
import base64, csv, json, urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
MRI = ("mri", "bold", "t1w", "t2w", "t1map", "sbref", "dwi", "fieldmap")  # older datasets list scan types
KEEP = {"mri", "eeg", "ieeg", "meg", "pet", "nirs", "mrs", "motion", "beh"}  # drops file types such as "events"
Q = "{ datasets(first: 100, after: %s, orderBy: {created: ascending}) { pageInfo { count } edges { node { id publishDate latestSnapshot { summary { modalities subjects size } } } } } }"
def page(offset):
    cur = json.dumps(base64.b64encode(json.dumps({"offset": offset}, separators=(",", ":")).encode()).decode()) if offset else "null"
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": Q % cur}).encode(),
                                 {"User-Agent": "DataHub (datahub.io)", "Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=60).read())["data"]["datasets"]
total = page(0)["pageInfo"]["count"]
with ThreadPoolExecutor(4) as ex: pages = list(ex.map(page, range(0, total, 100)))
nodes = [e["node"] for p in pages for e in p["edges"] if e]
n, eeg, people = Counter(), Counter(), Counter()
with open("data/datasets.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["dataset_id", "published", "modalities", "participants", "size_gb"])
    for d in sorted(nodes, key=lambda d: d["id"]):
        s = (d.get("latestSnapshot") or {}).get("summary") or {}
        y = (d["publishDate"] or "")[:4]; mods = sorted({"mri" if m.lower() in MRI else m.lower() for m in (s.get("modalities") or [])} & KEEP)
        w.writerow([d["id"], (d["publishDate"] or "")[:10], ";".join(mods), len(s["subjects"]) if s.get("subjects") else "", round(s["size"] / 1e9, 4) if s.get("size") else ""])
        if y: n[y] += 1; eeg[y] += "eeg" in mods; people[y] += len(s.get("subjects") or [])
with open("data/datasets-per-year.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["year", "new_datasets", "of_which_eeg", "participants"])
    for y in sorted(n): w.writerow([y, n[y], eeg[y], people[y]])
print(total, len(nodes))
