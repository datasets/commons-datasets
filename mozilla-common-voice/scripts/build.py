"""Hours, speakers and clips by language in Common Voice scripted speech 28.0. Run from the entry folder."""
import csv, io, sys, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
import json
SRC = "https://raw.githubusercontent.com/common-voice/cv-dataset/main/datasets/scripted-speech/cv-corpus-28.0-2026-12-04.json"
cldr = json.loads(fetch("https://raw.githubusercontent.com/unicode-org/cldr-json/main/cldr-json/cldr-localenames-full/main/en/languages.json"))["main"]["en"]["localeDisplayNames"]["languages"]
glot = {}
for r in csv.DictReader(io.StringIO(fetch("https://raw.githubusercontent.com/datasets/commons-datasets/main/glottolog/data/languages.csv").decode())): glot.setdefault(r["iso_639_3"], r["name"])
NEW = {"gsw": "Alsatian", "lrk": "Loarki", "qxt": "Santa Ana de Tusi Pasco Quechua", "ipk": "Inupiaq",
       "zh-CN": "Chinese (China)", "zh-HK": "Chinese (Hong Kong)", "zh-TW": "Chinese (Taiwan)", "rm-sursilv": "Romansh (Sursilvan)", "rm-vallader": "Romansh (Vallader)"}  # codes missing or doubled in the lists, or used differently by Mozilla
def name(c): return NEW.get(c) or cldr.get(c) or glot.get(c) or cldr.get(c.split("-")[0]) or glot.get(c.split("-")[0]) or ""
d = json.loads(fetch(SRC))
rows = [[k, name(k), round(v["validHrs"], 2), round(v["totalHrs"], 2), v["clips"], v["users"], round(v["size"] / 1e9, 2)] for k, v in d["locales"].items()]
rows.sort(key=lambda r: (-r[2], r[0]))
save("data/hours-by-language.csv", ["language_code", "language", "checked_hours", "recorded_hours", "clips", "speakers", "size_gb"], rows)
print(len(rows), d["totalHrs"], d["totalValidHrs"], [r[0] for r in rows if not r[1]])
