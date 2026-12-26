// The numbers quoted on the page, worked out from the source's own file. We host no copy of it.
// Run from the entry folder: node scripts/facts.mjs. Needs Node 18+.
const res = await fetch("https://cdn.httparchive.org/reports/bytesTotal.json", { headers: { "user-agent": "DataHub (datahub.io)" } });
if (!res.ok) throw new Error(`fetch failed: ${res.status}`);
const all = (await res.json()).map((r) => ({ date: r.date.replaceAll("_", "-"), device: r.client, p10_kb: r.p10, median_kb: r.p50, p90_kb: r.p90 })).sort((a, b) => (a.date < b.date ? -1 : 1));
console.log("rows", all.length);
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
