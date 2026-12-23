"""Counts of societies by answer from the Ethnographic Atlas, D-PLACE release 3.3. Our own counts only: the atlas itself is under a non-commercial licence, so it is not copied. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
B = "https://raw.githubusercontent.com/D-PLACE/dplace-dataset-ea/v3.3/cldf/"; rd = lambda n, i: pd.read_csv(src(B + n + ".csv", i), dtype=str, keep_default_na=False)
d, v, c = rd("data", 1), rd("variables", 2), rd("codes", 3)
a = d[d.Code_ID != ""].merge(c[["ID", "Name", "ord"]].rename(columns={"ID": "Code_ID", "Name": "answer"}), on="Code_ID").merge(v[["ID", "Name", "category"]].rename(columns={"ID": "Var_ID", "Name": "question"}), on="Var_ID"); a = a[a.Var_ID != "EA202"]; a["o"] = a.ord.astype(float)
k = a.groupby(["Var_ID", "category", "question", "o", "answer"]).size().rename("societies").reset_index().rename(columns={"Var_ID": "question_id"}); save(k[["question_id", "category", "question", "answer", "societies"]], "data/societies-by-answer.csv")
G = {"Limited polygyny": "Some men have several wives", "Monogamous": "One husband and one wife", "Polyandrous": "Some women have several husbands", "Missing data": "Not known"}
m = k[k.question_id == "EA009"]; m = m.assign(marriage=m.answer.map(lambda x: G.get(x, "Many men have several wives"))).groupby("marriage").societies.sum().sort_values(ascending=False).reset_index(); m["percent"] = (100 * m.societies / m.societies.sum()).round(1); save(m, "data/societies-by-marriage.csv")
print(len(k), k.question_id.nunique(), k.groupby("question_id").societies.sum().value_counts().to_dict(), k.duplicated(["question_id", "answer"]).sum()); print(m.to_string()); print(k[k.question_id.isin(["EA042", "EA034"])].to_string())
