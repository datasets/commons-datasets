"""The figures on Minard's map of Napoleon's march to Moscow, with temperatures put into Celsius. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
B = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/HistData/Minard."; t, c, w = (pd.read_csv(src(B + n + ".csv", i)) for i, n in enumerate(("troops", "cities", "temp"), 1))
t = t.rename(columns={"rownames": "point", "long": "longitude", "lat": "latitude", "survivors": "soldiers", "group": "column"}); t["direction"] = t.direction.map({"A": "to Moscow", "R": "back"}); t["column"] = t.column.map({1: "main", 2: "second", 3: "third"}); save(t[["point", "column", "direction", "longitude", "latitude", "soldiers"]], "data/soldiers.csv")
names = {"Kowno": "Kaunas", "Wilna": "Vilnius", "Smorgoni": "Smarhon", "Moiodexno": "Maladzyechna", "Gloubokoe": "Hlybokaye", "Studienska": "Studzionka", "Polotzk": "Polotsk", "Witebsk": "Vitebsk", "Orscha": "Orsha", "Mohilow": "Mogilev", "Dorogobouge": "Dorogobuzh", "Wixma": "Vyazma", "Chjat": "Gagarin", "Mojaisk": "Mozhaysk", "Moscou": "Moscow", "Tarantino": "Tarutino", "Malo-Jarosewii": "Maloyaroslavets"}; c["place"] = c.city.map(names).fillna(c.city); c = c.rename(columns={"city": "name_on_map", "long": "longitude", "lat": "latitude"})
m = []
for _, g in t.groupby(["column", "direction"], sort=False):
    q = g.to_dict("records")
    for u, v in zip(q, q[1:]):
        n = max(2, round(((u["longitude"] - v["longitude"]) ** 2 + (1.7 * (u["latitude"] - v["latitude"])) ** 2) ** .5 / .025)); w8 = max(1, round(u["soldiers"] / 340000 * 36))
        m += [dict(direction=u["direction"], longitude=round(u["longitude"] + (v["longitude"] - u["longitude"]) * i / n, 3), latitude=round(u["latitude"] + (v["latitude"] - u["latitude"]) * i / n, 3), soldiers=u["soldiers"], line_width=w8) for i in range(n + 1)]
    m.append(dict(direction=u["direction"]))
m = pd.DataFrame(m); m["line_width"] = m.line_width.astype("Int64"); m["soldiers"] = m.soldiers.astype("Int64"); save(m, "data/map.csv")
save(c[["place", "name_on_map", "longitude", "latitude"]], "data/places.csv")
w["celsius"] = (w.temp * 1.25).round(2); w["date"] = w.date.map(lambda s: f"1812-{dict(Oct=10, Nov=11, Dec=12)[s[:3]]}-{s[3:]}" if isinstance(s, str) else None); save(w.rename(columns={"long": "longitude", "temp": "reaumur"})[["date", "longitude", "reaumur", "celsius"]], "data/temperatures.csv")
print(t.groupby(["column", "direction"]).soldiers.agg(["first", "last"])); print(w, c.name_on_map.tolist())
