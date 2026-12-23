"""Tate's collection as of October 2014: works with artist, title, date and year bought or given, and the artists. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
T = "https://raw.githubusercontent.com/tategallery/collection/master/"; w = pd.read_csv(src(T + "artwork_data.csv", 1), low_memory=False); a = pd.read_csv(src(T + "artist_data.csv", 2)); cl = lambda s: s.str.replace(r"\s+", " ", regex=True).str.strip()
o = w[["id", "artist", "artistRole", "title", "year", "medium", "acquisitionYear"]].copy(); o.columns = ["id", "artist", "role", "title", "year", "medium", "acquired"]; 
for k in ("artist", "title", "medium"): o[k] = cl(o[k])
for k in ("year", "acquired"): o[k] = pd.to_numeric(o[k], errors="coerce").astype("Int64")
o.insert(2, "artist_id", w.artistId); save(o.sort_values("id"), "data/works.csv")
b = a[["id", "name", "gender", "yearOfBirth", "yearOfDeath", "placeOfBirth"]].copy(); b.columns = ["id", "name", "sex", "born", "died", "birthplace"]; b["name"] = cl(b.name); b["sex"] = b.sex.str.lower()
for k in ("born", "died"): b[k] = pd.to_numeric(b[k], errors="coerce").astype("Int64")
b["works"] = b.id.map(w.artistId.value_counts()).fillna(0).astype(int); save(b.sort_values("id"), "data/artists.csv"); t = b.assign(works=b.id.map(w[w.artistRole == "artist"].artistId.value_counts())).nlargest(12, "works")[["name", "works"]].astype({"works": int}); t["name"] = t.name.str.replace(r"(, OM, CH|, Sir|, Esq)", "", regex=True).replace({"Turner, Joseph Mallord William": "J. M. W. Turner", "British (?) School": "British (?) School", "Phillips Tom": "Tom Phillips", "Paolozzi Eduardo": "Eduardo Paolozzi"}).map(lambda s: " ".join(reversed(s.split(", ")))); t.columns = ["artist", "works"]; save(t, "data/works-by-artist.csv")
print(t, len(o), len(b), o.isna().sum(), b.isna().sum(), o.year.min(), o.year.max()); u = o[o.artist.str.contains("Turner, Joseph Mallord", na=False)]; print(len(u), len(u) / len(o), u.medium.value_counts().head(5), u.acquired.value_counts().head(3), (b.sex == "female").mean()); print(u.medium.str.contains("oil", case=False, na=False).sum()); print(w[w.artistId.eq(b.id[b.works.idxmax()])].title.str.contains("Blank|Inscription").sum())
