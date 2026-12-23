"""Congress party averages from Voteview: how far apart Democrats and Republicans vote. Needs pandas. Run from the entry folder."""
import io, json, re, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k):
    for c in d.columns:
        if d[c].map(lambda v: isinstance(v, str)).any(): d[c] = d[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    d.to_csv(p, index=False, lineterminator="\n", **k)
d = pd.read_csv(src("https://voteview.com/static/data/out/members/HSall_members.csv"), low_memory=False); d = d[d.chamber.isin(["House", "Senate"]) & d.party_code.isin([100, 200]) & d.nominate_dim1.notna() & (d.congress >= 46)]
g = d.groupby(["chamber", "congress", "party_code"]).nominate_dim1.agg(members="size", average="mean", least="min", most="max").round(3).reset_index(); g["party"] = g.party_code.map({100: "Democrats", 200: "Republicans"}); g["starts"] = 1787 + 2 * g.congress; save(g[["chamber", "congress", "starts", "party", "members", "average", "least", "most"]], "data/party-positions.csv")
w = g.pivot(index=["chamber", "congress", "starts"], columns="party", values="average").reset_index(); w["gap"] = (w.Republicans - w.Democrats).round(3); r = []
for (c, n), x in d.groupby(["chamber", "congress"]): D, R = x[x.party_code == 100].nominate_dim1, x[x.party_code == 200].nominate_dim1; r.append((c, n, int((D > R.min()).sum() + (R < D.max()).sum())))
w = w.merge(pd.DataFrame(r, columns=["chamber", "congress", "overlap"])); w.columns = ["chamber", "congress", "starts", "democrats", "republicans", "gap", "members_in_overlap"]; save(w, "data/gap-by-congress.csv"); print(w.to_string())
