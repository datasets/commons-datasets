"""Plural forms by language, and first day of the week by country, from CLDR 49. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
import json
BASE = "https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/"
J = lambda p: json.loads(fetch(BASE + p))
lang = J("cldr-localenames-full/main/en/languages.json")["main"]["en"]["localeDisplayNames"]["languages"]
terr = J("cldr-localenames-full/main/en/territories.json")["main"]["en"]["localeDisplayNames"]["territories"]
level = J("cldr-core/coverageLevels.json"); level = level.get("coverageLevels", level)
P = J("cldr-core/supplemental/plurals.json")["supplemental"]["plurals-type-cardinal"]
ORDER = ["zero", "one", "two", "few", "many", "other"]
rows = [[k, lang.get(k, ""), len(v), " ".join(o for o in ORDER if "pluralRule-count-" + o in v), level.get(k, "")] for k, v in P.items() if k != "und"]
rows.sort(key=lambda r: (-r[2], r[1] or r[0])); save("data/plural-forms-by-language.csv", ["language_code", "language", "plural_forms", "form_names", "coverage_level"], rows)
save("data/languages-by-plural-forms.csv", ["plural_forms", "label", "languages"], [[n, "1 form" if n == 1 else f"{n} forms", sum(r[2] == n for r in rows)] for n in range(1, 7)])
D = dict(mon="Monday", tue="Tuesday", wed="Wednesday", thu="Thursday", fri="Friday", sat="Saturday", sun="Sunday")
W = J("cldr-core/supplemental/weekData.json")["supplemental"]["weekData"]; F, S, E = W["firstDay"], W["weekendStart"], W["weekendEnd"]
save("data/week-by-country.csv", ["country_code", "country", "first_day_of_week", "weekend_starts", "weekend_ends"], sorted([k, terr.get(k, k), D[v], D[S.get(k, S["001"])], D[E.get(k, E["001"])]] for k, v in F.items() if len(k) == 2))
print(len(rows), [r for r in rows if r[2] >= 5], [r[0] for r in rows if not r[1]], [sum(r[2] == n for r in rows) for n in range(1, 7)])
