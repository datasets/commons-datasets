"""Words borrowed from other languages in 41 languages, from the World Loanword Database. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
W = "https://raw.githubusercontent.com/lexibank/wold/master/cldf/"; f = pd.read_csv(src(W + "forms.csv", 1), low_memory=False, keep_default_na=False); p = pd.read_csv(src(W + "parameters.csv", 2)).set_index("ID"); l = pd.read_csv(src(W + "languages.csv", 3)).set_index("ID")
f["language"] = f.Language_ID.map(l.Name); f["meaning"] = f.Parameter_ID.map(p.Name); f["field"] = f.Parameter_ID.map(p.Semantic_field); f["borrowed"] = f.Borrowed.str[3:]; f["b"] = f.Borrowed.str[0].astype(int) <= 2
u = f.drop_duplicates("Word_ID"); g = u.groupby("language").b.agg(words="size", borrowed="sum").reset_index(); g["percent_borrowed"] = (100 * g.borrowed / g.words).round(1); g["family"] = g.language.map(l.set_index("Name").Family); g["latitude"] = g.language.map(l.set_index("Name").Latitude); g["longitude"] = g.language.map(l.set_index("Name").Longitude); save(g.sort_values("percent_borrowed", ascending=False), "data/borrowed-by-language.csv"); print(g.sort_values("percent_borrowed").to_string())
k = f.groupby("field").b.agg(words="size", borrowed="sum").reset_index(); k["percent_borrowed"] = (100 * k.borrowed / k.words).round(1); save(k.sort_values("percent_borrowed", ascending=False), "data/borrowed-by-field.csv"); print(k)
o = f[["language", "meaning", "field", "Value", "borrowed", "Age"]].rename(columns={"Value": "word", "Age": "age"}); save(o, "data/words.csv"); print(len(o), o.isna().sum(), u.b.mean(), f.Word_ID.nunique())
