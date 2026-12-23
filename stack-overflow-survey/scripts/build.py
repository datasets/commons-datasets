"""Languages and AI tools that programmers use, from the Stack Overflow Developer Survey, 2018 to 2026. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
U = "https://github.com/StackExchange/Survey/raw/refs/heads/main/packages/archive/"; L = []; A = []; N = []
for i, y in enumerate(range(2018, 2027)):
    b = src(U + (f"{y}/results.csv" if y < 2026 else "2026/survey_results_public.csv"), i + 1).read(); c = pd.read_csv(io.BytesIO(b), nrows=1).columns; q = [x for x in ("LanguageWorkedWith", "LanguageHaveWorkedWith", "LanguagesHaveWorkedWith") if x in c][0]
    d = pd.read_csv(io.BytesIO(b), usecols=[q] + [x for x in ("AISelect",) if x in c], low_memory=False); n = int(d[q].notna().sum()); s = d[q].dropna().str.split(";").explode().str.strip().replace({"Bash/Shell (all shells)": "Bash/Shell", "Bash/Shell/PowerShell": "Bash/Shell or PowerShell", "Other(s):": "Other"}).value_counts()
    L.append(pd.DataFrame(dict(year=y, language=s.index, people=s.values, percent=(100 * s.values / n).round(1)))); a = None
    if "AISelect" in c:
        x = d.AISelect.dropna(); u = x.str.startswith("Yes") if y < 2026 else x.map(lambda v: any(k.strip() != "I don\u2019t use AI tools" for k in v.split(";"))); A.append(dict(year=y, people_asked=len(x), use_ai=int(u.sum()), percent=round(100 * u.mean(), 1))); print(y, x.value_counts().head(4).to_dict())
    N.append(dict(year=y, people=len(d), answered_on_languages=n))
l = pd.concat(L); l["year_start"] = l.year.astype(str) + "-01-01"; save(l, "data/languages.csv"); a = pd.DataFrame(A); save(a, "data/ai-use.csv"); save(pd.DataFrame(N), "data/people.csv"); print(a); print(pd.DataFrame(N)); print(l[l.language.isin(["Python", "TypeScript", "JavaScript", "Java", "PHP", "Rust"])].pivot(index="year", columns="language", values="percent")); print(l.groupby("year").language.nunique())
