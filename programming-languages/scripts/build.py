"""Programming languages since 1948, from the Programming Language Database (PLDB). Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://pldb.io/pldb.csv"), low_memory=False); t = d.tags.fillna("").str.split().str[0]; d = d[(t == "pl") & (d.appeared <= 2026)].copy(); print(len(d), d.name.duplicated().sum(), d.id.duplicated().sum())
o = d[["id", "name", "appeared", "creators", "country", "isOpenSource", "website", "wikipedia", "githubLanguage_repos", "rank"]].copy(); o.columns = ["pldb_id", "name", "appeared", "creators", "country", "open_source", "website", "wikipedia", "github_repos", "pldb_rank"]; o["github_repos"] = o.github_repos.astype("Int64"); o["open_source"] = o.open_source.astype(str).str.lower().where(o.open_source.notna()); o["creators"] = o.creators.str.replace(" and ", "; "); o["country"] = o.country.replace({"Unknown": None, "The Netherlands": "Netherlands", "USA": "United States"}); o.loc[o.name.isin(["C++", "C#", "Q#"]), "github_repos"] = None  # the source lost the sign and gives the count of C or Q
print(o.open_source.value_counts(dropna=False), o.isna().mean().round(2)); save(o.sort_values(["appeared", "name"]), "data/languages.csv")
y = o.groupby("appeared").size().reindex(range(int(o.appeared.min()), 2027), fill_value=0).rename("languages").rename_axis("year").reset_index(); save(y, "data/languages-by-year.csv"); b = y[y.year.between(1950, 2024)].copy(); b["from_year"] = b.year // 5 * 5; b = b.groupby("from_year").languages.sum().reset_index(); b["years"] = b.from_year.astype(str) + " to " + (b.from_year + 4).astype(str); save(b[["years", "languages"]], "data/languages-by-five-years.csv"); print(b); print(o[o.appeared < 1955]); print(o.sort_values("pldb_rank").head(20).to_string()); print(o.country.value_counts().head(8), o.country.notna().sum())
