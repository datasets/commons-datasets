"""Studies on ClinicalTrials.gov by year first posted, status, phase and type, from its public API. Run from the entry folder."""
import csv, json, time, urllib.parse, urllib.request
A = "https://clinicaltrials.gov/api/v2/"
def get(p): return json.load(urllib.request.urlopen(urllib.request.Request(A + p, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=60))
def count(q): time.sleep(.2); return get("studies?" + urllib.parse.urlencode({"countTotal": "true", "pageSize": 1, "fields": "NCTId", "filter.advanced": q}))["totalCount"]
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
Y = []
for y in range(1999, 2027):
    d = f"AREA[StudyFirstPostDate]RANGE[{y}-01-01,{y}-12-31]"; Y.append([y, count(d), count(d + " AND AREA[StudyType]INTERVENTIONAL")])
save("data/studies-by-year.csv", ["year", "studies", "trials_of_treatments"], Y)
N = {"NA": "No phase (not a drug, for example)", "EARLY_PHASE1": "Early phase 1", "PHASE1": "Phase 1", "PHASE2": "Phase 2", "PHASE3": "Phase 3", "PHASE4": "Phase 4", "OverallStatus": "Status", "StudyType": "Kind of study"}
R = [[N.get(s["piece"], s["piece"]), N.get(v["value"], v["value"].replace("_", " ").capitalize()), v["studiesCount"]] for s in get("stats/field/values?fields=OverallStatus,Phase,StudyType") for v in s["topValues"]]
save("data/studies-by-group.csv", ["group", "value", "studies"], R); print(get("stats/size")["totalStudies"], sum(r[1] for r in Y)); print(open("data/studies-by-year.csv").read()); print(open("data/studies-by-group.csv").read())
