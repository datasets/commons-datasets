"""Every organisation that publishes to IATI, with the number and size of its files, and publishers by country. Needs pandas. Run from the entry folder."""
import io, json, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
c = pd.read_csv(fetch("https://raw.githubusercontent.com/datasets/country-codes/main/data/country-codes.csv"), keep_default_na=False)
NAME = dict(zip(c["ISO3166-1-Alpha-2"], c["CLDR display name"])) | {"XK": "Kosovo", "": "Not given", "AN": "Netherlands Antilles"}
o = pd.DataFrame(json.load(src("https://bulk-data.iatistandard.org/reporting-orgs"))["reporting_orgs"])
x = pd.DataFrame([dict(short_name=a["reporting_org_short_name"], bytes=(a["last_known_good_dataset"] or {}).get("content_length")) for a in json.load(src("https://bulk-data.iatistandard.org/datasets-full", 2))["datasets"]])
T = {"10": "Government", "11": "Local government", "15": "Other public body", "21": "International charity or NGO", "22": "National charity or NGO", "23": "Regional charity or NGO", "24": "Partner country charity or NGO", "30": "Public-private partnership", "40": "Multilateral body", "60": "Foundation", "70": "Private sector", "71": "Private sector in provider country", "72": "Private sector in recipient country", "73": "Private sector in third country", "80": "Academic, training or research", "90": "Other"}
o["kind"] = o.organisation_type.map(T).fillna("Not given"); o["country"] = o.hq_country.fillna("").map(NAME); print(o[o.country.isna()].hq_country.unique()); o["first_published"] = o.first_publication_date.str[:10]
o = o.merge(x.groupby("short_name").bytes.agg(files="size", megabytes=lambda b: b.sum(min_count=1)).reset_index(), on="short_name", how="left"); o["files"] = o.files.fillna(0).astype(int); o["megabytes"] = (o.megabytes / 1e6).round(2)
o = o.rename(columns=dict(human_readable_name="name", hq_country="country_code")); o["name"] = o.name.str.replace(r"\s+", " ", regex=True).str.strip()
save(o.sort_values("name")[["iati_identifier", "name", "kind", "country", "country_code", "first_published", "files", "megabytes"]], "data/publishers.csv")
o["country_code"] = o.country_code.fillna("")
k = o.groupby(["country", "country_code"]).size().rename("publishers").reset_index().sort_values(["publishers", "country"], ascending=[False, True]); save(k, "data/publishers-by-country.csv")
print(len(o), len(k), o.iati_identifier.duplicated().sum(), (o.files == 0).sum(), len(x), x.bytes.sum() / 1e9); print(k.head(18).to_string()); print(o.kind.value_counts()); print(o.nlargest(5, "megabytes")[["name", "megabytes"]]); print(o.isna().sum().to_dict())
