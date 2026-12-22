"""Results in the catalogue by field, year and kind of test. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
from collections import Counter
SRC = "https://raw.githubusercontent.com/marcello-pichini/ai-science-tracker/main/data/discoveries.csv"
csv.field_size_limit(10**9)
d = list(csv.DictReader(io.StringIO(fetch(SRC).decode())))
c = Counter((r["field"], r["publication_date"][:4], r["test_type"], r["publication_status"]) for r in d)
save("data/results-by-field-and-test.csv", ["field", "year_published", "test_type", "publication_status", "results"], [[*k, n] for k, n in sorted(c.items())])
NAMES = {"retrospective or benchmark": "Past data or a benchmark", "direct test": "New experiment or calculation in the same study", "prospective or independent check": "Tested ahead of time, or confirmed by others", "replication or operational use": "Confirmed repeatedly, or proven in long use", "not reported": "No clear test reported"}
t = Counter(r["test_type"] for r in d)
save("data/results-by-test.csv", ["how_tested", "test_type", "results", "percent"], [[NAMES[k], k, n, round(100 * n / len(d), 2)] for k, n in t.most_common()])
print(len(d), t, max(r["added_date"] for r in d))
