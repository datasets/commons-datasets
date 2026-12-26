"""Works in the Cleveland Museum of Art: a trimmed table of its open data, and counts by kind. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://media.githubusercontent.com/media/ClevelandMuseumArt/openaccess/master/data.csv"), low_memory=False)
d = d.rename(columns={"creation_date": "made", "creation_date_earliest": "year_from", "creation_date_latest": "year_to", "type": "kind", "accession_number": "museum_number", "creators": "artist"}); d["free_image"] = ((d.share_license_status == "CC0") & d.image_web.notna()).map({True: "true", False: "false"})
for c in ("title", "culture", "artist", "made"): d[c] = d[c].str.replace(r"\s+", " ", regex=True)
d["artist"] = d.artist.replace("[]", "").str.split(" \\(").str[0].str.replace(r",\s*(?:None|(?!the |called |son )[a-z][^,;]*)\s*(?:;.*)?$", "", regex=True).str.slice(0, 80); d["title"] = d.title.str.slice(0, 120); d["culture"] = d.culture.str.slice(0, 60)
for c in ("year_from", "year_to"): d[c] = d[c].round().astype("Int64")
save(d[["museum_number", "title", "artist", "made", "year_from", "year_to", "culture", "kind", "department", "free_image"]].sort_values("museum_number"), "data/works.csv")
k = d.kind.value_counts().rename_axis("kind").rename("works").reset_index(); k["percent"] = (100 * k.works / len(d)).round(1); save(k, "data/works-by-kind.csv")
print(len(d), d.museum_number.is_unique, k.head(14).to_string()); print(d.free_image.value_counts().to_dict(), d.updated_at.max()); print(d.isna().sum().to_dict()); print(d.year_from.min(), (d.year_from < 0).mean(), (d.year_from >= 1800).mean())
