"""Red and white wines with their tests and scores, and average alcohol by score. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(src("https://archive.ics.uci.edu/static/public/186/wine+quality.zip"))
d = pd.concat([pd.read_csv(z.open(f"winequality-{c}.csv"), sep=";").assign(colour=c) for c in ("red", "white")]); d.columns = [c.replace(" ", "_").lower() for c in d.columns]
d = d.rename(columns={"quality": "score", "alcohol": "alcohol_percent"}); save(d[["colour", "score"] + [c for c in d.columns if c not in ("colour", "score")]], "data/wines.csv")
a = d.groupby(["colour", "score"]).agg(wines=("score", "size"), average_alcohol_percent=("alcohol_percent", "mean"), average_volatile_acidity=("volatile_acidity", "mean")).round({"average_alcohol_percent": 1, "average_volatile_acidity": 2}).reset_index(); save(a, "data/average-by-score.csv")
print(len(d), d.duplicated().sum(), d.isna().sum().sum()); print(a.to_string()); print(d.groupby("colour")[["alcohol_percent", "score"]].corr().round(2)); print(d.describe().T[["min", "max"]]); print(z.read("winequality.names").decode()[:3300])
