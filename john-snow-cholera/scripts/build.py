"""Deaths, pumps and streets from John Snow's 1854 map, with the nearest pump to each death in a straight line. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
B = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/HistData/Snow."; d, p, s = (pd.read_csv(src(B + f + ".csv", i)) for i, f in enumerate(("deaths", "pumps", "streets"), 1))
FULL = {"Castle St E": "Castle Street East", "Oxford St #1": "Oxford Street 1", "Oxford St #2": "Oxford Street 2", "Gt Marlborough": "Great Marlborough Street", "Broad St": "Broad Street", "Warwick": "Warwick Street", "Briddle St": "Bridle Street", "Dean St": "Dean Street", "Coventry St": "Coventry Street", "Vigo St": "Vigo Street"}  # one map unit is about 54 metres (cholera package for R); the HistData help page says 100
p["pump_name"] = p.label.replace(FULL); q = ((d.x.values[:, None] - p.x.values) ** 2 + (d.y.values[:, None] - p.y.values) ** 2) ** .5
d["nearest_pump"] = p.pump_name.values[q.argmin(1)]; d["distance_metres"] = (54 * q.min(1)).round().astype(int); d = d.rename(columns={"case": "death"}); save(d[["death", "x", "y", "nearest_pump", "distance_metres"]].round(3), "data/deaths.csv")
k = d.nearest_pump.value_counts(); p["deaths_nearest"] = p.pump_name.map(k).fillna(0).astype(int); save(p[["pump", "pump_name", "x", "y", "deaths_nearest"]].round(3), "data/pumps.csv")
save(s[["street", "x", "y"]].round(3), "data/streets.csv")
r = []
for i, g in s.groupby("street"): r += [("street", a, b) for a, b in zip(g.x, g.y)] + [("street", None, None)]
r += [("near" if n == "Broad Street" else "far", a, b) for n, a, b in zip(d.nearest_pump, d.x, d.y)] + [("broad street pump" if n == "Broad Street" else "pump", a, b) for n, a, b in zip(p.pump_name, p.x, p.y)]
save(pd.DataFrame(r, columns=["kind", "x", "y"]).round(3), "data/map.csv")
print(len(d), len(p), s.street.nunique(), k.to_dict(), k.iloc[0] / len(d)); print(d.distance_metres.describe(), s[["x", "y"]].describe())
