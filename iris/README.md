You can spot a setosa iris with a ruler: no petal is over 2 cm, and no other iris here has one under 3. Iris is probably the most used practice dataset there is: 150 flowers, 50 from each of three species, with four measurements apiece. R. A. Fisher published it in 1936, using flowers measured by Edgar Anderson, to show how measurements can tell species apart. It joined the UCI repository in 1988 and is still a standard first example in statistics and machine learning courses.

![Iris on the UCI Machine Learning Repository](screenshot.png)

*Screenshot of [archive.ics.uci.edu/dataset/53/iris](https://archive.ics.uci.edu/dataset/53/iris), taken 22 Dec 2026.*

## What it's good for

- A first classifier: how well can you predict species from four numbers?
- Testing a plotting or clustering tool on data everyone recognises.

## Getting the data

- Hosted here: [iris.csv](data/iris.csv) (4 KB). We added a header row and shortened the species names (Iris-setosa became Setosa).
- [Original files from UCI](https://archive.ics.uci.edu/static/public/53/iris.zip).
- Already built into R (`iris`) and scikit-learn (`load_iris`).
- Licence: [CC BY 4.0](https://archive.ics.uci.edu/dataset/53/iris). Cite: Fisher, R. (1936). Iris. UCI Machine Learning Repository, [doi.org/10.24432/C56C76](https://doi.org/10.24432/C56C76).

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- UCI's copy differs from Fisher's paper in two flowers, rows 35 and 38, as its own notes say. We kept UCI's values, so results can differ slightly from R and scikit-learn, which use the corrected ones.
- For something less worn, try [Palmer Penguins](https://datahub.io/commons/palmer-penguins).
