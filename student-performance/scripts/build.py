"""Student performance: pupils at two Portuguese schools, with answers to a questionnaire and grades. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import io, zipfile
def z(p, n):
    f = zipfile.ZipFile(p); return f.read(n)

p = src("https://archive.ics.uci.edu/static/public/320/student+performance.zip"); q = io.BytesIO(z(p, "student.zip")); rd = lambda n: pd.read_csv(io.BytesIO(z(q, n)), sep=";"); d = pd.concat([rd("student-por.csv").assign(subject="Portuguese"), rd("student-mat.csv").assign(subject="maths")])
N = dict(sex="sex", age="age", address="home_area", famsize="family_size", Pstatus="parents_together", Medu="mother_education", Fedu="father_education", Mjob="mother_job", Fjob="father_job", reason="why_this_school", guardian="guardian", traveltime="travel_time", studytime="study_time", failures="past_failures", schoolsup="school_support", famsup="family_support", paid="paid_classes", activities="activities", nursery="nursery", higher="wants_university", internet="internet_at_home", romantic="in_a_relationship", famrel="family_relations", freetime="free_time", goout="going_out", Dalc="weekday_drinking", Walc="weekend_drinking", health="health", absences="absences", G1="grade_1", G2="grade_2", G3="final_grade")
d = d.rename(columns=N); d["school"] = d.school.map({"GP": "Gabriel Pereira", "MS": "Mousinho da Silveira"}); d["sex"] = d.sex.map({"F": "female", "M": "male"}); d["home_area"] = d.home_area.map({"U": "town", "R": "country"}); d["family_size"] = d.family_size.map({"LE3": "up to 3", "GT3": "more than 3"}); d["parents_together"] = d.parents_together.map({"T": "true", "A": "false"})
for c in ("school_support", "family_support", "paid_classes", "activities", "nursery", "wants_university", "internet_at_home", "in_a_relationship"): d[c] = d[c].map({"yes": "true", "no": "false"})
for c in ("mother_job", "father_job"): d[c] = d[c].replace({"at_home": "at home", "services": "public services", "health": "health care"})
save(d[["subject", "school"] + list(N.values())], "data/pupils.csv")
a = d.groupby(["subject", "past_failures"]).final_grade.agg(pupils="size", average_final_grade="mean").round(1).reset_index(); save(a, "data/grade-by-past-failures.csv"); w = d[d.subject == "Portuguese"].groupby("weekend_drinking").final_grade.agg(pupils="size", average_final_grade="mean").round(1).reset_index(); w["how_much"] = ["1 (very low)", "2 (low)", "3 (middle)", "4 (high)", "5 (very high)"]; save(w[["how_much", "pupils", "average_final_grade"]], "data/grade-by-weekend-drinking.csv")
print(len(d), d.isna().sum().sum(), a, w); s = d[d.subject == "Portuguese"]; print(s.groupby("sex").apply(lambda g: g.groupby("weekend_drinking").final_grade.agg(["mean", "size"]).round(1))); print((d.final_grade == 0).groupby(d.subject).sum(), s.final_grade.mean(), s[["final_grade", "grade_1", "grade_2"]].corr().final_grade)
