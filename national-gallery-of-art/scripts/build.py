"""Works by kind and by year acquired, and every painting and sculpture, from the National Gallery of Art collection (83 MB CSV). Needs pandas. Run from the entry folder."""
import io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
o = pd.read_csv(src("https://raw.githubusercontent.com/NationalGalleryOfArt/opendata/main/data/objects.csv"), low_memory=False)
k = o.classification.value_counts().rename_axis("kind").rename("works").reset_index(); k["percent"] = (100 * k.works / len(o)).round(1); save(k, "data/works-by-kind.csv")
o["year_acquired"] = pd.to_numeric(o.accessionnum.str.extract(r"^(\d{4})\.")[0]).astype("Int64")
save(o.groupby("year_acquired").size().rename("works").reset_index(), "data/works-by-year-acquired.csv")
p = o[o.classification.isin(["Painting", "Sculpture"])].rename(columns=dict(objectid="object_id", accessionnum="accession_number", attribution="artist", displaydate="date", beginyear="from_year", endyear="to_year", creditline="credit", classification="kind", wikidataid="wikidata_id", parentid="part_of"))
for c in ("from_year", "to_year", "part_of"): p[c] = p[c].astype("Int64")
for c in ("title", "medium", "artist", "credit", "date"): p[c] = p[c].str.replace(r"\s+", " ", regex=True).str.strip()
save(p.sort_values("object_id")[["object_id", "accession_number", "kind", "title", "artist", "date", "from_year", "to_year", "medium", "credit", "year_acquired", "part_of", "wikidata_id"]], "data/paintings-and-sculpture.csv")
print(p.part_of.notna().groupby(p.kind).sum(), p.isvirtual.groupby(p.kind).sum()); print(len(o), k.to_string(), len(p), o.year_acquired.isna().sum(), p.artist.value_counts().head(6), o.year_acquired.value_counts().head(5))
print(o[o.year_acquired == 1943].creditline.value_counts().head(3))
