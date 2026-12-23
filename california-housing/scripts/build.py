"""California housing: 20,640 small areas in the 1990 census. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import tarfile
d = pd.read_csv(tarfile.open(fileobj=src("https://ndownloader.figshare.com/files/5976036")).extractfile("CaliforniaHousing/cal_housing.data"), header=None); d.columns = ["longitude", "latitude", "median_house_age", "total_rooms", "total_bedrooms", "people", "households", "median_income_10k_usd", "median_house_value_usd"]; I = ["median_house_age", "total_rooms", "total_bedrooms", "people", "households", "median_house_value_usd"]; d[I] = d[I].astype(int); save(d, "data/areas.csv")
b = pd.cut(d.median_income_10k_usd, [0, 2, 3, 4, 5, 6, 8, 16], labels=["Under $20,000", "$20,000 to $30,000", "$30,000 to $40,000", "$40,000 to $50,000", "$50,000 to $60,000", "$60,000 to $80,000", "Over $80,000"]); g = d.groupby(b, observed=True).median_house_value_usd.agg(areas="size", median_value_usd="median").astype(int).rename_axis("income").reset_index(); save(g, "data/value-by-income.csv"); print(g, len(d), d.duplicated().sum()); print((d.median_house_value_usd >= 500000).sum(), d.median_house_value_usd.max(), (d.median_house_age == 52).sum(), d.median_income_10k_usd.max(), d.median_house_value_usd.median(), d.people.sum(), d.corr().median_house_value_usd)
s = d[["longitude", "latitude", "median_house_value_usd"]].copy(); s["lon"] = (s.longitude * 10).round() / 10; s["lat"] = (s.latitude * 10).round() / 10; m = s.groupby(["lon", "lat"]).median_house_value_usd.agg(areas="size", median_value_usd="median").reset_index(); m["median_value_usd"] = m.median_value_usd.astype(int); m.columns = ["longitude", "latitude", "areas", "median_value_usd"]; save(m, "data/value-by-place.csv"); print(len(m), (m.median_value_usd >= 250000).sum())
