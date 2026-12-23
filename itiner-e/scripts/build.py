"""Roads of the Roman Empire from Itiner-e: one row for each road segment with its length, totals by certainty, and points along the main roads for a map. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import math, sqlite3, struct, tempfile
f = tempfile.NamedTemporaryFile(suffix=".gpkg"); f.write(src("https://zenodo.org/api/records/17122148/files/itinere_roads.gpkg/content").read()); f.flush(); db = sqlite3.connect(f.name); t = db.execute("select table_name from gpkg_contents").fetchone()[0]; geo = db.execute("select column_name from gpkg_geometry_columns").fetchone()[0]; d = pd.read_sql(f'select * from "{t}"', db); A, E2 = 6378137.0, 0.00669437999014; E1 = math.sqrt(E2)
def lines(b):
    k = 8 + {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(b[3] >> 1) & 7]
    def geom(k):
        o = "<" if b[k] else ">"; ty = struct.unpack_from(o + "I", b, k + 1)[0]; k += 5; f = ty & 0xFFFF if ty > 0x20000000 else ty; dim = 2 + (1 if f // 1000 in (1, 2) else 2 if f // 1000 == 3 else 0) + (bool(ty & 0x80000000) + bool(ty & 0x40000000)); n = struct.unpack_from(o + "I", b, k)[0]; k += 4
        if f % 1000 == 2: v = struct.unpack_from(o + f"{n * dim}d", b, k); return [[(v[i], v[i + 1]) for i in range(0, n * dim, dim)]], k + 8 * n * dim
        out = []
        for _ in range(n): g, k = geom(k); out += g
        return out, k
    return geom(k)[0]
def ll(x, y):
    q = math.exp(-y / A); p = math.pi / 2 - 2 * math.atan(q)
    for _ in range(6): s = E1 * math.sin(p); p = math.pi / 2 - 2 * math.atan(q * ((1 - s) / (1 + s)) ** (E1 / 2))
    return math.degrees(x / A), math.degrees(p)
KM, P, carry = [], [], 0.0; STEP = 15.0
for b, ty, se in zip(d[geo], d.Type, d.Segment_s):
    km = 0
    for l in lines(b):
        for (x1, y1), (x2, y2) in zip(l, l[1:]):
            p = ll((x1 + x2) / 2, (y1 + y2) / 2)[1]; sc = math.cos(math.radians(p)) / math.sqrt(1 - E2 * math.sin(math.radians(p)) ** 2); s = math.hypot(x2 - x1, y2 - y1) * sc / 1000; km += s
            if ty == "Main Road" and s:
                at = STEP - carry
                while at <= s: f = at / s; P.append((*ll(x1 + f * (x2 - x1), y1 + f * (y2 - y1)), se)); at += STEP
                carry = (carry + s) % STEP
    KM.append(km)
d["length_km"] = KM; blank = lambda s: s.mask(s == 9999).astype("Int64"); o = pd.DataFrame({"id": d.fid, "name": d.Name.str.strip(), "type": d.Type.str.replace(" Road", "").str.lower(), "certainty": d.Segment_s.str.lower(), "length_km": d.length_km.round(2), "average_slope": d.Avg_Slope.round(1), "built": blank(d.Lower_Date), "used_until": blank(d.Upper_Date), "construction_period": d.Cons_per_e.str.replace(r"\s+", " ", regex=True).str.strip(), "source": d.Bibliograp.str.replace(r"\s+", " ", regex=True).str.strip()}); save(o, "data/roads.csv")
a = o.assign(length_km=d.length_km).groupby(["certainty", "type"]).length_km.sum().unstack(); a["total_km"] = a.sum(axis=1); a["percent"] = 100 * a.total_km / a.total_km.sum(); a = a.sort_values("total_km", ascending=False).round({"main": 0, "secondary": 0, "total_km": 0, "percent": 1}).astype({"main": int, "secondary": int, "total_km": int}).reset_index().rename(columns={"main": "main_km", "secondary": "secondary_km"}); a["certainty"] = a.certainty.str.capitalize(); save(a, "data/length-by-certainty.csv")
m = pd.DataFrame(P, columns=["longitude", "latitude", "certainty"]).round({"longitude": 3, "latitude": 3}); m["certainty"] = m.certainty.str.lower(); save(m, "data/main-road-points.csv"); print(a, o.length_km.sum(), len(m), m.describe(), o.isna().sum(), m.certainty.value_counts()); print(o.sort_values("length_km").tail(3))
