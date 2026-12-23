In the school year 2005 to 2006, Paulo Cortez and Alice Silva of the University of Minho asked pupils at two schools in Portugal about their homes and habits, and matched the answers to their marks. They wanted to see whether a school could spot who might fail. It is now widely used for learning statistics. The pupils are not named.

![The dataset page at the UCI repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu](https://archive.ics.uci.edu/dataset/320/student+performance), taken 23 Dec 2026.*

## What it's good for

- Which facts about a pupil go with good or bad grades?
- Practise telling a link from a cause.

## Getting the data

- Hosted here: [every pupil](data/pupils.csv) (0.2 MB), and average grades by [weekend drinking](data/grade-by-weekend-drinking.csv) and [past failures](data/grade-by-past-failures.csv).
- At the source: [the UCI repository](https://archive.ics.uci.edu/dataset/320/student+performance), with the two files as first published, short codes and notes. We wrote the codes out in words and joined the files.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Cortez (2008), [doi.org/10.24432/C5TG7T](https://doi.org/10.24432/C5TG7T).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- It is two schools in one year, so it does not speak for Portugal, or for today.
- About 380 pupils are in both subjects. Look at one subject at a time, or you count them twice.
- Pupils answered about themselves, and may not have been frank about drinking. The survey only named the ends of its scales, "very low" and "very high". The words for 2 to 4 in our table are ours.
- The link with drinking shows in Portuguese and not clearly in maths.
- Of 788 pupils who answered, 111 were left out because their answers could not be matched to their marks.
- The notes at the source say that 4 stands for many past failures, but the files only go up to 3.
- A final grade of 0 may mean that the pupil dropped out and not that they did the exam badly.
- The first two grades nearly give away the last one. Leave them out if you want to predict grades from the rest.
