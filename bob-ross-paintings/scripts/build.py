"""What is in each of the 403 paintings on The Joy of Painting with Bob Ross. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/fivethirtyeight/data/master/bob-ross/elements-by-episode.csv")); E = list(d.columns[2:]); d["season"] = d.EPISODE.str[1:3].astype(int); d["episode"] = d.EPISODE.str[4:6].astype(int); d["title"] = d.TITLE.str.strip('"').str.strip().str.title().str.replace("'S", "'s"); print(len(E), d[E].isna().sum().sum(), d[E].max().max())
N = {"TREE": "At least one tree", "TREES": "At least two trees", "MOUNTAIN": "At least one mountain", "MOUNTAINS": "At least two mountains", "LAKE": "Lake", "GRASS": "Grass", "RIVER": "River", "BUSHES": "Bushes", "STRUCTURE": "Building, bridge or dock", "DECIDUOUS": "Leafy tree", "CONIFER": "Conifer", "CLOUDS": "Clouds", "SNOWY_MOUNTAIN": "Snowy mountain", "CUMULUS": "Cumulus cloud", "PERSON": "Person", "GUEST": "Guest painter", "STEVE_ROSS": "Steve Ross", "DIANE_ANDRE": "Diane Andre", "SUN": "Sun", "MOON": "Moon"}; nm = lambda e: N.get(e, e.replace("_", " ").capitalize())
c = pd.DataFrame(dict(element=[nm(e) for e in E], paintings=[int(d[e].sum()) for e in E])); c["percent"] = (100 * c.paintings / len(d)).round(1); save(c.sort_values(["paintings", "element"], ascending=[False, True]), "data/elements.csv"); print(c.sort_values("paintings", ascending=False).to_string())
o = d[["season", "episode", "title"] + E].copy(); o.columns = ["season", "episode", "title"] + [e.lower() for e in E]; save(o, "data/paintings.csv"); print(len(d), d.season.max(), d.groupby("season").size().unique(), d.EPISODE.duplicated().sum()); t = d[d.TREE == 0]; print(len(t)); print(d[d.PERSON == 1].title.tolist()); print(d.title.head(8).tolist(), len(d[(d.GUEST == 1) | (d.STEVE_ROSS == 1) | (d.DIANE_ANDRE == 1)]))
