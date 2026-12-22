"""Entries by year and sex, and typical lifts by body weight, from the OpenPowerlifting bulk file (170 MB zip). Needs pandas.
Run from the entry folder: python3 scripts/build.py [local copy of the zip]"""
import io, sys, urllib.request, zipfile
import pandas as pd
SRC = "https://openpowerlifting.gitlab.io/opl-csv/files/openpowerlifting-latest.zip"
z = zipfile.ZipFile(sys.argv[1] if len(sys.argv) > 1 else io.BytesIO(urllib.request.urlopen(urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read()))
name = next(n for n in z.namelist() if n.endswith(".csv"))
d = pd.read_csv(z.open(name), usecols=["Name", "Sex", "Event", "Equipment", "BodyweightKg", "Best3SquatKg", "Best3BenchKg", "Best3DeadliftKg", "TotalKg", "Date", "Federation"], low_memory=False)
d["year"] = d.Date.str[:4].astype(int)
# US high-school leagues: the Texas boys' and girls' leagues joined the data in different years, which would swamp the trend
SCHOOL = ["FHSAA", "IHSPLA", "LHSPLA", "MHSAA", "MHSPLA", "THSPA", "THSWPA", "WHSPA", "WSHSPL"]
def by_year(x): return x.groupby("year").agg(entries=("Sex", "size"), women=("Sex", lambda s: int((s == "F").sum())))
a = by_year(d).join(by_year(d[~d.Federation.isin(SCHOOL)]), rsuffix="_adult").rename(columns={"entries_adult": "entries_outside_school_leagues", "women_adult": "women_outside_school_leagues"})
a["women_percent_outside_school_leagues"] = (100 * a.women_outside_school_leagues / a.entries_outside_school_leagues).round(1)
a.reset_index().to_csv("data/entries-by-year.csv", index=False, lineterminator="\n")
r = d[(d.Event == "SBD") & (d.Equipment == "Raw") & d.Sex.isin(["M", "F"]) & (d.TotalKg > 0) & d.BodyweightKg.between(40, 160) & ~d.Federation.isin(SCHOOL)].copy()
r = r[(r[["Best3SquatKg", "Best3BenchKg", "Best3DeadliftKg"]] > 0).all(axis=1)]
r["band"] = (r.BodyweightKg // 10 * 10).astype(int)
r = r.sort_values("TotalKg").drop_duplicates(["Name", "Sex", "band"], keep="last")  # each lifter's best meet in each band
t = r.groupby(["Sex", "band"]).agg(lifters=("Name", "size"), median_squat_kg=("Best3SquatKg", "median"), median_bench_kg=("Best3BenchKg", "median"), median_deadlift_kg=("Best3DeadliftKg", "median"), median_total_kg=("TotalKg", "median"), top_10_percent_total_kg=("TotalKg", lambda s: s.quantile(.9))).reset_index()
t = t[t.lifters >= 200]; t["Sex"] = t.Sex.map({"F": "Women", "M": "Men"})
t = t.rename(columns={"Sex": "sex", "band": "body_weight_from_kg"}); t.iloc[:, 3:] = t.iloc[:, 3:].round(1)
t.to_csv("data/typical-lifts-by-body-weight.csv", index=False, lineterminator="\n")
print(name, len(d), d.Name.nunique(), d.Federation.nunique(), d.Date.min(), d.Date.max()); print(a.tail(18).to_string()); print(t.to_string())
