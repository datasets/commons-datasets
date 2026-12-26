// The numbers quoted on the page, computed from data/.
import { readFileSync } from "node:fs";
import { parse } from "csv-parse/sync";
const load = (f) => parse(readFileSync(new URL(`../data/${f}`, import.meta.url)), { columns: true, cast: (v, c) => (c.header || isNaN(v) ? v : Number(v)) });
const cap = load("capacity-by-country.csv");
const world = load("world-by-year.csv");
const cy = load("country-by-year.csv");
const sum = (rows, k) => rows.reduce((a, r) => a + r[k], 0);
for (const k of Object.keys(cap[0]).slice(1)) {
  const t = sum(cap, k), top = [...cap].sort((a, b) => b[k] - a[k]).slice(0, 6);
  console.log(k, t, top.map((r) => `${r.country} ${r[k]} (${((100 * r[k]) / t).toFixed(1)}%)`).join("; "), "| countries >0:", cap.filter((r) => r[k] > 0).length);
}
const dev = (r) => r.announced_mw + r.pre_permit_mw + r.permitted_mw + r.construction_mw;
console.log("development total", sum(cap.map((r) => ({ d: dev(r) })), "d"), "countries", cap.filter((r) => dev(r) > 0).length);
console.log(world.map((r) => `${r.year} +${r.opened_gw} -${r.retired_gw} net ${(r.opened_gw - r.retired_gw).toFixed(1)} china ${r.opened_china_gw} rest ${r.opened_rest_gw}`).join("\n"));
console.log("sum opened", sum(world, "opened_gw"), "retired", sum(world, "retired_gw"), "china", sum(world, "opened_china_gw"));
for (const c of ["United States", "China", "India", "United Kingdom", "Germany"]) { const x = cy.filter((r) => r.country === c); console.log(c, "opened", sum(x, "opened_mw"), "retired", sum(x, "retired_mw"), "retired 2025", x.at(-1).retired_mw); }
