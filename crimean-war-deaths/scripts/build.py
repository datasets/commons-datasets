"""Deaths in the British army in the Crimean War by month and cause. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/HistData/Nightingale.csv")).rename(columns={"Date": "month", "Army": "soldiers", "Disease": "disease", "Wounds": "wounds", "Other": "other_causes", "Disease.rate": "disease_rate", "Wounds.rate": "wounds_rate", "Other.rate": "other_rate"}); save(d[["month", "soldiers", "disease", "wounds", "other_causes", "disease_rate", "wounds_rate", "other_rate"]], "data/deaths-by-month.csv")
print(len(d), d[["disease", "wounds", "other_causes"]].sum().to_dict(), d.disease.sum() / d.wounds.sum(), d.nlargest(2, "disease")); q = (12000 * d.disease / d.soldiers).round(1); print((q - d.disease_rate).abs().max(), (d.wounds > d.disease).sum())
