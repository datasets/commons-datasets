"""Tallest, typical and thickest measured tree of each species, from Tallo (49 MB CSV). Trees flagged as outliers are left out. Needs pandas. Run from the entry folder."""
import csv, io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://zenodo.org/api/records/6637599/files/Tallo.csv/content"))
d["species"] = d.species.str.strip()
d.loc[d.height_outlier == "Y", "height_m"] = None; d.loc[d.crown_radius_outlier == "Y", "crown_radius_m"] = None
s = d.dropna(subset=["species"]).groupby(["species", "family", "division"]).agg(trees=("tree_id", "size"), heights_measured=("height_m", "count"), median_height_m=("height_m", "median"), tallest_m=("height_m", "max"), median_trunk_cm=("stem_diameter_cm", "median"), thickest_trunk_cm=("stem_diameter_cm", "max"), widest_crown_radius_m=("crown_radius_m", "max")).round(2).reset_index()
save(s.sort_values(["trees", "species"], ascending=[False, True]), "data/species.csv")
PICK = {"Sequoia sempervirens": "Coast redwood", "Eucalyptus regnans": "Mountain ash (eucalyptus)", "Pseudotsuga menziesii": "Douglas fir", "Sequoiadendron giganteum": "Giant sequoia", "Picea abies": "Norway spruce", "Fraxinus excelsior": "European ash", "Betula pendula": "Silver birch", "Quercus robur": "English oak", "Acer pseudoplatanus": "Sycamore", "Pinus sylvestris": "Scots pine", "Juglans regia": "Walnut", "Olea europaea": "Olive", "Malus domestica": "Apple"}
f = s[s.species.isin(PICK)].assign(tree=lambda x: x.species.map(PICK)).sort_values("tallest_m", ascending=False)[["tree", "species", "heights_measured", "tallest_m", "median_height_m", "thickest_trunk_cm"]]
f["tallest_m"] = (f.tallest_m + .5).astype(int); save(f, "data/familiar-trees.csv")
print(len(d), d.species.nunique(), len(s), s.trees.sum()); print(f); print(s.nlargest(8, "tallest_m")[["species", "tallest_m"]]); print(s.nlargest(4, "thickest_trunk_cm")[["species", "thickest_trunk_cm"]])
