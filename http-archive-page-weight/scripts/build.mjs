// HTTP Archive page weight: size of home pages on desktop and mobile, one row per crawl and device.
// Run from the entry folder: node scripts/build.mjs [saved bytesTotal.json] [saved numUrls.json]. Needs Node 18+.
// Source: https://cdn.httparchive.org/reports/bytesTotal.json (the file behind https://httparchive.org/reports/page-weight)
//     and https://cdn.httparchive.org/reports/numUrls.json (how many home pages each run tested)
// Retrieved: 2026-12-26
// Terms: no formal data licence. A core maintainer, 2026-09-21: "We're happy (and encourage!) people to use the data and attribution
// is appreciated, but not required. [...] for the aggregate stats that the HTTP Archive produces we're happy for it to be re-used."
// https://discuss.httparchive.org/t/licence-and-preferred-attribution-for-technology-report-data/3117/2
import { readFileSync, writeFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";

const load = async (name, saved) => {
  let bytes;
  if (saved) bytes = readFileSync(saved);
  else {
    const res = await fetch(`https://cdn.httparchive.org/reports/${name}.json`, { headers: { "user-agent": "DataHub (datahub.io)" }, signal: AbortSignal.timeout(30000) });
    if (!res.ok) throw new Error(`fetch failed: ${name} ${res.status}`);
    bytes = Buffer.from(await res.arrayBuffer());
  }
  if (bytes[0] === 0x1f && bytes[1] === 0x8b) bytes = gunzipSync(bytes); // curl can save the file still compressed
  return JSON.parse(bytes.toString("utf8"));
};
const raw = await load("bytesTotal", process.argv[2]);
const tested = new Map((await load("numUrls", process.argv[3])).map((r) => [r.date + r.client, r.urls]));

const check = (ok, what) => { if (!ok) throw new Error(`check failed: ${what}`); };
const P = ["p10", "p25", "p50", "p75", "p90"];
const rows = raw.map((r) => {
  const date = String(r.date).replaceAll("_", "-");
  check(/^\d{4}-\d\d-\d\d$/.test(date) && Date.parse(date) === Number(r.timestamp), `date and timestamp agree (${r.date})`);
  check(r.client === "desktop" || r.client === "mobile", `client is desktop or mobile (${r.client})`);
  check(P.every((p) => typeof r[p] === "number" && r[p] > 0), `every size is a number (${r.date} ${r.client})`);
  check(P.every((p, i) => i === 0 || r[P[i - 1]] <= r[p]), `sizes rise from p10 to p90 (${r.date} ${r.client})`);
  const pages = tested.get(r.date + r.client);
  check(Number.isInteger(pages) && pages > 0, `a count of pages tested (${r.date} ${r.client})`);
  return { date, device: r.client, pages_tested: pages, ...Object.fromEntries(P.map((p) => [p === "p50" ? "median_kb" : `${p}_kb`, r[p]])) };
}).sort((a, b) => (a.date + a.device < b.date + b.device ? -1 : 1));

check(rows.length >= 557, `no fewer rows than on 26 Dec 2026 (557), found ${rows.length}`);
check(new Set(rows.map((r) => r.date + r.device)).size === rows.length, "one row per crawl and device");
const at = (date, device) => rows.find((r) => r.date === date && r.device === device)?.median_kb;
check(at("2010-11-15", "desktop") === 467.7 && at("2011-05-16", "mobile") === 144.84, "first medians are unchanged, in kilobytes");
const last = at(rows.at(-1).date, "desktop");
check(last > 1500 && last < 8000, `latest desktop median is plausible (${last})`);

writeFileSync("data/page-weight.csv", [Object.keys(rows[0]), ...rows.map(Object.values)].map((r) => r.join(",")).join("\n") + "\n");
console.log(`${rows.length} rows, ${rows[0].date} to ${rows.at(-1).date}`);
