"""Every Oscar nomination since the first awards, from David V. Lu's oscar_data. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/DLu/oscar_data/main/oscars.csv"), sep="\t", dtype=str); d["won"] = d.Winner.eq("True"); j = lambda s: s.str.replace("|", "; ", regex=False)
o = pd.DataFrame(dict(ceremony=d.Ceremony.astype(int), film_year=d.Year, group=d.Class, award=d.CanonicalCategory, award_name_then=d.Category, film=j(d.Film), film_imdb_id=j(d.FilmId), nominee=d.Name, people=j(d.Nominees), people_imdb_id=j(d.NomineeIds), won=d.won.map({True: "true", False: "false"}), detail=j(d.Detail), note=d.Note)); save(o, "data/nominations.csv")
e = d[~d.Class.isin(["Special", "SciTech"])].dropna(subset=["Film"]).copy(); e["f"] = e.Film.str.split("|"); e["i"] = e.FilmId.str.split("|"); print("odd", e[e.f.str.len() != e.i.str.len()][["Year", "Category", "Film", "FilmId", "Winner"]].to_string()); e = e[e.f.str.len() == e.i.str.len()].reset_index(drop=True); e["row"] = e.index; e = e.explode(["f", "i"]).drop_duplicates(["i", "row"]); g = e.groupby("i").agg(film=("f", "first"), film_year=("Year", "first"), nominations=("won", "size"), wins=("won", "sum")).reset_index().rename(columns={"i": "film_imdb_id"}); g = g[["film", "film_year", "nominations", "wins", "film_imdb_id"]].sort_values(["wins", "nominations", "film"], ascending=[False, False, True]); save(g, "data/films.csv")
print("unofficial", o.note.fillna("").str.contains("NOT AN OFFICIAL").sum()); print(len(o), o.ceremony.max(), o.film_year.iloc[-1], len(g), o.isna().mean().round(2).to_dict()); print(g.head(16)); print(g.sort_values("nominations", ascending=False).head(6)); print(g[g.wins == 0].sort_values("nominations", ascending=False).head(5)); print(e[e.i.isin(["tt0055614", "tt0120338"])][["i", "Category", "won"]].to_string())
