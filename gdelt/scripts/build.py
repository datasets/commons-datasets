"""Events GDELT 1.0 recorded each year, from its own yearly totals. The source also has a 1920 row: events of early January 2020 with the wrong year. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
rows = [r for r in csv.reader(io.StringIO(fetch("https://data.gdeltproject.org/normfiles/yearly.csv").decode())) if r and int(r[0]) >= 1979]
save("data/events-by-year.csv", ["year", "events", "events_millions"], [[int(y), int(n), round(int(n) / 1e6, 1)] for y, n in rows])
print(len(rows), sum(int(n) for _, n in rows))
