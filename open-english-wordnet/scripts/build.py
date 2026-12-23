"""Words and their number of meanings from Open English WordNet 2026. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(io.BytesIO(src("https://github.com/globalwordnet/english-wordnet/releases/download/2026-edition/english-wordnet-2026-json.zip").read())); M = {}; T = []; E = []; K = dict(n="noun", v="verb", a="adjective", s="adjective", r="adverb")
for f in z.namelist():
    if f.endswith(".json") and "entries-" not in f and "frames" not in f:
        t = f.split("/")[-1][:-5]
        for i, v in json.load(z.open(f)).items(): M[i] = v["definition"][0]; T.append((t, len(v["members"])))
for f in z.namelist():
    if "entries-" in f:
        for w, e in json.load(z.open(f)).items():
            for p, q in e.items(): E += [(w, K[p[0]], x["synset"]) for x in q["sense"]]
e = pd.DataFrame(E, columns=["word", "part_of_speech", "m"]); w = e.groupby(["word", "part_of_speech"]).m.agg(meanings="nunique").reset_index(); save(w, "data/words.csv")
t = w.pivot_table(index="word", columns="part_of_speech", values="meanings", fill_value=0).astype(int); t["meanings"] = t.sum(axis=1); t = t.reset_index().sort_values(["meanings", "word"], ascending=[False, True])[["word", "meanings", "noun", "verb", "adjective", "adverb"]]; save(t.head(100), "data/most-meanings.csv")
b = e[e.word.isin(t.word.head(20))].copy(); b["meaning"] = b.m.map(M); save(b[["word", "part_of_speech", "meaning"]], "data/meanings-of-the-top-20.csv")
s = pd.DataFrame(T, columns=["t", "n"]).groupby("t").n.agg(meanings="size", words="sum").reset_index(); s.insert(0, "part_of_speech", s.t.str.split(".").str[0].map(dict(noun="noun", verb="verb", adj="adjective", adv="adverb"))); s["subject"] = s.t.str.split(".").str[1].replace({"all": "general", "pert": "relating to a noun", "ppl": "participle", "speaker_oriented": "view of the speaker"}); save(s[["part_of_speech", "subject", "meanings", "words"]].sort_values("meanings", ascending=False), "data/meanings-by-subject.csv")
print(len(w), t.shape, len(M), (t.meanings == 1).mean(), len(e)); print(t.head(20)); print(s.sort_values("meanings").tail(12)); print(w.part_of_speech.value_counts()); print(set(e.m) - set(M).__len__() if False else len(set(e.m) - set(M)))
