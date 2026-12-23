"""The CMU Pronouncing Dictionary as a table, the 39 sounds, and how words end. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
EX = dict(AA="odd", AE="at", AH="hut", AO="ought", AW="cow", AY="hide", B="be", CH="cheese", D="dee", DH="thee", EH="Ed", ER="hurt", EY="ate", F="fee", G="green", HH="he", IH="it", IY="eat", JH="gee", K="key", L="lee", M="me", N="knee", NG="ping", OW="oat", OY="toy", P="pee", R="read", S="sea", SH="she", T="tea", TH="theta", UH="hood", UW="two", V="vee", W="we", Y="yield", Z="zee", ZH="seizure")  # the dictionary's own examples
r = []
for l in io.TextIOWrapper(src("https://raw.githubusercontent.com/cmusphinx/cmudict/master/cmudict.dict"), encoding="utf8"):
    w, *p = l.split("#")[0].split(); m = re.fullmatch(r"(.+)\((\d+)\)", w); r.append(dict(word=m[1] if m else w, version=int(m[2]) if m else 1, sounds=" ".join(p), syllables=sum(q[-1].isdigit() for q in p), stress="".join(q[-1] for q in p if q[-1].isdigit())))
d = pd.DataFrame(r); save(d, "data/dictionary.csv")
f = d[d.version == 1].copy(); f["last"] = f.sounds.str.split().str[-1].str.rstrip("012"); a = f.sounds.str.replace(r"\d", "", regex=True).str.split().explode()
k = pd.DataFrame(dict(sound=list(EX), as_in=list(EX.values()))); k["words_ending"] = k.sound.map(f["last"].value_counts()).fillna(0).astype(int); k["percent_of_words"] = (100 * k.words_ending / len(f)).round(1); k["times_used"] = k.sound.map(a.value_counts()); k["label"] = k.sound + " as in " + k.as_in; save(k.sort_values("words_ending", ascending=False), "data/sounds.csv")
print(len(d), len(f), d.duplicated(["word", "version"]).sum(), set(a) - set(EX)); print(k.sort_values("words_ending", ascending=False).head(14).to_string()); print(d.nlargest(3, "syllables")); z = f[f["last"] == "Z"]; print(len(z), z.word.str.endswith("'s").sum(), z.word.str.endswith("s").sum(), f.word.str.contains("'").sum()); print(k.nlargest(4, "times_used"))
