// SMS Spam Collection: counts by message length and by word, for spam and genuine texts. The messages themselves are not saved here.
// Run from the entry folder: node scripts/build.mjs [path to the zip]. Needs Node 18+ and `unzip`.
// Source: https://archive.ics.uci.edu/dataset/228/sms+spam+collection
// Retrieved: 2026-12-26
// Terms: "This dataset is licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) license." (the source page above)
// Terms in the readme inside the zip: "The SMS Spam Collection v.1 is provided for free and with no limitations excepting: ..." (copyright, no warranty, no liability)
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const URL_ZIP = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip";
const tmp = mkdtempSync(join(tmpdir(), "sms-"));
let zip = process.argv[2];
if (!zip) {
  const res = await fetch(URL_ZIP, { headers: { "user-agent": "DataHub (datahub.io)" } });
  if (!res.ok) throw new Error(`fetch failed: ${res.status}`);
  zip = join(tmp, "s.zip");
  writeFileSync(zip, Buffer.from(await res.arrayBuffer()));
}
const raw = execFileSync("unzip", ["-p", zip, "SMSSpamCollection"]).toString("utf8");
rmSync(tmp, { recursive: true });

const check = (ok, what) => { if (!ok) throw new Error(`check failed: ${what}`); };
const decode = (s) => s.replaceAll("&lt;", "<").replaceAll("&gt;", ">").replaceAll("&amp;", "&");
const KIND = { ham: "genuine", spam: "spam" };
const rows = raw.split("\n").filter(Boolean).map((line) => {
  const cells = line.split("\t");
  check(cells.length === 2 && KIND[cells[0]], "each line is a label, a tab and a message");
  return { kind: KIND[cells[0]], text: decode(cells[1]) };
});
const of = (kind) => rows.filter((r) => r.kind === kind).map((r) => r.text);
const texts = { spam: of("spam"), genuine: of("genuine") };
check(texts.spam.length === 747 && texts.genuine.length === 4827, "747 spam and 4,827 genuine, as the source's readme says");

const percent = (n, kind) => Math.round((1000 * n) / texts[kind].length) / 10;
const len = (t) => [...t].length;
const median = (a) => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
const save = (path, table) => writeFileSync(path, [Object.keys(table[0]), ...table.map(Object.values)].map((r) => r.join(",")).join("\n") + "\n");

save("data/spam-and-genuine.csv", ["spam", "genuine"].map((kind) => {
  const t = texts[kind], has = (re) => t.filter((x) => re.test(x)).length;
  return {
    kind, messages: t.length, different_messages: new Set(t).size,
    median_length_characters: median(t.map(len)), longest_characters: Math.max(...t.map(len)),
    messages_with_long_number: has(/\d{5,}/), messages_with_masked_number: has(/<#>/),
  };
}));

const longest = Math.max(...rows.map((r) => len(r.text))), bins = [];
for (let from = 1; from <= longest; from += 10) {
  const n = (kind) => texts[kind].filter((t) => len(t) >= from && len(t) < from + 10).length;
  const spam = n("spam"), genuine = n("genuine");
  bins.push({ length_from: from, length_to: from + 9, length_middle: from + 4.5, spam_messages: spam, genuine_messages: genuine, spam_percent: percent(spam, "spam"), genuine_percent: percent(genuine, "genuine") });
}
check(bins.reduce((s, b) => s + b.spam_messages + b.genuine_messages, 0) === rows.length, "every message is in one length group");
save("data/lengths.csv", bins);

const words = {};
for (const { kind, text } of rows) for (const w of new Set(text.toLowerCase().match(/[a-z]+(?:'[a-z]+)?/g) ?? [])) (words[w] ??= { spam: 0, genuine: 0 })[kind]++;
save("data/words.csv", Object.entries(words)
  .filter(([w, n]) => w.length >= 3 && (n.spam / texts.spam.length >= 0.05 || n.genuine / texts.genuine.length >= 0.05))
  .sort(([a, m], [b, n]) => n.spam - m.spam || (a < b ? -1 : 1))
  .map(([word, n]) => ({ word, spam_messages: n.spam, genuine_messages: n.genuine, spam_percent: percent(n.spam, "spam"), genuine_percent: percent(n.genuine, "genuine") })));
