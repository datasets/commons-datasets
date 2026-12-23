"""What birds and mammals eat, and when mammals are active, from EltonTraits 1.0. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
rd = lambda u, i: pd.read_csv(src(u, i), sep="\t", encoding="cp1252", low_memory=False)
b = rd("https://ndownloader.figshare.com/files/5631081", 1); m = rd("https://ndownloader.figshare.com/files/5631084", 2); b = b[b.Scientific.notna()]; m = m[m.Scientific.notna()]
D = {"Diet-Inv": "invertebrates", "Diet-Vend": "mammals_and_birds", "Diet-Vect": "reptiles_and_amphibians", "Diet-Vfish": "fish", "Diet-Vunk": "other_vertebrates", "Diet-Scav": "carrion", "Diet-Fruit": "fruit", "Diet-Nect": "nectar", "Diet-Seed": "seeds", "Diet-PlantO": "other_plants"}
C = {"Invertebrate": "Insects and other invertebrates", "Omnivore": "A mix", "FruiNect": "Fruit and nectar", "PlantSeed": "Plants and seeds", "VertFishScav": "Fish, meat and carrion"}
b["main_diet"] = b["Diet-5Cat"].map(C); print(b[b.main_diet.isna()][["Scientific", "Diet-5Cat"]])
I = lambda d, cols: [d.__setitem__(c, d[c].round().astype("Int64")) for c in cols]
def tidy(d, **k): d = d.rename(columns=D | k); I(d, D.values()); return d
est = lambda s: s.astype(str).str.startswith("D").map({True: "true", False: "false"})
b["diet_inferred"] = est(b["Diet-Certainty"]); m["diet_inferred"] = est(m["Diet-Certainty"]); m["activity_inferred"] = est(m["Activity-Certainty"]); yes = {1: "true", 0: "false"}
for d in (b, m): d["body_mass_inferred"] = (d["BodyMass-SpecLevel"] != 1).map({True: "true", False: "false"})
b["night_active"] = b.Nocturnal.map(yes)
for a, c in (("Nocturnal", "night"), ("Crepuscular", "dusk_or_dawn"), ("Diurnal", "day")): m[c + "_active"] = pd.to_numeric(m["Activity-" + a]).map(yes)
b = tidy(b, Scientific="species", English="common_name", BLFamilyLatin="family", IOCOrder="order", **{"BodyMass-Value": "body_mass_g"}); m = tidy(m, Scientific="species", MSWFamilyLatin="family", **{"BodyMass-Value": "body_mass_g"})
save(b[["species", "common_name", "order", "family", "main_diet"] + list(D.values()) + ["diet_inferred", "night_active", "body_mass_g", "body_mass_inferred"]], "data/birds.csv")
save(m[["species", "family"] + list(D.values()) + ["diet_inferred", "night_active", "dusk_or_dawn_active", "day_active", "activity_inferred", "body_mass_g", "body_mass_inferred"]], "data/mammals.csv")
k = b.main_diet.value_counts().rename_axis("main_diet").rename("species").reset_index(); k["percent"] = (100 * k.species / b.main_diet.notna().sum()).round(1); save(k, "data/birds-by-diet.csv")
print(len(b), len(m), b.species.is_unique, m.species.is_unique); print(k.to_string()); print(m[["night_active", "day_active"]].value_counts(dropna=False)); print(b.diet_inferred.value_counts().to_dict(), m.diet_inferred.value_counts().to_dict(), m.activity_inferred.value_counts().to_dict()); print(b[list(D.values())].sum(axis=1).value_counts().to_dict(), m[list(D.values())].sum(axis=1).value_counts().to_dict()); print(b.head(3).T.tail(20)); print(b.night_active.value_counts().to_dict(), b.body_mass_inferred.value_counts().to_dict(), m.body_mass_inferred.value_counts().to_dict())
