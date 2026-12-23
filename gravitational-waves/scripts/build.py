"""Every gravitational wave signal in the GWOSC cumulative catalogue, and the running total by date. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
g = pd.read_csv(src("https://gwosc.org/eventapi/csv/GWTC/"))
g = g[~g.commonName.isin(["GW230630_070659", "GW250210_123213"])].copy()  # the collaboration judged these two to be noise; the online list still has them
g["utc"] = pd.to_datetime(g.GPS + 315964800 - 18, unit="s").dt.floor("s")  # GPS time runs 18 seconds ahead of UTC since 2017, 17 before
g.loc[g.GPS < 1167264018, "utc"] += pd.Timedelta(seconds=1)
g = g.sort_values("GPS"); g["date"] = g.utc.dt.strftime("%Y-%m-%d"); g["time_utc"] = g.utc.dt.strftime("%H:%M:%S")
N = {"commonName": "signal", "catalog.shortName": "catalogue", "mass_1_source": "mass_1_suns", "mass_2_source": "mass_2_suns", "total_mass_source": "total_mass_suns", "final_mass_source": "final_mass_suns", "luminosity_distance": "distance_megaparsecs", "network_matched_filter_snr": "signal_to_noise", "p_astro": "chance_real", "far": "false_alarms_per_year"}
g = g.rename(columns=N); g["reference"] = g.reference.where(~g.reference.str.startswith("/"), "https://gwosc.org" + g.reference); save(g[["signal", "date", "time_utc", "catalogue", "mass_1_suns", "mass_2_suns", "total_mass_suns", "final_mass_suns", "distance_megaparsecs", "redshift", "signal_to_noise", "false_alarms_per_year", "chance_real", "reference"]], "data/signals.csv")
t = g.groupby("date").size().cumsum().rename("signals_so_far").reset_index(); save(t, "data/signals-so-far.csv")
print(len(g), g.signal.is_unique, g.date.min(), g.date.max(), g.date.str[:4].value_counts().sort_index().to_dict()); print(g.nlargest(3, "total_mass_suns")[["signal", "total_mass_suns", "date"]]); print(g.isna().sum().to_dict()); print(g[g.mass_2_suns < 3][["signal", "mass_1_suns", "mass_2_suns"]]); print(g.chance_real.describe(), (g.chance_real < .9).sum()); print(g.head(3).to_string())
