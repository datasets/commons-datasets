"""Every NBA and ABA game from 1946 to 2015 with team ratings, from FiveThirtyEight. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://raw.githubusercontent.com/fivethirtyeight/data/master/nba-elo/nbaallelo.csv"), low_memory=False); h = d[(d.game_location == "H") | ((d.game_location == "N") & (d._iscopy == 0))]; print(len(h), d.game_id.nunique())
o = pd.DataFrame(dict(date=pd.to_datetime(h.date_game, format="%m/%d/%Y").dt.date, season=h.year_id, league=h.lg_id, playoffs=h.is_playoffs.map({1: "true", 0: "false"}), neutral_court=h.game_location.eq("N").map({True: "true", False: "false"}), home_team=h.fran_id, away_team=h.opp_fran, home_points=h.pts, away_points=h.opp_pts, home_rating_before=h.elo_i.round().astype(int), away_rating_before=h.opp_elo_i.round().astype(int), home_win_chance=(100 * h.forecast).round().astype(int), note=h.notes)); save(o, "data/games.csv")
n = o[(o.league == "NBA") & (o.playoffs == "false")]; g = n.groupby("season"); k = n[n.neutral_court == "false"]; s = pd.DataFrame(dict(games=g.size(), points_per_team=(g.home_points.sum() + g.away_points.sum()) / 2 / g.size(), percent_home_wins=100 * (k.home_points > k.away_points).groupby(k.season).mean())).round(1).reset_index(); save(s, "data/seasons.csv"); print(s.to_string()); print(o.date.min(), o.date.max(), o.league.value_counts(), o.playoffs.value_counts(), (o.home_points == o.away_points).sum())
m = d[(d.lg_id == "NBA")].groupby(["year_id", "fran_id"]).elo_n.agg(["max", "last"]).sort_values("max", ascending=False).head(6); print(m); print(o.assign(t=o.home_points + o.away_points).sort_values("t", ascending=False).head(3))
