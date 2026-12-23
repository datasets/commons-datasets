"""Heart disease: 920 patients at five hospitals, the 14 usual columns with codes written out. Chest pain: the notes at UCI have the four codes back to front, so we turn them round (see the README). Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile, io
z = zipfile.ZipFile(src("https://archive.ics.uci.edu/static/public/45/heart+disease.zip")); C = "age sex chest_pain blood_pressure cholesterol high_blood_sugar ecg max_heart_rate pain_on_exercise st_depression st_slope vessels_seen thallium_scan narrowing".split(); L = []
for f, n in (("cleveland", "Cleveland Clinic"), ("hungarian", "Budapest"), ("switzerland", "Zurich and Basel"), ("va", "Long Beach")): x = pd.read_csv(io.BytesIO(z.read(f"processed.{f}.data")), names=C, na_values=["?", "-9", "-9.0"]); x.insert(0, "hospital", n); L.append(x)
w = z.read("hungarian.data").decode("latin1").split(); K = ["age", "sex", "chest_pain", "blood_pressure", "max_heart_rate"]; h = L[1]
G = {tuple(float(w[i + k]) for k in (2, 3, 8, 9, 31)): int(float(w[i + 57])) for i in range(0, len(w), 76)}; h["narrowing"] = [G[tuple(r)] for r in h[K].astype(float).fillna(-9).values]; assert (h.narrowing > 0).sum() == 106
d = pd.concat(L); d.insert(4, "chest_pain_code", d.chest_pain.astype(int)); tf = {1: "true", 0: "false"}; d["sex"] = d.sex.map({1: "male", 0: "female"}); d["chest_pain"] = d.chest_pain.map({4: "Typical angina", 3: "Atypical angina", 2: "Other chest pain", 1: "No chest pain"}); d["high_blood_sugar"] = d.high_blood_sugar.map(tf); d["pain_on_exercise"] = d.pain_on_exercise.map(tf)
d["ecg"] = d.ecg.map({0: "normal", 1: "ST-T wave change", 2: "thickened heart wall"}); d["st_slope"] = d.st_slope.map({1: "up", 2: "flat", 3: "down"}); d["thallium_scan"] = d.thallium_scan.map({3: "normal", 6: "fixed defect", 7: "reversible defect"})
for k in ("cholesterol", "blood_pressure"): d[k] = d[k].mask(d[k] == 0)
for k in ("age", "blood_pressure", "cholesterol", "max_heart_rate", "vessels_seen", "narrowing"): d[k] = d[k].astype(float).round().astype("Int64")
d["heart_disease"] = (d.narrowing > 0).map({True: "true", False: "false"}); save(d, "data/patients.csv")
a = d.assign(h=d.heart_disease == "true").groupby("chest_pain").h.agg(patients="size", with_heart_disease="sum").reset_index(); a["percent"] = (100 * a.with_heart_disease / a.patients).round().astype(int); a = a.sort_values("percent", ascending=False); save(a, "data/disease-by-chest-pain.csv"); print(a, len(d), d.isna().sum(), d.narrowing.value_counts()); print(d.assign(h=d.heart_disease == "true").groupby(["hospital", "chest_pain"]).h.agg(["mean", "size"]).round(2)); print(d.groupby("hospital").heart_disease.value_counts(), d.age.min(), d.age.max(), d.age.median())
