"""Languages, features and values with their names, and languages by word order, from WALS Online. Needs pandas. Run from the entry folder."""
import io, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
BASE = "https://raw.githubusercontent.com/cldf-datasets/wals/v2020.6/cldf/"
rd = lambda f: pd.read_csv(fetch(BASE + f), dtype=str, keep_default_na=False)
L, C, P, V = (rd(f + ".csv") for f in ("languages", "codes", "parameters", "values"))
V = V.merge(C[["ID", "Name"]].rename(columns={"ID": "Code_ID", "Name": "value_name"}), on="Code_ID", how="left")
L = L[L.ID.isin(V.Language_ID)]
save(L[["ID", "Name", "Family", "Genus", "Macroarea", "Latitude", "Longitude", "ISO639P3code", "Glottocode"]].set_axis(["language_id", "language", "family", "genus", "macroarea", "latitude", "longitude", "iso_639_3", "glottocode"], axis=1), "data/languages.csv")
n = V.groupby("Parameter_ID").Language_ID.nunique()
save(P.assign(languages=P.ID.map(n))[["ID", "Name", "languages"]].set_axis(["feature_id", "feature", "languages"], axis=1), "data/features.csv")
save(V[["Language_ID", "Parameter_ID", "Value", "value_name"]].set_axis(["language_id", "feature_id", "value", "value_name"], axis=1), "data/values.csv")
W = {"SOV": ("Subject, object, verb", "Dogs bones eat"), "SVO": ("Subject, verb, object", "Dogs eat bones"), "No dominant order": ("No main order", ""), "VSO": ("Verb, subject, object", "Eat dogs bones"), "VOS": ("Verb, object, subject", "Eat bones dogs"), "OVS": ("Object, verb, subject", "Bones eat dogs"), "OSV": ("Object, subject, verb", "Bones dogs eat")}
w = V[V.Parameter_ID == "81A"].value_name.value_counts()
save(pd.DataFrame([[W[k][0], k, W[k][1], v, round(100 * v / w.sum(), 1)] for k, v in w.items()], columns=["word_order", "short_name", "example", "languages", "percent"]), "data/word-order.csv")
print(len(L), len(P), len(V), w.to_dict(), V.value_name.isna().sum(), L.Family.nunique())
