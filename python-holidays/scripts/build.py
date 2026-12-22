"""National public holidays in 2027 for every country the holidays library covers (pip install holidays==0.111).
Run from the entry folder: python3 scripts/build.py"""
import csv, datetime, json, urllib.request
import holidays
from holidays.utils import list_supported_countries
YEAR = 2027
req = urllib.request.Request("https://raw.githubusercontent.com/datasets/country-codes/main/data/country-codes.csv", headers={"User-Agent": "DataHub (datahub.io)"})
cc = {r["ISO3166-1-Alpha-2"]: r["CLDR display name"] or r["official_name_en"] for r in csv.DictReader(urllib.request.urlopen(req, timeout=60).read().decode().splitlines())}
cc["XK"] = "Kosovo"
out, days = [], []
for code in sorted(list_supported_countries(include_aliases=False)):
    h = holidays.country_holidays(code, years=YEAR, language="en_US")
    # A day off in every state or province is national too, even if the library lists it only by state (Australia's substitute days)
    subs = [holidays.country_holidays(code, subdiv=s, years=YEAR, language="en_US") for s in h.subdivisions]
    h = {**{d: subs[0][d] for d in (set.intersection(*map(set, subs)) if subs else ())}, **dict(h)}
    wk = 0
    for d, n in sorted(h.items()):
        out.append([code, cc.get(code, ""), d.isoformat(), n]); wk += d.weekday() < 5
    days.append([code, cc.get(code, ""), len(h), wk])
with open("data/public-holidays-2027.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["country_code", "country", "date", "holiday"]); w.writerows(out)
with open("data/holidays-by-country-2027.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["country_code", "country", "public_holidays", "on_weekdays"]); w.writerows(sorted(days, key=lambda r: (-r[2], r[0])))
# England stands in for the UK, whose four parts share only six. Nepal, Iran and China are left out: some of Nepal's days are for women
# or some districts only, Iran's weekend is Friday, and five of China's days are repaid by working at a weekend.
PICK = "JP KR IN US NG ZA IE FR BR IT ES DE CA MX AU CH".split()
england = sum(d.weekday() < 5 for d in holidays.country_holidays("GB", subdiv="ENG", years=YEAR))
with open("data/weekday-holidays-17-countries-2027.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["country", "weekday_holidays"]); w.writerows(sorted([[r[1], r[3]] for r in days if r[0] in PICK] + [["England", england]], key=lambda r: (-r[1], r[0])))
print(holidays.__version__, len(days), len(out), [r for r in days if not r[1]])
