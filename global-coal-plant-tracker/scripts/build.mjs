// Source: https://globalenergymonitor.org/projects/global-coal-plant-tracker/ (summary tables, public Google Sheets linked there)
// Release: July 2026. Retrieved: 2026-12-27.
// Licence: the dataset's download form reads "Creative Commons Attribution 4.0 International (CC BY 4.0)" (https://globalenergymonitor.org/creative-commons-license).
// Citation asked for: "Global Coal Plant Tracker, Global Energy Monitor, July 2026 release."
// Run:  npm ci --prefix scripts && node scripts/build.mjs [--raw <dir>] [--offline]
//   --raw <dir>  keep the downloaded sheets in <dir> (they are not committed)
//   --offline    build from the sheets already in <dir>
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { parse } from "csv-parse/sync";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2);
const offline = args.includes("--offline");
const rawDir = args.includes("--raw") ? args[args.indexOf("--raw") + 1] : null;
if (offline && !rawDir) throw new Error("--offline needs --raw <dir>");

const SHEETS = {
  "by-country": "1_6AkrRZOn3ZXhSV9O6tZnX-m7aJsfG9HiQ_iEqBkbW8",
  "new-by-year": "1j35F0WrRJ9dbIJhtRkm8fvPw0Vsf-JV6G95u7gT-DDw",
  "retired-by-year": "1t3gO35bzcVI8ekq9318jBUq6nd7UADcut4gY3vjHZMM",
};
const RELEASE = "updated July 2026";

async function sheet(name) {
  let text;
  if (offline) text = readFileSync(join(rawDir, `${name}.csv`), "utf8");
  else {
    const url = `https://docs.google.com/spreadsheets/d/${SHEETS[name]}/export?format=csv`;
    const res = await fetch(url, { headers: { "user-agent": "DataHub (datahub.io)" }, signal: AbortSignal.timeout(60000) });
    if (!res.ok || !res.headers.get("content-type")?.startsWith("text/csv")) throw new Error(`fetch failed: ${name} ${res.status}`);
    text = await res.text();
    if (rawDir) { mkdirSync(rawDir, { recursive: true }); writeFileSync(join(rawDir, `${name}.csv`), text); }
    await new Promise((r) => setTimeout(r, 1000));
  }
  const rows = parse(text, { relax_column_count: true });
  if (!rows.slice(0, 8).some((r) => r[0].includes(RELEASE))) throw new Error(`${name}: not the ${RELEASE} release; check the release, citation and page text`);
  if (!rows.some((r) => r[0] === "Unit of measurement: Megawatts (MW)")) throw new Error(`${name}: unit is no longer MW`);
  const at = rows.findIndex((r) => r[0] === "Country/Area");
  if (at < 0) throw new Error(`${name}: header row not found`);
  const header = rows[at];
  const body = rows.slice(at + 1);
  const end = body.findIndex((r) => r[0] === "TOTAL");
  if (end < 0) throw new Error(`${name}: TOTAL row not found`);
  const num = (s) => {
    const n = Number(s.replaceAll(",", ""));
    if (s === "" || !Number.isFinite(n)) throw new Error(`${name}: not a number: "${s}"`);
    return n;
  };
  const read = (r) => Object.fromEntries(header.slice(1).map((h, i) => [h, num(r[i + 1])]));
  const countries = new Map(body.slice(0, end).map((r) => [r[0], read(r)]));
  if (countries.size !== end) throw new Error(`${name}: repeated country`);
  const total = read(body[end]);
  // cells are rounded to whole MW as shown, so sums may differ from the source total by rounding
  for (const h of header.slice(1)) {
    const sum = [...countries.values()].reduce((a, c) => a + c[h], 0);
    if (Math.abs(sum - total[h]) > countries.size / 2 + 1) throw new Error(`${name}: ${h} countries sum to ${sum}, TOTAL says ${total[h]}`);
  }
  return { header, countries, total };
}

const STATUS = [
  ["Announced", "announced_mw"], ["Pre-permit", "pre_permit_mw"], ["Permitted", "permitted_mw"],
  ["Construction", "construction_mw"], ["Shelved", "shelved_mw"], ["Cancelled (since 2010)", "cancelled_since_2010_mw"],
  ["Operating", "operating_mw"], ["Mothballed", "mothballed_mw"], ["Retired (since 2000)", "retired_since_2000_mw"],
];
const YEARS = Array.from({ length: 26 }, (_, i) => String(2000 + i));

const status = await sheet("by-country");
const opened = await sheet("new-by-year");
const retired = await sheet("retired-by-year");
for (const [h] of STATUS) if (!status.header.includes(h)) throw new Error(`by-country: column ${h} is gone`);
const names = [...status.countries.keys()].sort((a, b) => a.localeCompare(b, "en"));
for (const s of [opened, retired]) {
  for (const y of [...YEARS, "H1 2026"]) if (!s.header.includes(y)) throw new Error(`year column ${y} is gone`);
  for (const n of s.countries.keys()) if (!status.countries.has(n)) throw new Error(`country only in a year sheet: ${n}`);
  if (s.countries.size !== names.length) throw new Error("the sheets list different countries");
}

// a change of unit or a truncated table would still add up to its own TOTAL, so check the size too
const sane = (what, v, lo, hi) => { if (v < lo || v > hi) throw new Error(`${what} is ${v} MW, outside ${lo} to ${hi}: check the unit and the sheet`); };
sane("world operating capacity", status.total["Operating"], 1.5e6, 3e6);
sane("world capacity opened 2000-2025", YEARS.reduce((a, y) => a + opened.total[y], 0), 1.5e6, 3e6);
sane("world capacity retired 2000-2025", YEARS.reduce((a, y) => a + retired.total[y], 0), 4e5, 1.5e6);
const csv = (rows) => rows.map((r) => r.map((v) => (/[",\n]/.test(String(v)) ? `"${String(v).replaceAll('"', '""')}"` : v)).join(",")).join("\n") + "\n";
const out = (file, rows) => writeFileSync(join(root, "data", file), csv(rows));
mkdirSync(join(root, "data"), { recursive: true });
out("capacity-by-country.csv", [["country", ...STATUS.map((s) => s[1])], ...names.map((n) => [n, ...STATUS.map(([h]) => status.countries.get(n)[h])])]);
out("country-by-year.csv", [["country", "year", "opened_mw", "retired_mw"], ...names.flatMap((n) => YEARS.map((y) => [n, y, opened.countries.get(n)[y], retired.countries.get(n)[y]]))]);
// world totals are the source's own TOTAL rows, in GW; China is the source's country row
const gw = (mw) => (mw / 1000).toFixed(1);
out("world-by-year.csv", [["year", "opened_gw", "retired_gw", "opened_china_gw", "opened_rest_gw"], ...YEARS.map((y) => {
  const china = opened.countries.get("China")[y];
  return [y, gw(opened.total[y]), gw(retired.total[y]), gw(china), gw(opened.total[y] - china)];
})]);
console.log(`ok: ${names.length} countries, ${YEARS.length} years`);
