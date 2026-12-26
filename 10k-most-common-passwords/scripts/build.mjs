// 10,000 most common passwords (SecLists): counts by length and by kind of character. The passwords themselves are not saved here.
// Run from the entry folder: node scripts/build.mjs [path to the list]. Needs Node 18+.
// Source: https://github.com/danielmiessler/SecLists/blob/master/Passwords/Common-Credentials/10k-most-common.txt
// Retrieved: 2026-12-26 (the version of 8 Sep 2026, fixed below so the counts can be redone)
// Terms: "MIT License. Copyright (c) 2018 Daniel Miessler. Permission is hereby granted, free of charge, to any person obtaining a copy ..."
//        https://github.com/danielmiessler/SecLists/blob/master/LICENSE
// Origin: Mark Burnett, "10,000 Top Passwords", 20 Jun 2011; the post states no licence.
//        https://web.archive.org/web/2012/http://xato.net/passwords/more-top-worst-passwords/
import { readFileSync, writeFileSync } from "node:fs";

const URL_LIST = "https://raw.githubusercontent.com/danielmiessler/SecLists/913b327317496d062bcc7cace524aaad8a693be2/Passwords/Common-Credentials/10k-most-common.txt";
let text;
if (process.argv[2]) text = readFileSync(process.argv[2], "utf8");
else {
  const res = await fetch(URL_LIST, { headers: { "user-agent": "DataHub (datahub.io)" } });
  if (!res.ok) throw new Error(`fetch failed: ${res.status}`);
  text = await res.text();
}
const check = (ok, what) => { if (!ok) throw new Error(`check failed: ${what}`); };
const list = text.replace(/\n$/, "").split("\n");
check(list.length === 10001 && new Set(list).size === 10001, "10,001 different passwords");
check(list.every((p) => /^[\x21-\x7e]+$/.test(p) && !/[A-Z]/.test(p)), "plain characters, no capitals, no spaces");

const count = (items, test) => items.filter(test).length;
const percent = (n, of) => Math.round((1000 * n) / of) / 10;
const save = (path, rows) => writeFileSync(path, [Object.keys(rows[0]), ...rows.map(Object.values)].map((r) => r.join(",")).join("\n") + "\n");

const groups = [4, 5, 6, 7, 8, 9, 10, 11].map((n) => [`${n} characters`, (p) => p.length === n]);
groups.push(["12 or more", (p) => p.length >= 12]);
const lengths = groups.map(([length, test]) => ({
  length, passwords: count(list, test), percent: percent(count(list, test), list.length), shorter_than_8: parseInt(length) < 8,
}));
check(lengths.reduce((s, r) => s + r.passwords, 0) === list.length, "every password is in one length group");
save("data/lengths.csv", lengths);

save("data/by-rank.csv", [["First 100", 100], ["First 1000", 1000], ["Whole list", list.length]].map(([part, n]) => {
  const top = list.slice(0, n);
  const row = {
    part_of_list: part, passwords: n, shorter_than_8: count(top, (p) => p.length < 8),
    letters_only: count(top, (p) => /^[a-z]+$/.test(p)), digits_only: count(top, (p) => /^[0-9]+$/.test(p)),
    letters_and_digits: count(top, (p) => /^[a-z0-9]+$/.test(p) && /[a-z]/.test(p) && /[0-9]/.test(p)),
    with_symbol: count(top, (p) => /[^a-z0-9]/.test(p)),
  };
  check(row.letters_only + row.digits_only + row.letters_and_digits + row.with_symbol === n, "every password is one kind");
  return row;
}));
