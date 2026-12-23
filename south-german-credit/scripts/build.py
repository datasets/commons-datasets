"""South German Credit: 1,000 bank loans of 1973 to 1975 and whether they were repaid. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile, re
z = zipfile.ZipFile(src("https://archive.ics.uci.edu/static/public/573/south+german+credit+update.zip")); d = pd.read_csv(z.open("SouthGermanCredit.asc"), sep=" "); T = z.read("codetable.txt").decode("latin1"); M = {}
for k, n, body in re.findall(r"`(\w+) = (\w+)`(.*?)(?=\$`|\Z)", T, re.S): M[k] = (n, {int(a): re.sub(r"\s+", " ", b).strip() for a, b in re.findall(r"^ *(\d+) : (.*)$", body, re.M)})
o = d.rename(columns={k: v[0] for k, v in M.items()}).copy()
for k, (n, c) in M.items():
    if c: o[n] = o[n].map(c); assert o[n].notna().all(), n
o = o.rename(columns={"status": "checking_account", "duration": "months", "amount": "amount_dm", "credit_risk": "result"}); print(o.columns.tolist()); save(o, "data/loans.csv"); print(o.head(3).T)
N = {"no checking account": "No checking account", "... < 0 DM": "In the red", "0<= ... < 200 DM": "Under 200 marks", "... >= 200 DM / salary for at least 1 year": "200 marks or more, or salary paid in"}; g = o.groupby("checking_account").result.agg(loans="size", bad=lambda s: (s == "bad").sum()).reset_index(); print(g); g["checking_account"] = g.checking_account.map(N); assert g.checking_account.notna().all(); g["percent_bad"] = (100 * g.bad / g.loans).round(1); save(g.sort_values("percent_bad", ascending=False), "data/bad-by-account.csv"); print(g)
