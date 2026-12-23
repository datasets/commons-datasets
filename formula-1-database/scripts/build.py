"""Formula 1 results since 1950 from F1DB, cut to the main columns, and the share of cars that did not finish. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile, io
z = zipfile.ZipFile(src("https://github.com/f1db/f1db/releases/download/v2026.23.0/f1db-csv.zip")); rd = lambda n: pd.read_csv(io.BytesIO(z.read(f"f1db-{n}.csv")), low_memory=False)
r, g, d, c, gp = [rd(n) for n in ("races-race-results", "races", "drivers", "constructors", "grands-prix")]
r = r.merge(g[["id", "date", "grandPrixId"]], left_on="raceId", right_on="id"); r["grand_prix"] = r.grandPrixId.map(gp.set_index("id").name); r["driver"] = r.driverId.map(d.set_index("id").name); r["team"] = r.constructorId.map(c.set_index("id").name)
o = r.sort_values(["year", "round", "positionDisplayOrder"])[["year", "round", "date", "grand_prix", "positionText", "driver", "team", "gridPositionNumber", "laps", "time", "gap", "reasonRetired", "points"]]; o.columns = "year round date grand_prix position driver team grid laps time gap reason_out points".split()
for k in ("grid", "laps"): o[k] = o[k].astype("Int64")
save(o, "data/results.csv")
s = o[~o.position.isin(["DNQ", "DNPQ", "DNS", "WD", "EX", "DNP"])]; y = s.assign(out=s.position == "DNF").groupby("year").agg(races=("round", "nunique"), starts=("out", "size"), did_not_finish=("out", "sum")).reset_index(); y["percent_did_not_finish"] = (100 * y.did_not_finish / y.starts).round(1); save(y, "data/retirements-by-year.csv")
w = d[d.totalRaceWins > 0].sort_values(["totalRaceWins", "totalRaceStarts"], ascending=[False, True])[["name", "totalRaceStarts", "totalRaceWins", "totalPodiums", "totalPolePositions", "totalChampionshipWins"]]; w.columns = ["driver", "races", "wins", "podiums", "pole_positions", "titles"]; save(w, "data/race-winners.csv")
print(o.position.value_counts().to_dict()); print(o.isna().sum()); print(y.to_string()); y["d"] = y.year // 10 * 10; q = y.groupby("d")[["starts", "did_not_finish"]].sum(); print(q.did_not_finish / q.starts); print(len(w), w.head(5), len(o), len(g)); print(s[s.position == "DNF"].assign(d=s.year // 10 * 10).groupby("d").reason_out.agg(lambda x: x.value_counts().head(5).to_dict()).to_string())
