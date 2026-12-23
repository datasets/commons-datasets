"""Athletes by Games, by sport and by country team, counted from the 271,000-row athlete table. No names are kept. Needs pandas. Run from the entry folder."""
import csv, io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2021/2021-07-27/olympics.csv"), low_memory=False)
def count(keys):
    g = d.drop_duplicates(["id"] + keys).groupby(keys).sex.value_counts().unstack(fill_value=0).reindex(columns=["F", "M"], fill_value=0).rename(columns=dict(F="women", M="men")).reset_index()
    g["athletes"] = g.women + g.men; g["percent_women"] = (100 * g.women / g.athletes).round(1); g.columns.name = None; return g
a = count(["year", "season"]); save(a, "data/athletes-by-games.csv")
s = count(["year", "season", "sport"]); save(s, "data/athletes-by-sport.csv")
c = count(["year", "season", "noc"])
m = d[d.medal.notna()].drop_duplicates(["year", "season", "noc", "event", "medal"]).groupby(["year", "season", "noc"]).medal.value_counts().unstack(fill_value=0).rename(columns=str.lower).reset_index()
save(c.merge(m[["year", "season", "noc", "gold", "silver", "bronze"]], how="left").fillna(0).astype({k: int for k in ("gold", "silver", "bronze")}), "data/athletes-and-medals-by-team.csv")
print(len(d), d.id.nunique(), a[a.season == "Summer"][["year", "women", "men", "percent_women"]].to_string()); print(s[(s.year == 2016)].sort_values("percent_women").head(5))
