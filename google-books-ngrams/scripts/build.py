"""How often "he" and "she", and some inventions, appear in English books by year, from the Google Books Ngram Viewer. Run from the entry folder."""
import csv, json, urllib.parse, urllib.request
def get(words): return json.load(urllib.request.urlopen(urllib.request.Request("https://books.google.com/ngrams/json?" + urllib.parse.urlencode({"content": ",".join(words), "year_start": 1850, "year_end": 2022, "corpus": "en", "smoothing": 0}), headers={"User-Agent": "DataHub (datahub.io)"}), timeout=60))
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
W = ["he", "she", "telegraph", "telephone", "radio", "television", "computer", "internet", "smartphone"]; T = {s["ngram"]: s["timeseries"] for s in get(W + [w.capitalize() for w in W])}; D = {w: [a + b for a, b in zip(T[w], T[w.capitalize()])] for w in W}; Y = range(1850, 2023)
save("data/words-by-year.csv", ["year"] + W, [[y] + [round(D[w][i] * 1e6, 3) for w in W] for i, y in enumerate(Y)])
r = [[y, round(D["he"][i] / D["she"][i], 2)] for i, y in enumerate(Y)]; save("data/he-for-every-she.csv", ["year", "he_for_every_she"], r)
print(max(r, key=lambda x: x[1]), min(r, key=lambda x: x[1]), r[0], r[-1], [x for x in r if x[0] % 10 == 0]); print({w: 1850 + max(range(173), key=D[w].__getitem__) for w in W})
