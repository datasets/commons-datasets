"""Challenger O-rings: damage to the seals on 23 space shuttle flights and the temperature at launch. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(src("https://archive.ics.uci.edu/static/public/92/challenger+usa+space+shuttle+o+ring.zip")); rd = lambda n: pd.read_csv(io.BytesIO(z.read(n)), sep=r"\s+", header=None, names=["o_rings", "damaged", "temperature_f", "test_pressure_psi", "flight"])
a, b = rd("o-ring-erosion-or-blowby.data"), rd("o-ring-erosion-only.data"); a["eroded"] = b.damaged; a["temperature_c"] = ((a.temperature_f - 32) / 1.8).round(1); save(a[["flight", "temperature_f", "temperature_c", "test_pressure_psi", "o_rings", "damaged", "eroded"]], "data/flights.csv")
c = a.groupby(["temperature_f", "damaged"]).size().rename("flights").reset_index(); save(c, "data/flights-by-temperature.csv"); print(a, c); w = a[a.temperature_f < 65]; print(len(w), (w.damaged > 0).sum(), len(a) - len(w), (a[a.temperature_f >= 65].damaged > 0).sum())
