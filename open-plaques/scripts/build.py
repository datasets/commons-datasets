"""Open Plaques: every plaque with its place, year and main subject, and the share for women in Britain. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
p = pd.read_csv(src("https://openplaques.s3.eu-west-2.amazonaws.com/open-plaques-all-2026-11-15.csv"), low_memory=False); p["year"] = pd.to_numeric(p.erected.astype(str).str[:4], errors="coerce").astype("Int64"); p["stone"] = p.organisations.str.contains("Demnig", na=False)
o = p.rename(columns={"area": "town", "lead_subject_name": "subject", "lead_subject_sex": "sex", "lead_subject_primary_role": "role"}).sort_values("id"); o["title"] = o.title.str.replace(r"\s+", " ", regex=True).str.strip()
for k in ("latitude", "longitude"): o[k] = o[k].round(4)
o["sex"] = o.sex.where(o.sex.isin(["male", "female"]) & p.lead_subject_type.isin(["man", "woman"])); o["year"] = o.year.mask(o.year < 1500); z = (o.latitude == 0) & (o.longitude == 0); o.loc[z, ["latitude", "longitude"]] = None; o["stumbling_stone"] = o.stone.map({True: "true", False: "false"}); save(o[["id", "title", "country", "town", "latitude", "longitude", "year", "colour", "subject", "sex", "role", "stumbling_stone"]], "data/plaques.csv")
q = o[~o.stone & o.sex.notna()]; u = q[(q.country == "United Kingdom") & q.year.between(1900, 2026)].copy(); u["decade"] = (u.year // 10 * 10).astype(int); a = u.assign(w=u.sex == "female").groupby("decade").agg(plaques=("w", "size"), women=("w", "sum")).reset_index(); a["percent_women"] = (100 * a.women / a.plaques).round(1); a["decade_name"] = a.decade.astype(str) + "s"; save(a, "data/women-by-decade-uk.csv")
print(p.lead_subject_type.value_counts().head(8)); print(a, len(o), o.country.nunique(), o.isna().mean().round(2).to_dict()); b = q[q.country == "United Kingdom"]; print(len(b), (b.sex == "female").mean(), b.year.isna().mean()); print(o.year.min(), o.year.max(), (o.country == "United Kingdom").sum(), (o.country == "United States").sum(), o.stone.sum()); print(b[b.year.isna()].sex.eq("female").mean())
