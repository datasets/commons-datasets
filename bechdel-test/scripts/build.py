"""Bechdel test: 1,794 films from 1970 to 2013 and whether two women talk about something other than a man. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import html
d = pd.read_csv(src("https://raw.githubusercontent.com/fivethirtyeight/data/master/bechdel/movies.csv")); T = {"ok": "Passes", "dubious": "Doubtful", "men": "They only talk about men", "notalk": "They never talk to each other", "nowomen": "Fewer than two named women"}
d["result"] = d.clean_test.map(T); d["passes"] = d.binary.map({"PASS": "true", "FAIL": "false"}); d["title"] = d.title.map(lambda s: html.unescape(html.unescape(s))); N = ["budget", "domgross", "intgross", "budget_2013$", "domgross_2013$", "intgross_2013$"]; d[N] = d[N].apply(pd.to_numeric, errors="coerce").astype("Int64")
save(d[["year", "imdb", "title", "result", "passes"] + N].rename(columns={"imdb": "imdb_id", "budget": "budget_usd", "domgross": "us_takings_usd", "intgross": "world_takings_usd", "budget_2013$": "budget_2013_usd", "domgross_2013$": "us_takings_2013_usd", "intgross_2013$": "world_takings_2013_usd"}), "data/films.csv")
P = [(1970, 1979), (1980, 1984), (1985, 1989), (1990, 1994), (1995, 1999), (2000, 2004), (2005, 2009), (2010, 2013)]; r = [(f"{a} to {str(b)}", len(x), int((x.binary == "PASS").sum()), round(100 * (x.binary == "PASS").mean())) for a, b in P for x in [d[d.year.between(a, b)]]]; save(pd.DataFrame(r, columns=["years", "films", "pass", "percent_pass"]), "data/pass-by-period.csv"); print(r)
c = d.groupby("result").size().rename("films").reset_index(); c["percent"] = (100 * c.films / len(d)).round(1); save(c.sort_values("films", ascending=False), "data/results.csv"); print(c); print(d[N].isna().sum(), d.imdb.duplicated().sum(), (d[N] == 0).sum()); m = d.groupby("binary")[["budget_2013$", "domgross_2013$", "intgross_2013$"]].median(); print(m); print(pd.crosstab(d.clean_test, d.binary)); print(d[d.imdb.duplicated(keep=False)][["year", "imdb", "title"]])
