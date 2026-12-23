"""The 949 xkcd colours with hue, saturation and lightness added, and the words used most in their names. Run from the entry folder."""
import colorsys, csv, urllib.request
t = urllib.request.urlopen(urllib.request.Request("https://xkcd.com/color/rgb.txt", headers={"User-Agent": "DataHub (datahub.io)"}), timeout=60).read().decode()
c = [l.split("\t")[:2] for l in t.splitlines() if l and l[0] != "#"]; rows = []
for i, (name, x) in enumerate(c):
    r, g, b = (int(x[k:k + 2], 16) for k in (1, 3, 5)); h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    rows.append([len(c) - i, name, x, r, g, b, round(h * 360), round(s * 100), round(l * 100)])
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
save("data/colors.csv", ["rank", "name", "hex", "red", "green", "blue", "hue", "saturation", "lightness"], rows[::-1])
W = {"green": "Green", "blue": "Blue", "pink": "Pink", "purple": "Purple", "brown": "Brown", "yellow": "Yellow", "red": "Red", "grey": "Grey", "orange": "Orange", "teal": "Teal", "olive": "Olive", "violet": "Violet"}
save("data/words-in-names.csv", ["word", "names"], sorted(([v, sum(bool(k in r[1]) for r in rows)] for k, v in W.items()), key=lambda r: -r[1]))
print(len(rows), open("data/words-in-names.csv").read(), rows[-6:])
