"""Web features from Can I use, with the share of people whose browser supports each. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
import datetime
j = json.load(src("https://raw.githubusercontent.com/Fyrd/caniuse/main/data.json")); r = []
ST = {k: v for k, v in j["statuses"].items()}
for k, v in j["data"].items():
    new = v["stats"]
    r.append(dict(feature_id=k, feature=v["title"], group=", ".join(v["categories"]), stage=ST[v["status"]], percent_full=v["usage_perc_y"], percent_partial=v["usage_perc_a"], what_it_is=re.sub(r"\s+", " ", v["description"]), specification=v["spec"]))
d = pd.DataFrame(r).sort_values(["percent_full", "feature"], ascending=[False, True]); save(d, "data/features.csv")
B = [(95, 101, "95% or more of users"), (80, 95, "80 to 95%"), (50, 80, "50 to 80%"), (20, 50, "20 to 50%"), (0, 20, "Under 20%")]
k = pd.DataFrame([dict(works_for=n, features=int(((d.percent_full >= a) & (d.percent_full < b)).sum())) for a, b, n in B]); save(k, "data/features-by-support.csv")
print(len(d), datetime.datetime.fromtimestamp(j["updated"], datetime.timezone.utc)); print(k); print(d.group.value_counts().to_dict(), d.stage.value_counts().to_dict()); print(d[d.feature_id.isin(["webp", "avif", "css-grid", "flexbox", "jpegxl"])][["feature", "percent_full", "percent_partial"]]); print(d.tail(6)[["feature", "percent_full"]]); print({k: v["type"] for k, v in j["agents"].items()})
