Out of 126,000 words, nothing rhymes with orange, purple or month. This dictionary writes out how words and names are said in American English, as a string of 39 sounds. The word "data", for example, is D EY1 T AH0, where the numbers mark the stress. Carnegie Mellon University built it for speech recognition, and it now sits behind rhyme finders, syllable counters and speech software.

![The dictionary on GitHub](screenshot.png)

*Screenshot of [github.com/cmusphinx/cmudict](https://github.com/cmusphinx/cmudict), taken 23 Dec 2026.*

## What it's good for

- Which words rhyme, and how many syllables does a word have?
- How do English sounds differ from English spelling?

## Getting the data

- Hosted here: [the dictionary](data/dictionary.csv) (5 MB) as a table, and [the 39 sounds](data/sounds.csv). We added counts of syllables and the stress pattern.
- At the source: [the text file on GitHub](https://github.com/cmusphinx/cmudict), one pronunciation per line.
- Licence: a [BSD licence](LICENSE) from Carnegie Mellon University. You can reuse and change it if you keep the notice.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It covers American English only.
- Many entries are surnames and place names. Carnegie Mellon warns that some entries hold errors.
- A word with several pronunciations has one row for each. Use version 1 to count words once.
- We left out the short notes that a few entries carry, such as where a name comes from.
