"""The objects of the New General Catalogue and Index Catalogue, tidied, and how many there are of each kind. Needs pandas. Run from the entry folder."""
import io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
BASE = "https://raw.githubusercontent.com/mattiaverga/OpenNGC/master/database_files/"
d = pd.concat([pd.read_csv(fetch(BASE + f), sep=";", dtype=str) for f in ("NGC.csv", "addendum.csv")])
K = {"G": "Galaxy", "GPair": "Pair of galaxies", "GTrpl": "Triplet of galaxies", "GGroup": "Group of galaxies", "OCl": "Open cluster", "GCl": "Globular cluster", "Cl+N": "Cluster with nebula", "*Ass": "Stellar association", "PN": "Planetary nebula", "HII": "Star-forming cloud", "Neb": "Nebula", "EmN": "Nebula", "RfN": "Nebula", "DrkN": "Dark nebula", "SNR": "Supernova remnant", "*": "Single star", "**": "Double star", "Nova": "Nova", "Other": "Other", "Dup": "Duplicate", "NonEx": "Does not exist"}
def deg(s, h):
    if not isinstance(s, str): return None
    a, b, c = s.split(":"); v = abs(float(a)) + float(b) / 60 + float(c) / 3600; return round((-v if a.startswith("-") else v) * (15 if h else 1), 5)
d["kind"] = d.Type.map(K); assert d.kind.notna().all(); d["right_ascension"] = d.RA.map(lambda s: deg(s, True)); d["declination"] = d.Dec.map(lambda s: deg(s, False))
d = d.rename(columns={"Name": "object", "Const": "constellation", "MajAx": "length_arcmin", "MinAx": "width_arcmin", "B-Mag": "magnitude_blue", "V-Mag": "magnitude_visual", "SurfBr": "surface_brightness", "Hubble": "galaxy_type", "Redshift": "redshift", "M": "messier", "Common names": "common_names"})
d["messier"] = pd.to_numeric(d.messier).astype("Int64")
same = lambda x: "; ".join([p + v for p, c in (("NGC", "NGC"), ("IC", "IC")) if isinstance(x[c], str) for v in x[c].split(",")]) if x.kind == "Duplicate" else None
d["duplicate_of"] = d.apply(same, axis=1)
save(d[["object", "kind", "duplicate_of", "constellation", "right_ascension", "declination", "length_arcmin", "width_arcmin", "magnitude_visual", "magnitude_blue", "surface_brightness", "galaxy_type", "redshift", "messier", "common_names"]], "data/objects.csv")
n = d[~d.kind.isin(["Duplicate", "Does not exist"])]; k = n.kind.value_counts().rename_axis("kind").rename("objects").reset_index(); k["percent"] = (100 * k.objects / len(n)).round(1); save(k, "data/objects-by-kind.csv")
print(len(d), len(n)); print(k.to_string()); print(d.messier.notna().sum(), d[d.messier.notna()].kind.value_counts().to_dict(), d.messier.duplicated(keep=False).sum() - d.messier.isna().sum(), d.object.is_unique)
