"""What American graduates earn by college major, 2010 to 2012. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/fivethirtyeight/data/master/college-majors/recent-grads.csv")); C = {"Major_code": "major_code", "Major": "major", "Major_category": "group", "Total": "graduates", "Sample_size": "people_asked", "Men": "men", "Women": "women", "Employed": "employed", "Full_time_year_round": "full_time_all_year", "Unemployed": "unemployed", "Median": "median_pay_usd", "P25th": "pay_25th_usd", "P75th": "pay_75th_usd", "College_jobs": "jobs_that_need_a_degree", "Non_college_jobs": "jobs_that_do_not", "Low_wage_jobs": "low_wage_jobs"}
print(d[d.Total.isna()]); o = d[list(C)].rename(columns=C); o["major"] = o.major.str.capitalize(); o["percent_women"] = (100 * d.ShareWomen).round(1); o["percent_unemployed"] = (100 * d.Unemployment_rate).round(1)
for c in ("graduates", "men", "women"): o[c] = o[c].astype("Int64")
save(o.sort_values("median_pay_usd", ascending=False), "data/majors.csv"); x = o[o.graduates.notna()]; g = x.groupby("group").apply(lambda s: pd.Series(dict(majors=len(s), graduates=int(s.graduates.sum()), average_pay_usd=round((s.median_pay_usd * s.graduates).sum() / s.graduates.sum(), -2), percent_women=round(100 * s.women.sum() / s.graduates.sum(), 1))), include_groups=False).reset_index(); g[["majors", "graduates", "average_pay_usd"]] = g[["majors", "graduates", "average_pay_usd"]].astype(int); g = g.sort_values("average_pay_usd", ascending=False); save(g, "data/pay-by-group.csv"); print(g); print(o.head(10).to_string()); print(x[x.graduates > 100000][["major", "graduates", "median_pay_usd", "percent_unemployed", "percent_women"]].to_string())
