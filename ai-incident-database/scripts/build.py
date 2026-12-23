"""Incidents by date and kind of risk, without names or descriptions, from the AI Incident Database snapshot of 21 December 2026 (170 MB tar.bz2). Needs pandas.
Run from the entry folder: python3 scripts/build.py [folder with the unpacked snapshot]"""
import ast, io, sys, tarfile, urllib.request
import pandas as pd
SRC = "https://pub-72b2b2fc36ec423189843747af98f80e.r2.dev/backup-20261221100610.tar.bz2"
def read(names):
    if len(sys.argv) > 1: return [pd.read_csv(f"{sys.argv[1]}/{n}") for n in names]
    t = tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen(urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=900).read()), mode="r:bz2")
    return [pd.read_csv(t.extractfile("mongodump_full_snapshot/" + n)) for n in names]
i, m = read(["incidents.csv", "classifications_MIT.csv"])
i["reports"] = i.reports.map(lambda s: len(ast.literal_eval(s)))
d = i[["incident_id", "date", "reports"]].merge(m[["Incident ID", "Risk Domain", "Risk Subdomain", "Entity", "Intent", "Timing"]].rename(columns={"Incident ID": "incident_id", "Risk Domain": "risk", "Risk Subdomain": "risk_detail", "Entity": "caused_by", "Intent": "intent", "Timing": "timing"}), how="left").sort_values("incident_id")
for c in ("risk", "risk_detail"): d[c] = d[c].str.replace(r"^[\d.]+\s*", "", regex=True)
d["url"] = "https://incidentdatabase.ai/cite/" + d.incident_id.astype(str); d.to_csv("data/incidents.csv", index=False, lineterminator="\n")
y = d.groupby(d.date.str[:4].astype(int)).agg(incidents=("incident_id", "size")).rename_axis("year").reindex(range(2012, 2027), fill_value=0).reset_index(); y.to_csv("data/incidents-by-year.csv", index=False, lineterminator="\n")
print(len(d), d.incident_id.is_unique, y.to_string()); print(d.risk.value_counts()); print(d.risk_detail.value_counts().head(6)); print(d.isna().sum().to_dict(), i.date.max())
