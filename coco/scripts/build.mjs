// COCO 2017: how many labelled objects of each kind, and which licence each photo carries. Counts only: no photos and no photo links are saved here.
// Run from the entry folder: node scripts/build.mjs [path to the zip]. Needs Node 18+ and `unzip`. Without a path it downloads 241 MB and deletes it afterwards.
// The files inside the zip are 20 MB and 448 MB, so they are read as a stream and never unpacked to disk.
// Source: https://cocodataset.org/#download, "2017 Train/Val annotations"
// Retrieved: 2026-12-26
// Terms: "The annotations in this dataset along with this website belong to the COCO Consortium and are licensed under a Creative Commons Attribution 4.0 License." https://cocodataset.org/#termsofuse
// Terms for the photos: "The COCO Consortium does not own the copyright of the images. Use of the images must abide by the Flickr Terms of Use." (same page)
import { spawn } from "node:child_process";
import { createWriteStream, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";

const URL_ZIP = "http://images.cocodataset.org/annotations/annotations_trainval2017.zip";
const check = (ok, what) => { if (!ok) throw new Error(`check failed: ${what}`); };
const tmp = mkdtempSync(join(tmpdir(), "coco-"));

const OBJECT = /"area": ?([\d.eE+-]+), ?"iscrowd": ?([01]), ?"image_id": ?(\d+), ?"bbox": ?\[[^\]]*\], ?"category_id": ?(\d+), ?"id": ?(\d+)\}/g;
const PHOTO = /\{"license": ?(\d+), ?"file_name": ?"[^"]*", ?"coco_url": ?"[^"]*", ?"height": ?\d+, ?"width": ?\d+, ?"date_captured": ?"([^"]*)", ?"flickr_url": ?"[^"]*", ?"id": ?(\d+)\}/g;

const kinds = new Map(), licences = new Map(), photos = new Map(), objectIds = new Set(), found = {};
const kind = (id) => kinds.get(id) ?? kinds.set(id, { objects: 0, crowds: 0, small: 0, medium: 0, large: 0, train: 0, val: 0, images: new Set() }).get(id);

async function read(zip, split) {
  const child = spawn("unzip", ["-p", zip, `annotations/instances_${split}2017.json`], { stdio: ["ignore", "pipe", "inherit"] });
  const closed = new Promise((ok, no) => { child.on("close", (c) => (c === 0 ? ok() : no(new Error(`unzip stopped with code ${c}`)))); child.on("error", no); });
  let rest = "", head = "", labels = 0, images = 0, crowds = 0, starts = 0;
  const withObjects = new Set();
  const take = (text) => {
    let end = 0;
    for (const m of text.matchAll(PHOTO)) {
      images++; end = m.index + m[0].length;
      check(!photos.has(+m[3]), "each photo is listed once");
      photos.set(+m[3], { split, licence: +m[1], date: m[2] });
    }
    for (const m of text.matchAll(OBJECT)) {
      labels++; end = Math.max(end, m.index + m[0].length);
      const area = +m[1], k = kind(+m[4]), image = +m[3];
      check(photos.get(image)?.split === split && !objectIds.has(+m[5]), "each object is listed once and belongs to a listed photo");
      objectIds.add(+m[5]);
      k.images.add(image); withObjects.add(image);
      if (m[2] === "1") { k.crowds++; crowds++; continue; } // one label drawn round a crowd or a pile, not one object
      k.objects++; k[split]++;
      k[area < 32 ** 2 ? "small" : area < 96 ** 2 ? "medium" : "large"]++; // COCO's own size limits, in pixels of the mask
    }
    return text.slice(end);
  };
  child.stdout.setEncoding("utf8");
  for await (const chunk of child.stdout) {
    if (head.length < 20000) head += chunk;
    starts += chunk.split('"iscrowd"').length - 1 + ((rest.slice(-8) + chunk.slice(0, 8)).includes('"iscrowd"') ? 1 : 0);
    rest = take(rest + chunk);
  }
  await closed;
  check(starts === labels, `every label was read (${split}: ${starts} in the file, ${labels} read)`);
  const names = JSON.parse(rest.match(/"categories": ?(\[.*?\])/s)[1]);
  for (const c of names) Object.assign(kind(c.id), { name: c.name, group: c.supercategory });
  for (const l of JSON.parse(head.match(/"licenses": ?(\[.*?\])/s)[1])) licences.set(l.id, l);
  found[split] = { objects: labels - crowds, images, crowds, withObjects: withObjects.size };
}

try {
  let zip = process.argv[2];
  if (!zip) {
    const res = await fetch(URL_ZIP, { headers: { "user-agent": "DataHub (datahub.io)" } });
    check(res.ok, `download (${res.status})`);
    zip = join(tmp, "coco.zip");
    await pipeline(Readable.fromWeb(res.body), createWriteStream(zip));
  }
  await read(zip, "val");
  await read(zip, "train");
} finally { rmSync(tmp, { recursive: true, force: true }); }
check(found.train.images === 118287 && found.val.images === 5000, "118,287 training and 5,000 validation photos (118K and 5K on the download page)");
check(kinds.size === 80, "80 kinds of object, as the home page says");

check(found.train.objects + found.val.objects === 886284, "886,284 objects without crowd labels, as the COCO Explorer page says");

const percent = (n, of, d = 1) => (Math.round((10 ** d * 100 * n) / of) / 10 ** d);
const cell = (v) => (/[",\n]/.test(String(v)) ? `"${String(v).replaceAll('"', '""')}"` : v);
const save = (path, table) => writeFileSync(path, [Object.keys(table[0]), ...table.map(Object.values)].map((r) => r.map(cell).join(",")).join("\n") + "\n");
const total = found.train.objects + found.val.objects, allPhotos = photos.size;

const table = [...kinds.values()].sort((a, b) => b.objects - a.objects || (a.name < b.name ? -1 : 1)).map((k) => ({
  object: k.name, group: k.group, objects: k.objects, percent_of_objects: percent(k.objects, total, 2),
  images: k.images.size, percent_of_images: percent(k.images.size, allPhotos, 2),
  small_objects: k.small, medium_objects: k.medium, large_objects: k.large, crowd_labels: k.crowds,
  training_objects: k.train, validation_objects: k.val,
}));
save("data/objects.csv", table);
save("data/most-common.csv", [...table].sort((a, b) => b.images - a.images).slice(0, 12).map((k) => ({ object: k.object, images: k.images, percent_of_images: percent(k.images, allPhotos) })));

const NC = (l) => /NonCommercial/.test(l.name);
const byLicence = [...licences.values()].map((l) => {
  const n = [...photos.values()].filter((p) => p.licence === l.id);
  return { licence: l.name, licence_url: l.url, images: n.length, percent_of_images: percent(n.length, allPhotos), non_commercial_only: NC(l), training_images: n.filter((p) => p.split === "train").length, validation_images: n.filter((p) => p.split === "val").length };
}).sort((a, b) => b.images - a.images);
check(byLicence.reduce((s, l) => s + l.images, 0) === allPhotos, "every photo has a listed licence");
save("data/image-licences.csv", byLicence);

save("data/splits.csv", [["train", "training"], ["val", "validation"]].map(([s, name]) => ({
  split: name, images: found[s].images, images_with_objects: found[s].withObjects, objects: found[s].objects, crowd_labels: found[s].crowds,
})));
const dates = [...photos.values()].map((p) => p.date).sort();
console.log({ ...found, first: dates[0], last: dates.at(-1) });
