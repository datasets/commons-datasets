// The numbers quoted on the page, from data/. Run from the entry folder: node scripts/facts.mjs
import { readFileSync } from "node:fs";
const [h, ...r] = readFileSync("data/page-weight.csv", "utf8").trim().split("\n").map((l) => l.split(","));
const all = r.map((c) => Object.fromEntries(c.map((v, i) => [h[i], isNaN(v) ? v : +v])));
const S = { desktop: all.filter((x) => x.device === "desktop"), mobile: all.filter((x) => x.device === "mobile") };
const at = (d, t) => S[d].find((x) => x.date === t);
for (const d of ["desktop", "mobile"]) {
  const s = S[d], a = s[0], z = s.at(-1), top = [...s].sort((x, y) => y.median_kb - x.median_kb)[0];
  console.log(d, s.length, "crawls | first", a.date, a.median_kb, "| last", z.date, z.median_kb, "| times", (z.median_kb / a.median_kb).toFixed(2), "| peak", top.date, top.median_kb, "| last vs peak", (100 * (z.median_kb / top.median_kb - 1)).toFixed(1) + "%");
  console.log("  over 90th pct, last:", z.p90_kb, "under 10th:", z.p10_kb, "| first p90", a.p90_kb, "times", (z.p90_kb / a.p90_kb).toFixed(1));
  s.forEach((x, i) => { const p = s[i - 1]; if (!p) return; const c = x.median_kb / p.median_kb - 1, days = (Date.parse(x.date) - Date.parse(p.date)) / 864e5; if (Math.abs(c) > 0.075) console.log("  jump", p.date, "to", x.date, p.median_kb, x.median_kb, (100 * c).toFixed(0) + "%"); if (days > 40) console.log("  gap", p.date, "to", x.date, days, "days"); });
}
for (const t of ["2011-06-01", "2016-07-01", "2018-12-01", "2026-11-01", "2026-12-01"]) if (at("mobile", t)) console.log("mobile as share of desktop", t, (at("mobile", t).median_kb / at("desktop", t).median_kb).toFixed(2));
console.log("mobile heavier than desktop in", S.mobile.filter((m) => at("desktop", m.date)?.median_kb < m.median_kb).map((m) => m.date).join(" "));
// The desktop rise without the steps at changes to the test or the list: multiply the changes between all the other runs.
// CHANGES: every date in the source's changelog.json, and legacy news.php for November 2011 and April 2012.
// MORE: other runs where pages_tested jumped, and August 2017, when the median came back after its fall in May 2017 (no change is recorded for it).
const CHANGES = ["2011-11-01", "2012-03-15", "2012-04-01", "2012-05-01", "2012-07-01", "2012-09-01", "2012-10-01", "2013-03-19", "2013-06-24", "2013-11-15", "2016-03-01", "2017-01-01", "2017-05-01", "2017-06-01", "2018-07-01", "2018-12-15", "2020-08-01", "2022-05-01", "2022-06-01", "2023-01-01", "2024-08-01", "2024-10-01", "2026-12-01"];
const MORE = ["2011-12-01", "2014-12-01", "2015-04-15", "2017-08-01", "2020-03-01", "2022-07-01", "2022-08-01"];
const D = S.desktop;
for (const [what, dates] of [["recorded changes", CHANGES], ["those and other jumps", [...CHANGES, ...MORE]]]) {
  const skip = new Set(dates.map((c) => D.findIndex((x) => x.date >= c)));
  console.log("desktop rise without", what, `(${skip.size} runs): times`, D.reduce((p, x, k) => (k === 0 || skip.has(k) ? p : p * (x.median_kb / D[k - 1].median_kb)), 1).toFixed(2));
}
for (const d of ["desktop", "mobile"]) {
  const may = at(d, "2026-05-01"), nov = at(d, "2026-11-01"), dec = at(d, "2026-12-01"), jan = at(d, "2019-01-01");
  const pct = (a, b, k = "median_kb") => (100 * (b[k] / a[k] - 1)).toFixed(1) + "%";
  console.log(d, "May to Nov 2026", pct(may, nov), "| Nov to Dec", pct(nov, dec), "| Jan 2019 to Nov 2026", pct(jan, nov), "| p90 Nov, Dec", nov.p90_kb, dec.p90_kb);
  console.log("  pages tested: first", S[d][0].pages_tested, "| 15 Dec 2018", at(d, "2018-12-15").pages_tested, "| Jan 2019", jan.pages_tested, "| Dec 2026", dec.pages_tested);
}
console.log("Oct 2012 desktop step", (100 * (at("desktop", "2012-10-01").median_kb / at("desktop", "2012-09-15").median_kb - 1)).toFixed(1) + "%");
