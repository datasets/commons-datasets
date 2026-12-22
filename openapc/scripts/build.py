"""What universities paid per open access article, by year and publisher, from OpenAPC (68 MB CSV). Needs pandas.
Run from the entry folder: python3 scripts/build.py [local copy of the CSV]"""
import io, sys, urllib.request
import pandas as pd
SRC = "https://raw.githubusercontent.com/OpenAPC/openapc-de/master/data/apc_de.csv"
d = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else io.BytesIO(urllib.request.urlopen(urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read()), low_memory=False)
d["kind"] = d.is_hybrid.map({False: "Open access journal", True: "Subscription journal"})
A = dict(articles=("euro", "size"), average_fee_eur=("euro", "mean"), median_fee_eur=("euro", "median"), total_paid_eur=("euro", "sum"))
y = d.groupby(["period", "kind"], as_index=False).agg(**A, institutions=("institution", "nunique")).rename(columns={"period": "year", "kind": "journal_type"})
y.to_csv("data/fees-by-year.csv", index=False, lineterminator="\n", float_format="%.0f")
p = d.groupby(["publisher", "kind"], as_index=False).agg(**A).rename(columns={"kind": "journal_type"}); p = p[p.articles >= 100].sort_values("articles", ascending=False)
p.to_csv("data/fees-by-publisher.csv", index=False, lineterminator="\n", float_format="%.0f")
print(len(d), d.institution.nunique(), d.euro.sum(), d.doi.nunique()); print(y.tail(16).to_string()); print(p.head(12).to_string())
