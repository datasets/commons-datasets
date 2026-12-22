"""Companies in the ICIJ Offshore Leaks Database by year, jurisdiction and leak: counts only, no names. Needs pandas.
Run from the entry folder: python3 scripts/build.py [local copy of the zip]"""
import io, sys, urllib.request, zipfile
import pandas as pd
SRC = "https://offshoreleaks-data.icij.org/offshoreleaks/csv/full-oldb.LATEST.zip"
z = zipfile.ZipFile(sys.argv[1] if len(sys.argv) > 1 else io.BytesIO(urllib.request.urlopen(urllib.request.Request(SRC, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read()))
d = pd.read_csv(z.open("nodes-entities.csv"), usecols=["node_id", "jurisdiction", "jurisdiction_description", "incorporation_date", "countries", "sourceID"], low_memory=False)
d["leak"] = d.sourceID.str.split(" - ").str[0]; d["source"] = d.sourceID.str.split(" - ").str[1].fillna("")
d["year"] = pd.to_datetime(d.incorporation_date, errors="coerce", format="%d-%b-%Y").dt.year
y = d[d.year.between(1970, 2017)].groupby(["year", "leak"]).size().unstack(fill_value=0)
y.columns = [c.lower().replace(" ", "_") for c in y.columns]; y.insert(0, "companies", y.sum(axis=1)); y.insert(1, "companies_thousands", (y.companies / 1000).round(1))
y.index = y.index.astype(int); y.reset_index().to_csv("data/companies-by-year.csv", index=False, lineterminator="\n")
SAME = {"Cayman": "Cayman Islands", "COOK ISLANDS": "Cook Islands", "COOKISLANDS": "Cook Islands", "Isle Of Man": "Isle of Man", "British Anguilla": "Anguilla", "State of Delaware": "Delaware", "USA (Delaware)": "Delaware", "USA (South Dakota)": "South Dakota",
        "BRITISH VIRGIN ISLANDS": "British Virgin Islands", "GUERNSEY": "Guernsey", "St. Lucia": "Saint Lucia",
        "United States Of America": "United States", "United States of America": "United States", 'Recorded in leaked files as "fund"': "Undetermined"}
j = d.assign(jurisdiction=d.jurisdiction_description.str.strip().replace(SAME).fillna("Not recorded")).groupby("jurisdiction").size().sort_values(ascending=False).rename("companies").reset_index()
j["percent_of_all"] = (100 * j.companies / len(d)).round(2); j.to_csv("data/companies-by-jurisdiction.csv", index=False, lineterminator="\n")
s = d.groupby(["leak", "source"]).size().rename("companies").reset_index(); s.to_csv("data/companies-by-leak.csv", index=False, lineterminator="\n")
print(len(d), d.year.notna().sum(), (d.year.notna() & ~d.year.between(1970, 2017)).sum()); print(y.loc[1995:2017].to_string()); print(j.head(12).to_string()); print(s.to_string())
