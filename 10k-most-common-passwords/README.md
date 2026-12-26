“password” is first, “123456” second and “12345678” third on this list of the 10,000 most common passwords. Mark Burnett, a security consultant, published it in June 2011. He counted how many usernames shared each password, in about 6 million pairs collected from public sources. Four in five of the passwords are shorter than 8 characters. The list is now part of SecLists, a collection of lists for security testers, who use it to find accounts with weak passwords.

![The folder of common password lists in the SecLists repository on GitHub](screenshot.png)

*Screenshot of [github.com/danielmiessler/SecLists](https://github.com/danielmiessler/SecLists/tree/master/Passwords/Common-Credentials), taken 26 Dec 2026.*

## What it's good for

- Is a new password one that attackers will try first? The [US government's password guidance](https://pages.nist.gov/800-63-4/sp800-63b.html) says to check new passwords against a list of common ones.
- How many common passwords does a length rule stop? A minimum of 8 characters rules out four in five of these. The same guidance requires at least 15 characters, or 8 where there is a second check such as a code; only one password here has 15 or more.

## Getting the data

- Hosted here, counts only: [passwords by length](data/lengths.csv) and [kinds of password by place on the list](data/by-rank.csv). We don't host the passwords, because many are sexual or offensive.
- At the source: [the whole list](https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/Common-Credentials/10k-most-common.txt) (a 73 KB text file, one password per line, most common first). The [same folder](https://github.com/danielmiessler/SecLists/tree/master/Passwords/Common-Credentials) has longer and newer lists.
- Licence: SecLists is under the [MIT License](https://github.com/danielmiessler/SecLists/blob/master/LICENSE), copyright Daniel Miessler. Keep that notice if you pass the list on. Credit Mark Burnett for the list too: [his 2011 post](https://web.archive.org/web/2012/http://xato.net/passwords/more-top-worst-passwords/) states no licence.

## Caveats

- Our copy is a snapshot taken on 26 Dec 2026. We don't maintain it: go to the source for updates.
- The sample is skewed. The author [says](https://web.archive.org/web/20121016020743/http://xato.net/passwords/how-i-collect-passwords/) most of the passwords came from adult websites, and that many had been cracked, which favours passwords that are easy to crack.
- The ranking is from 2011, from passwords collected since 1998, so it says little about what people choose today.
- There are no capital letters, because the author turned everything into lowercase before counting. Compare passwords in lowercase, or “Password” will get through.
- The file has 10,001 passwords. Someone added “66668888” in September 2026, at line 1,898, so its place there is not a measured rank. Everything else matches the 2011 list, in the same order.
- The file gives the order but not how many people used each password, so our counts are of different passwords, not of people. The author's 2011 post also links to a version with frequencies.
- A few entries are errors from the collecting, such as `&amp;` and `films+pic+galeries`.
- The words and names near the top are English, so the list will miss many passwords common in other languages.
