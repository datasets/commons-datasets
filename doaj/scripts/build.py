"""One row per journal in the Directory of Open Access Journals, and journals by country, from its 26 MB CSV. Needs pandas. Run from the entry folder."""
import csv, io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://doaj.org/csv"), dtype=str, keep_default_na=False)
K = {"Journal title": "title", "Journal ISSN (print version)": "issn_print", "Journal EISSN (online version)": "issn_online", "Publisher": "publisher", "Country of publisher": "country", "Languages in which the journal accepts manuscripts": "languages",
     "Journal license": "licence", "When did the journal start to publish all content using an open license?": "open_since", "Author holds copyright without restrictions": "authors_keep_copyright", "APC": "charges_fee", "APC amount": "fee", "Review process": "review", "LCC Codes": "subject_codes", "Number of Article Records": "articles_in_doaj", "Added on Date": "added"}
j = d[list(K)].rename(columns=K); j["added"] = j.added.str[:10]
for c in ("authors_keep_copyright", "charges_fee"): j[c] = j[c].str.lower().map({"yes": "true", "no": "false"})
save(j.sort_values("title"), "data/journals.csv")
S = {"Iran, Islamic Republic of": "Iran", "Russian Federation": "Russia", "Korea, Republic of": "South Korea", "Taiwan, Province of China": "Taiwan", "Moldova, Republic of": "Moldova", "Venezuela, Bolivarian Republic of": "Venezuela", "Bolivia, Plurinational State of": "Bolivia", "Tanzania, United Republic of": "Tanzania", "Palestine, State of": "Palestine", "Congo, The Democratic Republic of the": "DR Congo", "Viet Nam": "Vietnam", "Syrian Arab Republic": "Syria", "Lao People's Democratic Republic": "Laos"}
g = j.assign(country=j.country.replace(S)).groupby("country").agg(journals=("title", "size"), without_fee=("charges_fee", lambda s: int((s == "false").sum()))).reset_index()
g["percent_without_fee"] = (100 * g.without_fee / g.journals).round(1)
save(g.sort_values(["journals", "country"], ascending=[False, True]), "data/journals-by-country.csv")
print(len(j), len(g), g.without_fee.sum() / len(j)); print(g.nlargest(16, "journals")); print([c for c in g.country if "," in c])
