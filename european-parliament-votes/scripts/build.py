"""Votes in the European Parliament since July 2019 and how often its groups vote alike, from HowTheyVote.eu. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
R = "https://github.com/HowTheyVote/data/releases/download/2026-12-19/"; v = pd.read_csv(io.BytesIO(src(R + "votes.csv.gz", 1).read()), compression="gzip", low_memory=False); g = pd.read_csv(io.BytesIO(src(R + "groups.csv.gz", 2).read()), compression="gzip").set_index("code").short_label
m = pd.read_csv(io.BytesIO(src(R + "member_votes.csv.gz", 3).read()), compression="gzip", usecols=["vote_id", "position", "group_code"], dtype={"position": "category", "group_code": "category"}); P = ["FOR", "AGAINST", "ABSTENTION"]
m = m[m.position.isin(P)]; m["group"] = m.group_code.astype(str).replace("GUE_NGL_1995_0", "GUE_NGL"); c = m.groupby(["vote_id", "group", "position"], observed=True).size().unstack(fill_value=0).reset_index()
x = c[P].max(axis=1); c["side"] = c[P].idxmax(axis=1); c = c[c[P].eq(x, axis=0).sum(axis=1) == 1]; c = c[c.group != "NI"]; w = c.pivot(index="vote_id", columns="group", values="side"); term = v.set_index("id").timestamp.ge("2024-07-16").map({True: 10, False: 9}); w["term"] = w.index.map(term); O = []
for t, q in w.groupby("term"):
    G = [k for k in w.columns if k != "term" and q[k].notna().sum() > 100]
    for a in G:
        for b in G:
            if a != b: k = q[a].notna() & q[b].notna(); O.append(dict(term=t, group=g[a], other_group=g[b], votes=int(k.sum()), percent_same_side=round(100 * (q[a] == q[b])[k].mean(), 1)))
o = pd.DataFrame(O); save(o, "data/groups-that-vote-alike.csv"); y = v[["id", "timestamp", "display_title", "description", "reference", "is_main", "count_for", "count_against", "count_abstention", "result"]].copy(); y.columns = ["vote_id", "time", "title", "what_was_voted", "document", "main_vote", "for", "against", "abstained", "result"]; y["main_vote"] = y.main_vote.map({True: "true", False: "false"}); y["result"] = y.result.str.lower(); y["what_was_voted"] = y.what_was_voted.str.replace(r"\s+", " ", regex=True); y["title"] = y.title.str.replace(r"\s+", " ", regex=True); save(y, "data/votes.csv")
print(len(y), y.main_vote.value_counts(), y.time.min(), y.time.max(), y.isna().sum()); print(o[o.group == "EPP"]); print(o[o.term == 10].pivot(index="group", columns="other_group", values="percent_same_side")); print(w.term.value_counts())
