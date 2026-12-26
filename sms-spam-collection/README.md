In 5,574 real text messages, published in 2011, some words turn up only in spam: “claim” is in 108 of the 747 spam texts and in none of the 4,827 genuine ones. “Prize” is the same, in 84 and none, and so are “won” (73) and “guaranteed” (50). No single word is enough, though: most spam has neither. Two researchers, Tiago Almeida and José María Gómez Hidalgo, put the collection together from four earlier sources, and each message is marked spam or genuine. It is a common first exercise in filtering spam.

![The SMS Spam Collection page at the UCI Machine Learning Repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/228/sms+spam+collection), taken 26 Dec 2026.*

## What it's good for

- Can a simple program tell spam from genuine texts, and which words help it most?
- How many genuine messages does a filter block by mistake, when only 13% of the messages are spam?

## Getting the data

- Hosted here, counts only: [messages by length](data/lengths.csv), [common words](data/words.csv) and [spam and genuine in brief](data/spam-and-genuine.csv). We don't host the messages, because some hold people's names and phone numbers.
- At the source: [all the messages](https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip) (a 199 KB zip). Inside is a readme and one text file, a message per line: `ham` (genuine) or `spam`, a tab, then the text.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit: Almeida, T. & Hidalgo, J. (2011). SMS Spam Collection. UCI Machine Learning Repository. [doi.org/10.24432/C5CC84](https://doi.org/10.24432/C5CC84). The authors also ask you to cite their 2011 paper, “Contributions to the study of SMS spam filtering: new collection and results”, and to tell them if you use the messages.

## Caveats

- Our copy is a snapshot taken on 26 Dec 2026. We don't maintain it: go to the source for updates.
- Spam and genuine texts come from different places. Most spam (425 texts) was copied from a British complaints website, and most genuine texts (3,375) came from volunteers in Singapore, mainly students. A filter may partly learn the difference between the two groups of people.
- Numbers in at least 214 genuine texts were replaced by `<#>` before publication, but not in spam. So “has a phone number” looks like a better clue than it is.
- 403 messages are exact repeats of another. Remove them before you split the data for testing, or the same text ends up on both sides.
- Read the file with quote marks switched off (`quoting=3` in pandas). Otherwise pandas joins some lines and gives 5,572 messages, not 5,574.
- UCI's Python package, `ucimlrepo`, cannot load this dataset. Download the zip.
- The messages are old: where a spam text gives a date, it is mostly 2003 or 2004. Some are rude or sexual.
- About 260 messages are longer than 160 characters, the most a single text holds. Phones send those as several joined texts.
- The raw file writes `<`, `>` and `&` as `&lt;`, `&gt;` and `&amp;`. We turned them back before counting lengths.
