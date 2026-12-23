"""Bank marketing: 45,211 sales approaches by phone from a Portuguese bank, and whether the client opened a deposit. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(src("https://archive.ics.uci.edu/static/public/222/bank+marketing.zip")).read("bank.zip"))); d = pd.read_csv(io.BytesIO(z.read("bank-full.csv")), sep=";", na_values=["unknown"]); d["never"] = d.pdays == -1
d["pdays"] = d.pdays.mask(d.pdays == -1).astype("Int64"); d.columns = ["age", "job", "marital_status", "education", "in_default", "balance_euros", "home_loan", "personal_loan", "contact", "day", "month", "call_seconds", "calls_this_campaign", "days_since_last_campaign", "calls_before", "last_campaign_result", "said_yes", "never"]
for c in ("in_default", "home_loan", "personal_loan", "said_yes"): d[c] = d[c].map({"yes": "true", "no": "false"})
N = {"success": "Said yes last time", "failure": "Said no last time", "other": "Other result last time"}; d["g"] = d.last_campaign_result.map(N).where(~d.never, "Not called before"); print(d.g.isna().sum()); a = d.assign(y=d.said_yes == "true").groupby("g").y.agg(clients="size", said_yes="sum").reset_index().rename(columns={"g": "last_time"}); a["percent_yes"] = (100 * a.said_yes / a.clients).round(1); save(a.sort_values("percent_yes", ascending=False), "data/yes-by-last-result.csv"); save(d.drop(columns=["never", "g"]), "data/calls.csv"); print(a, len(d), (d.said_yes == "true").mean(), d.isna().sum()); print(d.assign(y=d.said_yes == "true").groupby("job").y.mean().round(3).sort_values())
m = "jan feb mar apr may jun jul aug sep oct nov dec".split(); k = d.month.map(m.index); d["yr"] = 2008 + (k.diff() < 0).cumsum(); print(d.assign(y=d.said_yes == "true").groupby("yr").y.agg(["size", "mean"])); print(d[d.call_seconds >= 600].said_yes.eq("true").mean())
