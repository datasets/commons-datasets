// The numbers quoted on the page, from data/. Run from the entry folder: node scripts/facts.mjs
import { readFileSync } from "node:fs";
const read = (f) => { const [h, ...r] = readFileSync(`data/${f}.csv`, "utf8").trim().split("\n").map((l) => l.split(",")); return r.map((c) => Object.fromEntries(c.map((v, i) => [h[i], v === "" || isNaN(v) ? v : +v]))); };
const O = read("objects"), L = read("image-licences"), S = read("splits"), M = read("most-common");
const sum = (t, k) => t.reduce((s, r) => s + r[k], 0), pct = (n, d) => (100 * n / d).toFixed(1) + "%";
const photos = sum(S, "images"), objects = sum(O, "objects");
console.log("photos", photos, "objects", objects, "crowd labels", sum(O, "crowd_labels"), "kinds", O.length);
console.log("no label:", photos - sum(S, "images_with_objects"));
for (const n of ["person", "chair", "toaster", "hair drier"]) { const o = O.find((r) => r.object === n); console.log(n, o.objects, pct(o.objects, objects), "| photos", o.images, pct(o.images, photos), "one in", (photos / o.images).toFixed(1)); }
console.log("second most common by photos:", M[1].object, "| fewest photos:", [...O].sort((a, b) => a.images - b.images).slice(0, 3).map((r) => r.object).join(", "));
for (const k of ["small", "medium", "large"]) console.log(k, pct(sum(O, k + "_objects"), objects));
const nc = sum(L.filter((l) => l.non_commercial_only === "true"), "images");
console.log("non-commercial photos", nc, pct(nc, photos));
console.log("hair driers in validation:", O.find((r) => r.object === "hair drier").validation_objects, "toasters:", O.find((r) => r.object === "toaster").validation_objects);
for (const n of ["person", "hair drier"]) console.log(n, "in training:", O.find((r) => r.object === n).training_objects);
