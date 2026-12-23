"""Titanic passengers with codes put into words, and the share who lived by class and sex. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
t = pd.read_csv(src("https://hbiostat.org/data/repo/titanic3.csv")).rename(columns={"pclass": "class", "sibsp": "siblings_and_spouses_aboard", "parch": "parents_and_children_aboard", "embarked": "boarded_at", "boat": "lifeboat", "body": "body_number", "home.dest": "home_or_destination", "fare": "fare_pounds"})
t["survived"] = t.survived.map({1: "true", 0: "false"}); t["boarded_at"] = t.boarded_at.map({"S": "Southampton", "C": "Cherbourg", "Q": "Queenstown"}); t["body_number"] = t.body_number.astype("Int64")
save(t[["name", "class", "survived", "sex", "age", "siblings_and_spouses_aboard", "parents_and_children_aboard", "ticket", "fare_pounds", "cabin", "boarded_at", "lifeboat", "body_number", "home_or_destination"]], "data/passengers.csv")
t["l"] = t.survived.eq("true"); t["group"] = t.sex.map({"female": "Women and girls", "male": "Men and boys"}) + ", " + t["class"].map({1: "first", 2: "second", 3: "third"}) + " class"
g = t.groupby("group").agg(passengers=("l", "size"), lived=("l", "sum")).reset_index(); g["percent_lived"] = (100 * g.lived / g.passengers).round().astype(int); save(g.sort_values("percent_lived", ascending=False), "data/survival-by-class-and-sex.csv")
print(len(t), t.l.sum(), t.l.mean()); print(g.to_string()); c = t[t.age < 13]; print(len(c), c.groupby("class").l.agg(["mean", "size"])); print(t.isna().sum().to_dict(), t.duplicated("name").sum(), t[t.duplicated("name", keep=False)][["name", "age", "ticket"]])
