In the 1980s doctors at hospitals in Cleveland, Budapest, Long Beach, Zurich and Basel recorded the same tests for patients who might have heart disease, then checked their arteries. The aim was to see whether simple tests could tell who was ill. The result has been used to teach statistics and machine learning ever since, mostly with only the 303 patients from Cleveland. This has all 920, with the number codes written out.

**The names for chest pain are the wrong way round in the original notes, and in the popular copies that use them.** The notes say that code 1 is typical angina and code 4 is no symptoms. But a longer version of the same files records whether the pain was behind the breastbone, came with effort and went with rest. Of the 352 patients outside Cleveland with code 4, 335 have all three signs, and of the 23 with code 1 only one does. Codes 2 and 3 mostly come with one and two signs. The exercise test, which is in our file, points the same way: it brought on pain in 59% of patients with code 4 and 12% with code 1. A [paper from November 2026](https://arxiv.org/abs/2611.33248), not yet reviewed, comes to the same view for all the hospitals. For Cleveland, where the three signs are blank, it rests on a match with a table in the 1986 study. So we name the codes the other way round, and keep the code in its own column.

![The dataset page at the UCI repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/45/heart+disease), taken 23 Dec 2026.*

## What it's good for

- Learn to predict a yes or no from medical tests.
- See how one wrong label can lead many studies astray.

## Getting the data

- Hosted here: [every patient](data/patients.csv) (0.1 MB) and [heart disease by chest pain](data/disease-by-chest-pain.csv).
- At the source: [the UCI repository](https://archive.ics.uci.edu/dataset/45/heart+disease), with four files (Zurich and Basel share one), a longer version with 76 columns, and notes. The long file for Cleveland is damaged.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Janosi, Steinbrunn, Pfisterer and Detrano (1989), [doi.org/10.24432/C52P4X](https://doi.org/10.24432/C52P4X). The authors ask you to name them: Andras Janosi (Budapest), William Steinbrunn (Zurich), Matthias Pfisterer (Basel) and Robert Detrano (Long Beach and Cleveland).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- This is for learning. It is small and 40 years old, and not a guide to anyone's health.
- These are people who had been sent for heart tests, and 79% are men. They do not stand for the public.
- The hospitals differ a lot: 36% of patients in Budapest had heart disease and 93% in Switzerland. Take the hospital into account.
- Outside Cleveland many tests are blank, above all the count of vessels. The source has cholesterol as 0 for all patients in Switzerland and some in Long Beach. We made those blank, along with one blood pressure of 0.
- Copies that use the names from the original notes will not match ours: "asymptomatic" there is typical angina here.
- The short file for Budapest only says whether there was disease. We took the grade from 0 to 4 from the long file. Two pairs of rows are the same in every column.
