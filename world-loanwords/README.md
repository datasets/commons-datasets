Languages take words from each other all the time: English has "skirt" from Norse and "mountain" from French. Between 2004 and 2008 a group led by Martin Haspelmath and Uri Tadmor asked experts on 41 languages to go through a shared list of 1,460 meanings and say which words were borrowed, how sure they were and when it happened.

![The home page of the World Loanword Database](screenshot.png)

*Screenshot of [wold.clld.org](https://wold.clld.org/), taken 23 Dec 2026.*

## What it's good for

- Which kinds of words does a language keep, and which does it borrow?
- Which languages have been under most pressure from their neighbours?

## Getting the data

- Hosted here: [every word](data/words.csv) (5 MB), [the share borrowed by language](data/borrowed-by-language.csv) and [by subject](data/borrowed-by-field.csv).
- At the source: [the World Loanword Database](https://wold.clld.org/) also names the language each word came from. The [files we used](https://github.com/lexibank/wold) are from the Lexibank project.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the Lexibank files, which we used. The website itself gives CC BY 3.0 Germany. Cite Haspelmath, Martin and Tadmor, Uri (eds) 2009, World Loanword Database. If you use one language only, cite its own author.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The 41 languages were picked to be varied and are not a sample of all languages. One, Old High German, is dead.
- Only Dutch has a word for every one of the 1,460 meanings; the others have gaps, and some have extra meanings of their own.
- The words are for everyday meanings. In a full dictionary the share borrowed would be different, and for English a good deal higher.
- A word counts as borrowed at any time in its known history, so a language with a long written record can show more.
- A word with two meanings has two rows in the list of words. The shares by language count it once and those by subject count it for each meaning.
- We count "clearly borrowed" and "probably borrowed". The other three steps count as not borrowed. The website gives each word part of a point by how sure the expert was, so its shares differ from ours, from three points lower to six points higher.
