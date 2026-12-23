"""Adult income: people in a US census survey of 1994, with whether they earned over $50,000. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import io, zipfile
def z(p, n):
    f = zipfile.ZipFile(p); return f.read(n)

p = src("https://archive.ics.uci.edu/static/public/2/adult.zip"); C = "age employer weight education years_of_education marital_status occupation relationship race sex capital_gain capital_loss hours_per_week native_country income".split()
rd = lambda n, k: pd.read_csv(io.BytesIO(z(p, n)), names=C, skipinitialspace=True, skiprows=k, na_values="?").assign(part="train" if k == 0 else "test"); d = pd.concat([rd("adult.data", 0), rd("adult.test", 1)]); d["over_50k"] = d.income.str.startswith(">50K").map({True: "true", False: "false"}); save(d[["part"] + C[:-1] + ["over_50k"]], "data/adults.csv")
G = {**{k: "Below 9th grade" for k in ("Preschool", "1st-4th", "5th-6th", "7th-8th")}, **{k: "9th to 12th grade, no diploma" for k in ("9th", "10th", "11th", "12th")}, "HS-grad": "High school diploma", "Some-college": "Some college", "Assoc-voc": "Associate degree", "Assoc-acdm": "Associate degree", "Bachelors": "Bachelor's degree", "Masters": "Master's degree", "Prof-school": "Professional degree", "Doctorate": "Doctorate"}
d["level"] = d.education.map(G); a = d.assign(h=d.over_50k == "true").groupby("level").agg(people=("h", "size"), over_50k=("h", "sum"), o=("years_of_education", "min")).sort_values("o").reset_index(); a["percent_over_50k"] = (100 * a.over_50k / a.people).round().astype(int); save(a[["level", "people", "over_50k", "percent_over_50k"]].rename(columns={"level": "education"}), "data/income-by-education.csv")
print(len(d), d.part.value_counts().to_dict(), (d.over_50k == "true").mean(), a); print(d.isna().sum().to_dict(), d.age.min()); h = d.assign(h=d.over_50k == "true"); print(h.groupby("sex").h.agg(["mean", "size"])); print((h.h * h.weight).sum() / h.weight.sum()); q = h.assign(w=h.h * h.weight).groupby("level")[["w", "weight"]].sum(); print((q.w / q.weight).round(3)); print(d.duplicated().sum(), (d.capital_gain == 99999).sum())
