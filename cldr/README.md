Unicode CLDR is the data behind how phones, browsers and operating systems show dates, times, numbers, currencies, units, plurals and alphabetical order in each language. [CLDR 49](https://cldr.unicode.org/downloads/cldr-49), released on 22 October 2026, covers 185 languages: 100 at Modern level (enough for a full user interface), 12 at Moderate and 73 at Basic, counting each base language and script once. With regional variants, the JSON edition holds 657 locales. It is built by native speakers and companies through the Unicode Consortium, and has been released once or twice a year since CLDR 1.0 in December 2003 ([downloads](https://cldr.unicode.org/index/downloads)).

![CLDR releases and downloads page](screenshot.png)

*Screenshot of [cldr.unicode.org/index/downloads](https://cldr.unicode.org/index/downloads), taken 9 Dec 2026.*

## What it's good for

- What are the names of every country, language and currency in, say, Swahili or Bengali?
- How many plural forms does a language have (one in Japanese, six in Arabic), and which numbers take which form?

## Getting the data

- XML (LDML): [cldr-common-49.zip](https://unicode.org/Public/cldr/49/cldr-common-49.zip), about 36 MB, from [unicode.org/Public/cldr/49](https://unicode.org/Public/cldr/49/). From CLDR 49 it holds only locales at Basic level or above; those below are in a separate [cldr-exemplars-delta-49.zip](https://unicode.org/Public/cldr/49/cldr-exemplars-delta-49.zip) (about 37 MB).
- JSON: [cldr-49.0.0-json-full.zip](https://github.com/unicode-org/cldr-json/releases/download/49.0.0/cldr-49.0.0-json-full.zip), about 76 MB, from [unicode-org/cldr-json](https://github.com/unicode-org/cldr-json), also published as npm packages such as `cldr-core`.
- Source and history: [unicode-org/cldr](https://github.com/unicode-org/cldr) on GitHub, with a tag for every release. The [downloads page](https://cldr.unicode.org/index/downloads) lists each version with its release note and charts.
- Licence: the [Unicode License v3](https://www.unicode.org/license.txt), a permissive open licence. Use, copy, change and sell freely, as long as the copyright and permission notice goes with the copies or their documentation ([terms of use](https://www.unicode.org/copyright.html)).

## Caveats

- Coverage is uneven. Many locales sit at Basic level, enough to pick a language from a menu but not to format a whole interface, and the bar for Modern rises each release, so locales without active contributors can drop a level (nine did in CLDR 49).
- Most people use CLDR through a library rather than the raw files: ICU (C, C++, Java, Rust), Babel (Python) and the operating system's own APIs.
- The spec was renamed in CLDR 49: CLDR now stands for "Common Locale Data & Rules", and UTS #35 follows.

