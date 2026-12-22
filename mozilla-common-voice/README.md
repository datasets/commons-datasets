Speech recognition works well only in languages with plenty of recorded speech to learn from, and many languages have hardly any that is open to all. Common Voice asks volunteers to read sentences aloud and to check each other's recordings, then releases them for anyone to use. By December 2026 it held 42,500 hours in 296 languages, 29,000 of them checked and accepted. Volunteers can put a small language ahead of a big one: Catalan leads on checked hours, Pashto on hours recorded.

![Common Voice on the Mozilla Data Collective](screenshot.png)

*Screenshot of [Common Voice on the Mozilla Data Collective](https://mozilladatacollective.com/organization/cmfh0j9o10006ns07jq45h7xk), taken 22 Dec 2026.*

## What it's good for

- Is there enough open speech to build voice recognition for your language?
- Training and testing speech models across accents and languages.

## Getting the data

- Hosted here: [hours, clips and speakers by language](data/hours-by-language.csv) (11 KB). No recordings.
- The recordings: [Mozilla Data Collective](https://mozilladatacollective.com/organization/cmfh0j9o10006ns07jq45h7xk), one download per language. You need a free account. All 296 together come to 950 GB.
- Statistics for each release: [cv-dataset on GitHub](https://github.com/common-voice/cv-dataset).
- Licence: the recordings are [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The statistics file is under the [Mozilla Public License 2.0](https://github.com/common-voice/cv-dataset/blob/main/LICENSE).

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Coverage is very uneven: 39 languages have 100 checked hours or more, and 32 have under one.
- These are people reading sentences aloud. Unscripted speech, where people answer open questions, is in a separate Common Voice collection.
- The download terms forbid trying to work out who the speakers are and re-sharing the recordings, and say not to imitate a speaker's voice. Read them before you download.
- We added most of the language names from Unicode's CLDR and from Glottolog.
