Players of Google's drawing game doodled 340,000 snowmen but only 114,000 pandas. In Quick, Draw! you are given a word and a computer tries to guess it while you sketch. Google has shared 50 million of the drawings, of 345 things from aircraft carriers to zigzags. Each keeps its strokes in the order they were made, the player's country and whether the computer got it.

![Google's page for browsing the drawings](screenshot.png)

*Screenshot of [quickdraw.withgoogle.com/data](https://quickdraw.withgoogle.com/data), taken 1 Jan 2027.*

## What it's good for

- Teach a program to recognise sketches: it is small, fun and harder than handwritten digits.
- Do people in different countries draw a house, a plug or a circle the same way?

## Getting the data

- Hosted here: [drawings of each word](data/drawings-by-word.csv), a count only.
- At the source: [the dataset's page on GitHub](https://github.com/googlecreativelab/quickdraw-dataset) explains the formats. Simplified drawings are 24 GB as one file per word; there are also raw strokes with timings, a compact binary form and 28 by 28 pixel bitmaps. Each word is its own file, so you can take just a few.
- [Browse the drawings](https://quickdraw.withgoogle.com/data) without downloading anything.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Google.

## Caveats

- Our copy is a snapshot taken on 1 Jan 2027. We don't maintain it: go to the source for updates and corrections.
- The game picks the word, so a high count doesn't show what people like to draw.
- Drawings were checked by people, but Google warns that some may still be inappropriate.
- Every word has at least 113,000 drawings, and the commonest has three times that. Take equal samples to train a model.
