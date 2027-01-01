More than a third of the women's names in this list end in an *a*. Only one in a hundred of the men's do. That makes it a neat first exercise in teaching a computer to guess, and a neat lesson in where guessing fails: 365 names, from Abbey to Wynn, are on both lists. Mark Kantrowitz put the lists together in 1991 and last changed them in 1994.

![The folder with the name lists at Carnegie Mellon](screenshot.png)

*Screenshot of [cs.cmu.edu](https://www.cs.cmu.edu/afs/cs/project/ai-repository/ai/areas/nlp/corpora/names/), taken 1 Jan 2027.*

## What it's good for

- How well can you tell whether a name is a man's or a woman's from its last letter alone?
- Fill a test database or a game with believable names.

## Getting the data

- At the source, plain text with one name per line: [female](https://www.cs.cmu.edu/afs/cs/project/ai-repository/ai/areas/nlp/corpora/names/female.txt) (5,000), [male](https://www.cs.cmu.edu/afs/cs/project/ai-repository/ai/areas/nlp/corpora/names/male.txt) (2,943) and [pets](https://www.cs.cmu.edu/afs/cs/project/ai-repository/ai/areas/nlp/corpora/names/pet.txt) (18, including Garfield and Snoopy).
- Terms: the [README](https://www.cs.cmu.edu/afs/cs/project/ai-repository/ai/areas/nlp/corpora/names/readme.txt) says "you may use the lists of names for any purpose, so long as credit is given in any published work". Copies must include the README. The lists are not in the public domain, so we link to them.

## Caveats

- It doesn't say how common a name is. Aamir and John count the same.
- The lists are from the early 1990s. For popularity by year, use official baby name records.
- Skip the lines at the top that start with `#`.
- A name doesn't tell you someone's gender. Don't use the lists to label real people.
