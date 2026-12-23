"""Every named chess opening on Lichess in one table, and how many named lines each family has. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
o = pd.concat([pd.read_csv(src(f"https://raw.githubusercontent.com/lichess-org/chess-openings/master/{c}.tsv", i), sep="\t") for i, c in enumerate("abcde", 1)]); o["family"] = o.name.str.split(":").str[0]; o["variation"] = o.name.str.split(": ", n=1).str[1]
o["half_moves"] = o.pgn.str.replace(r"\d+\.", "", regex=True).str.split().str.len(); o = o.rename(columns={"eco": "eco_code", "pgn": "moves"}); save(o[["eco_code", "name", "family", "variation", "moves", "half_moves"]], "data/openings.csv")
k = o.groupby("family").agg(named_lines=("name", "size"), shortest_line=("moves", lambda m: min(m, key=len))).reset_index().sort_values(["named_lines", "family"], ascending=[False, True]); save(k, "data/families.csv")
print(len(o), len(k), o.moves.is_unique, o.name.nunique()); print(k.head(16).to_string()); print(o.half_moves.describe(), o.nlargest(1, "half_moves").to_string())
