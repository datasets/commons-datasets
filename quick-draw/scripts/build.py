"""Drawings per word in Quick, Draw!, from the sizes of the bitmap files (80 bytes of header, then 784 per drawing). Run from the entry folder."""
import csv, io, json, sys, urllib.request
UA = {"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"}
def fetch(u, **h): return urllib.request.urlopen(urllib.request.Request(u, headers={**UA, **h}), timeout=600).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
q = json.loads(fetch("https://storage.googleapis.com/storage/v1/b/quickdraw_dataset/o?prefix=full/numpy_bitmap/&fields=items(name,size)&maxResults=1000"))["items"]
rows = sorted(([x["name"].split("/")[-1][:-4], (int(x["size"]) - 80) // 784] for x in q), key=lambda r: -r[1])
assert len(rows) == 345 and all((int(x["size"]) - 80) % 784 == 0 for x in q)
save("data/drawings-by-word.csv", ["word", "drawings"], rows); print(sum(r[1] for r in rows))
