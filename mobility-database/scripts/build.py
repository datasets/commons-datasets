"""The Mobility Database catalogue without contact emails, and working timetable feeds by country. Needs pandas. Run from the entry folder."""
import io, json, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
c = pd.read_csv(fetch("https://raw.githubusercontent.com/datasets/country-codes/main/data/country-codes.csv"), keep_default_na=False)
NAME = dict(zip(c["ISO3166-1-Alpha-2"], c["CLDR display name"])) | {"XK": "Kosovo", "": "Not given"}
f = pd.read_csv(src("https://files.mobilitydatabase.org/feeds_v2.csv"), dtype=str, keep_default_na=False)
f = f.rename(columns={"id": "feed_id", "data_type": "kind", "location.country_code": "country_code", "location.subdivision_name": "region", "location.municipality": "city", "urls.direct_download": "download_url", "urls.latest": "copy_url", "urls.license": "licence_url"})
f["kind"] = f.kind.map({"gtfs": "Timetables", "gtfs_rt": "Live updates", "gbfs": "Shared bikes and scooters"}); assert f.kind.ne("").all()
f["country"] = f.country_code.map(NAME); print(f[f.country.isna()].country_code.unique())
for c in ("provider", "name", "region", "city", "download_url", "copy_url", "licence_url"): f[c] = f[c].str.replace(r"\s+", " ", regex=True).str.strip()
TF = {True: "true", False: "false"}; f["needs_key"] = f["urls.authentication_type"].isin(["1", "2"]).map(TF)
hidden = f.download_url.str.contains(r"[?&](?!authuser)[^=&]*(?:key|token|auth|secret|pass|sig)[^=&]*=[^&]+", case=False, regex=True); f["link_removed"] = hidden.map(TF); f.loc[hidden, "download_url"] = ""  # leave out links that carry an access key
save(f[["feed_id", "kind", "status", "provider", "name", "country", "country_code", "region", "city", "is_official", "needs_key", "link_removed", "download_url", "copy_url", "licence_url"]], "data/feeds.csv")
g = f[(f.kind == "Timetables") & (f.status == "active")]; k = g.groupby(["country", "country_code"]).size().rename("feeds").reset_index().sort_values(["feeds", "country"], ascending=[False, True]); save(k, "data/timetable-feeds-by-country.csv")
print(f.needs_key.value_counts().to_dict(), hidden.sum(), len(f), len(g), len(k)); print(k.head(18).to_string()); print(pd.crosstab(f.kind, f.status)); print((g.licence_url == "").mean(), g.country.eq("Not given").sum(), f.feed_id.is_unique, f.download_url.str.contains("key=|token=", case=False).sum(), f.download_url.str.contains("@").sum())
