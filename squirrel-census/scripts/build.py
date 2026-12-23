"""Squirrels seen in Central Park in October 2018. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://data.cityofnewyork.us/resource/vfnx-vebw.csv?$limit=5000"), dtype=str).rename(columns={"x": "longitude", "y": "latitude", "unique_squirrel_id": "sighting_id", "primary_fur_color": "fur", "shift": "time_of_day", "highlight_fur_color": "fur_highlights", "approaches": "came_closer", "indifferent": "took_no_notice", "runs_from": "ran_away", "location": "where", "above_ground_sighter": "feet_above_ground", "other_activities": "notes"})
d["date"] = pd.to_datetime(d.date, format="%m%d%Y").dt.strftime("%Y-%m-%d"); d["fur"] = d.fur.str.lower(); d["age"] = d.age.replace("?", None).str.lower(); d["time_of_day"] = d.time_of_day.map({"AM": "morning", "PM": "afternoon"}); d["where"] = d["where"].map({"Ground Plane": "ground", "Above Ground": "above ground"}); d["feet_above_ground"] = d.feet_above_ground.where(d.feet_above_ground.str.isdigit().fillna(False))
for c in ("longitude", "latitude"): d[c] = d[c].astype(float).round(6)
C = ["running", "chasing", "climbing", "eating", "foraging", "came_closer", "took_no_notice", "ran_away"]
save(d[["sighting_id", "date", "time_of_day", "longitude", "latitude", "age", "fur", "fur_highlights", "where", "feet_above_ground"] + C + ["notes"]], "data/sightings.csv")
n = len(d); k = pd.DataFrame([dict(what=c.replace("_", " "), sightings=int((d[c] == "true").sum())) for c in C]).sort_values("sightings", ascending=False); k["percent"] = (100 * k.sightings / n).round().astype(int); save(k, "data/behaviour.csv")
print(n, d.fur.value_counts(dropna=False).to_dict(), d.sighting_id.duplicated().sum(), d.date.min(), d.date.max(), d.date.nunique()); print(k); print(d.feet_above_ground.dropna().head().tolist(), d[["longitude", "latitude"]].describe()); print(d.notes.dropna().sample(5, random_state=1).tolist())
