"""Sounds by how many languages have them, and the size of each sound inventory, from PHOIBLE. Needs pandas. Run from the entry folder."""
import csv, io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
BASE = "https://raw.githubusercontent.com/cldf-datasets/phoible/master/cldf/"
rd = lambda f: pd.read_csv(fetch(BASE + f), dtype=str, keep_default_na=False)
V, P, L = rd("values.csv"), rd("parameters.csv").set_index("ID"), rd("languages.csv").set_index("ID")
V["kind"] = V.Parameter_ID.map(P.SegmentClass); N = V.Language_ID.nunique()
s = V.groupby("Parameter_ID").Language_ID.nunique().sort_values(ascending=False)
f = pd.DataFrame(dict(sound=[P.Name[k] for k in s.index], kind=[P.SegmentClass[k] for k in s.index], languages=s.values)); f["percent_of_languages"] = (100 * f.languages / N).round(2)
save(f.sort_values(["languages", "sound"], ascending=[False, True]), "data/sounds.csv")
i = V.groupby(["Inventory_ID", "Language_ID"]).kind.value_counts().unstack(fill_value=0).reset_index()
i["consonants_and_vowels"] = i.consonant + i.vowel
for a, b in (("language", "Name"), ("family", "Family_Name"), ("macroarea", "Macroarea"), ("latitude", "Latitude"), ("longitude", "Longitude"), ("iso_639_3", "ISO639P3code")): i[a] = i.Language_ID.map(L[b])
i = i.rename(columns={"Inventory_ID": "inventory_id", "Language_ID": "glottocode", "consonant": "consonants", "vowel": "vowels", "tone": "tones"})
i["inventory_id"] = i.inventory_id.astype(int)
save(i.sort_values("inventory_id")[["inventory_id", "language", "glottocode", "iso_639_3", "family", "macroarea", "latitude", "longitude", "consonants", "vowels", "tones", "consonants_and_vowels"]], "data/inventories.csv")
EX = {"m": "m, as in man", "i": "i, as in machine", "k": "k, as in sky", "j": "y, as in yes", "u": "u, as in rule", "a": "a, as in Spanish casa", "p": "p, as in spy", "w": "w, as in we", "n": "n, as in no", "t": "t, as in sty", "l": "l, as in leaf", "s": "s, as in see", "ŋ": "ng, as in sing", "b": "b, as in bee", "h": "h, as in hat", "ɡ": "g, as in go", "d": "d, as in day", "f": "f, as in fan", "ʃ": "sh, as in ship", "v": "v, as in van", "z": "z, as in zoo", "θ": "th, as in thin", "ð": "th, as in this"}
save(f[f.sound.isin(EX)].assign(example=lambda x: x.sound.map(EX))[["example", "sound", "languages", "percent_of_languages"]].assign(percent_whole=lambda x: x.percent_of_languages.round().astype(int)), "data/familiar-sounds.csv")
print(N, len(f), len(i)); print(f.head(20)); print(open("data/familiar-sounds.csv").read())
