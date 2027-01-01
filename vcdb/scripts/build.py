"""VCDB incidents by kind of action and by kind of mistake. Run from the entry folder; optional argument: a downloaded vcdb.csv.zip."""
import csv, io, json, sys, urllib.request
UA = {"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"}
def fetch(u, **h): return urllib.request.urlopen(urllib.request.Request(u, headers={**UA, **h}), timeout=600).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)

import zipfile
csv.field_size_limit(10**9)
raw = open(sys.argv[1], "rb").read() if len(sys.argv) > 1 else fetch("https://raw.githubusercontent.com/vz-risk/VCDB/master/data/csv/vcdb.csv.zip")
seen, rows = set(), []
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    for r in csv.DictReader(io.TextIOWrapper(z.open("vcdb.csv"), "utf-8", errors="replace")):
        if r["incident_id"] not in seen: seen.add(r["incident_id"]); rows.append(r)
n, yes = len(rows), lambda r, c: r[c].strip().upper() == "TRUE"
assert n > 11000
A = {"Hacking": "Hacking", "Error": "Mistake", "Malware": "Malware", "Misuse": "Misuse by insiders", "Physical": "Theft or tampering", "Social": "Tricking people"}
a = sorted(([l, sum(yes(r, "action." + k) for r in rows)] for k, l in A.items()), key=lambda x: -x[1])
save("data/incidents-by-action.csv", ["action", "incidents", "percent_of_incidents"], [[l, c, round(100 * c / n)] for l, c in a])
V = {"Misdelivery": "Sent to the wrong person", "Publishing error": "Published by mistake", "Loss": "Lost", "Misconfiguration": "Set up wrongly", "Disposal error": "Thrown away carelessly"}
save("data/mistakes.csv", ["mistake", "incidents"], sorted(([l, sum(yes(r, "action.error.variety." + k) for r in rows)] for k, l in V.items()), key=lambda x: -x[1]))
B = ["Malware", "Hacking", "Social", "Physical", "Misuse"]
print(n, "only a mistake:", sum(yes(r, "action.Error") and not any(yes(r, "action." + b) for b in B) for r in rows), "SQL injection:", sum(yes(r, "action.hacking.variety.SQLi") for r in rows))
