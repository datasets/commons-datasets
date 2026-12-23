"""Voyages of convict ships to Australia, trimmed, and arrivals by year. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
B = "https://zenodo.org/api/records/24134593/files/"; v = pd.read_csv(src(B + "voyages.csv/content", 1)); y = pd.read_csv(src(B + "voyages_by_year.csv/content", 2))
C = {"nsw": "New South Wales", "vdl": "Van Diemen's Land (Tasmania)", "nfk": "Norfolk Island", "wa": "Western Australia"}; v["colony"] = v.colony.map(C); v["notes"] = v.notes.str.strip().str.rstrip("."); v["same_voyage_as"] = v.dup_of; v["overseas"] = v.counted_overseas_voyage.map({1: "true", 0: "false"})
v = v.rename(columns={"id": "voyage_id", "arrival_as_listed": "arrived", "sailed_from_as_listed": "sailed_from", "region": "sailed_from_region", "departure_date": "departed", "wikipedia_article": "article"})
for c in ("year", "embarked", "landed", "convicts", "deaths", "voyage_days"): v[c] = v[c].round().astype("Int64")
save(v[["voyage_id", "ship", "colony", "arrived", "year", "sailed_from", "sailed_from_region", "departed", "voyage_days", "embarked", "landed", "convicts", "deaths", "overseas", "same_voyage_as", "notes", "article"]], "data/voyages.csv")
y = y.rename(columns={"overseas_voyages": "voyages", "nsw": "new_south_wales", "vdl": "tasmania", "nfk": "norfolk_island", "wa": "western_australia"}); save(y[y.year >= 1788][["year", "voyages", "new_south_wales", "tasmania", "norfolk_island", "western_australia"]], "data/voyages-by-year.csv")
print(len(v), y.voyages.sum(), v.overseas.value_counts().to_dict(), y.nlargest(4, "voyages")[["year", "voyages"]]); o = v[v.overseas == "true"]; print(o.groupby("year").size().equals(y[y.voyages > 0].set_index("year").voyages), o.colony.value_counts().to_dict(), o.year.min(), o.year.max(), o.convicts.notna().sum(), o.sailed_from_region.value_counts().to_dict(), y[y.year.between(1815, 1840)].voyages.sum() / y.voyages.sum())
