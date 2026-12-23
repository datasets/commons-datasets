"""Marvel and DC comic book characters up to 2013. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
P = []
for n, f in (("DC", "dc"), ("Marvel", "marvel")):
    d = pd.read_csv(src("https://raw.githubusercontent.com/fivethirtyeight/data/master/comic-characters/" + f + "-wikia-data.csv", 1 + (n == "Marvel"))); d.columns = [c.lower().strip() for c in d.columns]; d.insert(0, "publisher", n); P.append(d)
d = pd.concat(P); t = lambda s: s.str.replace(r" ?(Characters|Identity|Eyes|Hair|Eyeballs)$", "", regex=True).str.strip(); o = pd.DataFrame(dict(publisher=d.publisher, page_id=d.page_id, name=d.name if isinstance(d.name, pd.Series) else d["name"], sex=t(d.sex).str.lower(), side=t(d["align"]).str.lower(), identity=t(d.id).str.lower(), eyes=t(d.eye).str.lower(), hair=t(d.hair).str.lower(), alive=t(d.alive).str.lower(), appearances=d.appearances.astype("Int64"), year=d.year.astype("Int64"))); o["name"] = o.name.str.replace(chr(92), "", regex=False); save(o, "data/characters.csv"); print(len(o), o.isna().mean().round(3)); [print(o[c].value_counts().head(9)) for c in ("sex", "side", "identity", "alive")]
k = o[o.sex.isin(["male", "female"]) & o.year.between(1940, 2013)].copy(); k["decade"] = (k.year // 10 * 10).astype(int); g = k.groupby(["publisher", "decade"]).sex.agg(characters="size", women=lambda s: (s == "female").sum()).reset_index(); h = k.groupby("decade").sex.agg(characters="size", women=lambda s: (s == "female").sum()).reset_index(); h.insert(0, "publisher", "Both"); g = pd.concat([h, g]); g["percent_women"] = (100 * g.women / g.characters).round(1); save(g, "data/women-by-decade.csv"); print(g); print(o.sort_values("appearances", ascending=False).head(12).to_string()); q = o[o.sex.isin(["male", "female"])]; print((q.sex == "female").mean(), pd.crosstab(q.sex, q.side, normalize="index"), len(q)); print(o[o.appearances >= 100].sex.value_counts())
