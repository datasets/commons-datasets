"""The stars bright enough to see with the naked eye (magnitude 6.5 or brighter) from the HYG database (14 MB compressed CSV). Needs pandas. Run from the entry folder."""
import csv, io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://codeberg.org/astronexus/hyg/media/branch/main/data/hyg/CURRENT/hyg_v44.csv.gz"), low_memory=False, compression="gzip")
v = d[(d.mag <= 6.5)].copy(); ok = v.dist < 100000
v["distance_light_years"] = (v.dist * 3.2616).round(1).where(ok); v["absolute_magnitude"] = v.absmag.where(ok); v["times_sun_brightness"] = v.lum.where(ok).map(lambda x: float(f"{x:.4g}") if x == x else x)
v = v.rename(columns=dict(id="hyg_id", hip="hipparcos_id", proper="name", bf="designation", con="constellation", ra="right_ascension_hours", dec="declination_degrees", mag="magnitude", ci="colour_index", spect="spectral_type"))
v["designation"] = v.designation.str.replace(r"\s+", " ", regex=True).str.strip(); v["hipparcos_id"] = v.hipparcos_id.astype("Int64")
v = v[["hyg_id", "hipparcos_id", "name", "designation", "constellation", "right_ascension_hours", "declination_degrees", "distance_light_years", "magnitude", "absolute_magnitude", "times_sun_brightness", "colour_index", "spectral_type"]].sort_values("magnitude")
save(v, "data/naked-eye-stars.csv")
s = v[(v.hyg_id > 0) & v.absolute_magnitude.notna()]; e = s[s.magnitude <= 6]
save(e[e.colour_index.notna()][["name", "colour_index", "absolute_magnitude"]].round(2), "data/colour-and-brightness.csv")
print(len(d), len(v), len(s), len(e), (e.absolute_magnitude < 4.85).sum(), (e.absolute_magnitude < 4.85).mean(), (s.absolute_magnitude < 4.85).mean(), e.distance_light_years.median(), len(v) - len(s))
