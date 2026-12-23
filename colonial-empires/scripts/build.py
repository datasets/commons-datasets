"""European colonies each year by empire, and each country's years as a colony, from the Colonial Dates Dataset via Our World in Data. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
O = "https://ourworldindata.org/grapher/"; n = pd.read_csv(src(O + "number-of-european-overseas-colonies.csv", 1)).iloc[:, [0, 2, 3]]; n.columns = ["empire", "year", "colonies"]; c = pd.read_csv(src(O + "european-overseas-colonies-and-their-colonizers.csv", 2)); c.columns = ["country", "country_code", "year", "empire"]
w = n.pivot(index="year", columns="empire", values="colonies").drop(columns="World"); w.columns = [x.lower().replace(" ", "_") for x in w.columns]; h = c[~c.empire.str.startswith("zz")]; w["countries_colonised"] = h.groupby("year").country.nunique().reindex(w.index).fillna(0).astype(int); w = w.reset_index(); save(w, "data/colonies-by-year.csv")
E = {"z. Multiple colonizers": "More than one"}; h = h.assign(empire=h.empire.replace(E)).sort_values(["country", "year"]); h["k"] = ((h.country != h.country.shift()) | (h.empire != h.empire.shift()) | (h.year != h.year.shift() + 1)).cumsum(); s = h.groupby("k").agg(country=("country", "first"), country_code=("country_code", "first"), empire=("empire", "first"), from_year=("year", "min"), to_year=("year", "max")).reset_index(drop=True); s["years"] = s.to_year - s.from_year + 1; save(s, "data/colonial-periods.csv")
print(c.empire.value_counts()); print(w[w.year.isin([1500, 1600, 1700, 1750, 1800, 1825, 1850, 1875, 1900, 1914, 1945, 1960, 1970, 1980, 1997])].to_string()); m = w.countries_colonised; print(m.max(), w.year[m == m.max()].tolist(), len(s), s.country.nunique(), s.nlargest(6, "years")); print(s.sample(6, random_state=1)); print(s.groupby("empire").country.nunique()); print(w.set_index("year").idxmax(), w.max()); print(s.to_year.max(), s[s.to_year > 1977])
