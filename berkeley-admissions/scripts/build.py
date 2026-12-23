"""Berkeley admissions of 1973 by department and sex. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
u = pd.read_csv(src("https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/UCBAdmissions.csv")); t = u.pivot_table(index=["Dept", "Gender"], columns="Admit", values="Freq", aggfunc="sum").reset_index(); t["applied"] = t.Admitted + t.Rejected; t["percent_admitted"] = (100 * t.Admitted / t.applied).round(1); t["sex"] = t.Gender.map({"Male": "men", "Female": "women"}); t = t.rename(columns={"Dept": "department", "Admitted": "admitted", "Rejected": "rejected"}); save(t[["department", "sex", "applied", "admitted", "rejected", "percent_admitted"]].sort_values(["department", "sex"]), "data/admissions.csv"); print(t); g = t.groupby("sex")[["applied", "admitted"]].sum(); print(g, g.admitted / g.applied); print(t.pivot(index="department", columns="sex", values="applied"))
