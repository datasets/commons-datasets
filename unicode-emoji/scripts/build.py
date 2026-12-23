"""Every emoji in the Unicode standard, with its name, group and the version that added it. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
R = []; g = s = None; Y = {"0.6": 2010, "0.7": 2014, "1.0": 2015, "2.0": 2015, "3.0": 2016, "4.0": 2016, "5.0": 2017, "11.0": 2018, "12.0": 2019, "12.1": 2019, "13.0": 2020, "13.1": 2020, "14.0": 2021, "15.0": 2022, "15.1": 2023, "16.0": 2024, "17.0": 2025, "18.0": 2026}
T = {0x1F3FB: "light", 0x1F3FC: "medium-light", 0x1F3FD: "medium", 0x1F3FE: "medium-dark", 0x1F3FF: "dark"}
for l in src("https://unicode.org/Public/emoji/latest/emoji-test.txt").read().decode().splitlines():
    if l.startswith("# group: "): g = l[9:].strip()
    elif l.startswith("# subgroup: "): s = l[12:].strip()
    elif "; fully-qualified" in l:
        c, x = l.split(";", 1); e, v, n = re.match(r".*?# (\S+) E([\d.]+) (.*)", x).groups(); k = [int(i, 16) for i in c.split()]
        R.append((e, n.strip(), g, s.replace("-", " "), v, " ".join(f"U+{i:04X}" for i in k), "true" if any(i in T for i in k) else "false"))
d = pd.DataFrame(R, columns=["emoji", "name", "group", "subgroup", "version", "code_points", "skin_tone"]); assert set(d.version) <= set(Y), set(d.version) - set(Y); d.insert(5, "year", d.version.map(Y)); save(d, "data/emojis.csv")
a = pd.DataFrame({"year": range(2010, 2027)}); a["added"] = [int((d.year == y).sum()) for y in a.year]; a["all_emojis"] = a.added.cumsum(); a["without_skin_tones"] = [int(((d.year <= y) & (d.skin_tone == "false")).sum()) for y in a.year]; save(a, "data/emojis-by-year.csv")
b = d.assign(t=d.skin_tone == "true").groupby("group", sort=False).agg(emojis=("t", "size"), with_skin_tone=("t", "sum")).reset_index(); save(b, "data/emojis-by-group.csv"); print(len(d), a, b, d.version.value_counts(), d[d.version == "18.0"].name.tolist()[:20], d.emoji.is_unique, d.name.is_unique)
