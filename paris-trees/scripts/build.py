"""Trees looked after by the city of Paris, counted by kind, species and district by the city data service. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
P = "https://opendata.paris.fr/api/explore/v2.1/catalog/datasets/les-arbres/records?select=count(*)%20as%20trees&limit=20000&group_by="; rd = lambda q, i: pd.DataFrame(json.load(src(P + q, i))["results"])
a = rd("libellefrancais,arrondissement", 1); l = rd("libellefrancais,genre,espece", 2); t = rd("libellefrancais,arrondissement&where=domanialite%3D%22Alignement%22", 3)
E = dict(zip("Platane|Marronnier|Tilleul|Erable|Sophora|Chêne|Micocoulier|Pin|Frêne|Cerisier à fleurs|Poirier à fleurs|Charme|Noisetier de Byzance|Peuplier|If|Orme|Robinier|Bouleau|Hêtre|Fevier|Magnolia|Arbre de Judée|Paulownia|Frêne à fleurs|Pommier à fruits|Noyer|Charme-Houblon|Pommier à fleurs|Cyprès|Merisier|Arbre aux quarante écus|Tulipier|Cèdre|Mûrier|Aulne|Ailante|Saule|Houx|Olivier|Châtaignier".split("|"), "Plane|Horse chestnut|Lime (linden)|Maple|Pagoda tree|Oak|Nettle tree|Pine|Ash|Flowering cherry|Flowering pear|Hornbeam|Turkish hazel|Poplar|Yew|Elm|Black locust|Birch|Beech|Honey locust|Magnolia|Judas tree|Foxglove tree|Manna ash|Apple|Walnut|Hop hornbeam|Flowering crab apple|Cypress|Wild cherry|Ginkgo|Tulip tree|Cedar|Mulberry|Alder|Tree of heaven|Willow|Holly|Olive|Sweet chestnut".split("|")))
def place(s):
    m = re.match(r"PARIS (\d+)E", s); return f"District {m[1]}" if m else {"BOIS DE BOULOGNE": "Bois de Boulogne", "BOIS DE VINCENNES": "Bois de Vincennes", "HAUTS-DE-SEINE": "Hauts-de-Seine", "SEINE-SAINT-DENIS": "Seine-Saint-Denis", "VAL-DE-MARNE": "Val-de-Marne"}[s]
for d in (a, l, t): d["french_name"] = d.libellefrancais.fillna("Non spécifié")
a["district"] = a.arrondissement.map(place); t["district"] = t.arrondissement.map(place); a = a.groupby(["district", "french_name"]).trees.sum().reset_index().merge(t.groupby(["district", "french_name"]).trees.sum().rename("on_streets").reset_index(), how="left"); a["on_streets"] = a.on_streets.fillna(0).astype(int); a["english_name"] = a.french_name.map(E); l["english_name"] = l.french_name.map(E)
k = a.groupby("french_name").trees.sum().sort_values(ascending=False).reset_index(); k["english_name"] = k.french_name.map(E); k["percent"] = (100 * k.trees / k.trees.sum()).round(1); save(k[["english_name", "french_name", "trees", "percent"]], "data/trees-by-kind.csv")
save(a.sort_values(["district", "trees"], ascending=[True, False])[["district", "english_name", "french_name", "trees", "on_streets"]], "data/trees-by-district.csv")
l["latin_name"] = (l.genre.fillna("") + " " + l.espece.fillna("")).str.strip().str.replace(r"^Non spécifié.*", "", regex=True); l = l.groupby(["latin_name", "french_name"], dropna=False).trees.sum().reset_index(); l["english_name"] = l.french_name.map(E); save(l.sort_values("trees", ascending=False)[["latin_name", "english_name", "french_name", "trees"]], "data/trees-by-species.csv")
print(a.trees.sum(), l.trees.sum(), len(k), len(l), a.district.nunique()); print(k.head(14).to_string()); print(k[k.english_name.notna()].trees.sum() / k.trees.sum()); print(a.groupby("district").trees.sum().sort_values()); print(l.duplicated(["latin_name", "french_name"]).sum())
