// The numbers quoted on the page, from the two CSVs. Run from the entry folder: node scripts/facts.mjs
import { readFileSync } from "node:fs";
const read = (f) => { const [h, ...r] = readFileSync(f, "utf8").trim().split("\n").map((l) => l.split(",")); return r.map((c) => Object.fromEntries(c.map((v, i) => [h[i], v]))); };
const pc = (a, b) => `${a} of ${b} = ${(100 * a / b).toFixed(1)}%`;
for (const r of read("data/by-rank.csv")) for (const k of ["shorter_than_8", "letters_only", "digits_only", "letters_and_digits", "with_symbol"]) console.log(r.part_of_list, k, pc(+r[k], +r.passwords));
for (const r of read("data/lengths.csv")) console.log("length", r.length, r.passwords, r.percent + "%");
