"""Credit card default in Taiwan: 30,000 customers in 2005. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://archive.ics.uci.edu/static/public/350/data.csv")); M = ["sep", "aug", "jul", "jun", "may", "apr"]; d.columns = ["customer", "limit_nt", "sex", "education", "marital_status", "age"] + ["late_" + m for m in M] + ["bill_" + m + "_nt" for m in M] + ["paid_" + m + "_nt" for m in M] + ["defaulted"]
print(d.education.value_counts(), d.marital_status.value_counts()); d["sex"] = d.sex.map({1: "male", 2: "female"}); d["education"] = d.education.map({1: "graduate school", 2: "university", 3: "high school", 4: "other"}); d["marital_status"] = d.marital_status.map({1: "married", 2: "single", 3: "other"}); print(d.drop(columns="customer").duplicated().sum(), d.isna().sum()[lambda s: s > 0], d.defaulted.mean()); d["defaulted"] = d.defaulted.map({1: "true", 0: "false"}); save(d, "data/customers.csv")
k = d.late_sep.clip(0, 3).map({0: "Not late", 1: "1 month", 2: "2 months", 3: "3 months or more"}); g = d.groupby(k).defaulted.agg(customers="size", defaulted=lambda s: (s == "true").sum()).rename_axis("months_late").reset_index(); g["percent_defaulted"] = (100 * g.defaulted / g.customers).round(1); g = g.set_index("months_late").loc[["Not late", "1 month", "2 months", "3 months or more"]].reset_index(); save(g, "data/default-by-delay.csv"); print(g)
