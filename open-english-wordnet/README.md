WordNet is a dictionary built for computers. It sorts English words by meaning and links each meaning to others: a dog is a kind of animal, and a wheel is part of a car. Princeton University started it in the 1980s. Volunteers now keep it going as Open English WordNet and put out a new edition each year.

![Open English WordNet home page](screenshot.png)

*Screenshot of [en-word.net](https://en-word.net/), taken 23 Dec 2026.*

## What it's good for

- Which words have the most meanings, and are they short everyday verbs?
- Which words can be a noun and a verb?

## Getting the data

- Hosted here: [every word](data/words.csv) (2.7 MB), [the 100 with the most meanings](data/most-meanings.csv), [what the top 20 mean](data/meanings-of-the-top-20.csv) and [meanings by subject](data/meanings-by-subject.csv). The counts are ours.
- At the source: [the full 2026 edition](https://github.com/globalwordnet/english-wordnet/releases/tag/2026-edition), with every definition, example and link between words.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the [WordNet licence](WNDB_License.txt) for the parts from Princeton, which must stay with every copy. Credit both ([full notice](LICENSE.md)).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- WordNet splits meanings finely. Another dictionary would give other counts and maybe another winner.
- The list has phrases too, such as names of species. It leaves out most names of people and places: those are in a larger edition, 2026+, at the source. Small words such as "the" and "of" are missing, because it covers only nouns, verbs, adjectives and adverbs.
- Words that differ only by a capital letter are counted apart.
- The source counts 136,000 words, because it counts a word again for each part of speech.
