In 2010 the webcomic xkcd showed its readers random colours and asked them to type a name for each. In more than 200,000 sessions, people named over five million colours. Randall Munroe, who draws the comic, worked out the most common names and the shade each one usually meant, and gave the list away. It is now built into software such as Matplotlib, where `xkcd:sky blue` is a valid colour.

![The xkcd colour list](screenshot.png)

*Screenshot of [xkcd.com/color/rgb](https://xkcd.com/color/rgb/), taken 23 Dec 2026.*

## What it's good for

- What would most people call this colour, or what shade do they mean by "teal"?
- Which parts of the colour range have many names, and which have few?

## Getting the data

- Hosted here: [all 949 colours](data/colors.csv) and [colour words in the names](data/words-in-names.csv).
- At the source: [the list as text](https://xkcd.com/color/rgb.txt), [the list with swatches](https://xkcd.com/color/rgb/) and [the write-up of the results](https://blog.xkcd.com/2010/05/03/color-survey-results/), which links to the raw survey answers.
- Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/), as stated on the first line of the file.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- A few names are rude: people typed what they liked.
- The people who answered were xkcd readers, writing in English, each on their own screen. Screens show colours differently.
- The page says 954 colours, but the file has 949: five odd names were taken out.
- The author merged "gray" into "grey" and left out names for skin colours.
- Hue means little for greys: a tiny difference in the code moves them round the wheel.
