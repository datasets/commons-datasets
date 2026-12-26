// The numbers quoted on the page, from data/. Run from the entry folder: node scripts/facts.mjs
import { readFileSync } from "node:fs";
const read = (f) => { const [h, ...r] = readFileSync(`data/${f}.csv`, "utf8").trim().split("\n").map((l) => l.split(",")); return r.map((c) => Object.fromEntries(c.map((v, i) => [h[i], isNaN(v) ? v : +v]))); };
const [spam, genuine] = read("spam-and-genuine"), L = read("lengths"), W = read("words");
const sum = (k, f) => L.filter(f).reduce((s, b) => s + b[k], 0);
console.log("messages", spam.messages + genuine.messages, "spam share", (spam.messages / (spam.messages + genuine.messages)).toFixed(3));
console.log("repeats", spam.messages - spam.different_messages + genuine.messages - genuine.different_messages);
console.log("medians", spam.median_length_characters, genuine.median_length_characters, (spam.median_length_characters / genuine.median_length_characters).toFixed(2));
for (const k of ["spam", "genuine"]) {
  const n = { spam, genuine }[k].messages, share = (f) => `${sum(k + "_messages", f)} = ${(100 * sum(k + "_messages", f) / n).toFixed(1)}%`;
  console.log(k, "141-160:", share((b) => b.length_from >= 141 && b.length_to <= 160), "| to 60:", share((b) => b.length_to <= 60), "| over 160:", share((b) => b.length_from > 160), "| over 250:", share((b) => b.length_from > 250));
}
console.log("long number:", spam.messages_with_long_number, (100 * spam.messages_with_long_number / spam.messages).toFixed(1) + "%", genuine.messages_with_long_number, "| masked in genuine:", genuine.messages_with_masked_number);
for (const w of ["claim", "prize", "won", "free", "call"]) console.log(w, JSON.stringify(W.find((x) => x.word === w)));
