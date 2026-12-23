"""World Cup matches, goals and tournaments from the Fjelstul World Cup Database, trimmed. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
B = "https://raw.githubusercontent.com/jfjelstul/worldcup/master/data-csv/"; t, m, g = (pd.read_csv(src(B + n + ".csv", i), keep_default_na=False) for i, n in enumerate(("tournaments", "matches", "goals"), 1))
m["cup"] = m.tournament_name.str.contains("Women").map({True: "Women", False: "Men"}); m["year"] = m.tournament_name.str[:4].astype(int); T = {0: "false", 1: "true"}
x = m.rename(columns={"match_date": "date", "stage_name": "stage", "stadium_name": "stadium", "city_name": "city", "country_name": "host", "home_team_name": "team_1", "away_team_name": "team_2", "home_team_score": "goals_1", "away_team_score": "goals_2", "score_penalties": "shootout_score"}); x["extra_time"] = x.extra_time.map(T); x["shootout_score"] = x.shootout_score.where(x.penalty_shootout == 1, "").str.replace("–", "-")
x["stage"] = x.stage.replace({"quarter-final": "quarter-finals", "semi-final": "semi-finals"})
save(x[["match_id", "cup", "year", "date", "stage", "team_1", "team_2", "goals_1", "goals_2", "extra_time", "shootout_score", "stadium", "city", "host"]], "data/matches.csv")
g["player_id"] = g.player_id; g["player"] = (g.given_name.replace("not applicable", "") + " " + g.family_name).str.strip(); g["own_goal"] = g.own_goal.map(T); g["penalty"] = g.penalty.map(T)
g = g.rename(columns={"match_date": "date", "team_name": "team", "player_team_name": "player_team", "minute_regulation": "minute", "minute_stoppage": "added_minutes"}).merge(m[["match_id", "cup", "year"]], on="match_id"); save(g[["goal_id", "match_id", "cup", "year", "date", "team", "player", "player_id", "player_team", "minute", "added_minutes", "own_goal", "penalty"]], "data/goals.csv")
k = x.assign(goals=x.goals_1 + x.goals_2).groupby(["cup", "year"]).agg(matches=("match_id", "size"), goals=("goals", "sum")).reset_index(); k["goals_per_match"] = (k.goals / k.matches).round(2)
t["cup"] = t.tournament_name.str.contains("Women").map({True: "Women", False: "Men"}); k = k.merge(t[["cup", "year", "host_country", "winner", "count_teams"]].rename(columns={"host_country": "host", "count_teams": "teams"}), on=["cup", "year"]); save(k, "data/tournaments.csv")
print(len(x), len(g), len(k)); print(k.to_string()); print(k.groupby("cup").goals.sum(), len(g)); s = g[(g.cup == "Men") & (g.own_goal == "false")].groupby("player").size().nlargest(5); print(s); s = g[(g.cup == "Women") & (g.own_goal == "false")].groupby("player").size().nlargest(5); print(s)
