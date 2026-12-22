"""Games per month from Lichess's own counts file. Run from the entry folder: python3 scripts/build.py"""
import csv, re, urllib.request, calendar
SRC = "https://database.lichess.org/standard/counts.txt"
req = urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"})
txt = urllib.request.urlopen(req, timeout=60).read().decode()
with open("data/games-per-month.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["month", "rated_games", "rated_games_millions", "rated_games_per_day"])
    for m, n in sorted(re.findall(r"rated_(\d{4}-\d{2})\.pgn\.zst (\d+)", txt)):
        y, mo = map(int, m.split("-")); n = int(n)
        w.writerow([f"{m}-01", n, round(n / 1e6, 2), round(n / calendar.monthrange(y, mo)[1])])
