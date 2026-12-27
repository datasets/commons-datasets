Japan's official food tables include sparrow, whale, frog and tinned bee larvae. The Standard Tables of Food Composition in Japan are the government's reference figures for what Japanese foods contain, used for school meals, hospital diets, food labels and nutrition research. The current version, the eighth edition as expanded in 2023, gives energy and about 50 nutrients per 100 g for 2,538 foods in 18 groups, from cereals and fish to ready-made dishes. Separate tables add amino acids, fatty acids and carbohydrates. The Ministry of Education, Culture, Sports, Science and Technology (MEXT) publishes them, and reissued the data files with corrections on 27 March 2026.

![MEXT page for the Standard Tables of Food Composition in Japan, 2023 expansion](screenshot.png)

*Screenshot of [the MEXT page for the 2023 tables](https://www.mext.go.jp/a_menu/syokuhinseibun/mext_00001.html), taken 13 Dec 2026.*

## What it's good for

- How much salt, protein or vitamin D is in 100 g of miso, natto or grilled mackerel?
- How do traditional Japanese foods compare with their nearest equivalents in another country's food tables?

## Getting the data

- Hosted here: [the main table](data/food-composition.csv) (2,538 foods, 0.6 MB), with English names for the columns in the schema, and [salt in the 19 foods on the chart](data/salt-in-familiar-foods.csv).
- Excel files from the [MEXT page](https://www.mext.go.jp/a_menu/syokuhinseibun/mext_00001.html), no account needed: the [main table](https://www.mext.go.jp/content/20260327-mxt_kagsei-mext-000029402_02.xlsx) (1.9 MB, one sheet for all foods plus one per food group), the amino acid tables (four files, for example [table 1](https://www.mext.go.jp/content/20260327-mxt_kagsei-mext-000029402_04.xlsx)), the fatty acid tables (three files, for example [table 1](https://www.mext.go.jp/content/20260327-mxt_kagsei-mext-000029402_09.xlsx)), the [carbohydrate table](https://www.mext.go.jp/content/20260327-mxt_kagsei-mext-000029402_13.xlsx) and its two annexes, and a [list of corrections](https://www.mext.go.jp/content/20260327-mxt_kagsei-mext-000029402_16.xlsx). The methods and notes are in the accompanying [PDF report](https://www.mext.go.jp/content/20260327-mxt_kagsei-mext-000029402_0001.pdf) (5 MB).
- A flat copy of the main table, made by an independent maintainer: one [CSV](https://github.com/w918968-sudo/jp-food-and-prefecture-data/releases/download/v2026.11/jp-food-composition-2023-8th-edition.csv) row per food (2,538 rows, 57 columns, 0.6 MB). The corrections are applied, most trace and estimated values keep their markers and not-measured values become empty cells, and the build script and a data dictionary are in the [GitHub repository](https://github.com/w918968-sudo/jp-food-and-prefecture-data).
- Licence: MEXT's [website terms](https://www.mext.go.jp/b_menu/1351168.htm) follow Japan's Public Data License 1.0, which MEXT says is compatible with CC BY 4.0: reuse is allowed with attribution. The flat CSV is released under CC BY 4.0.

## Caveats

- The files hosted here are a snapshot taken on 23 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- Our main table is the flat CSV with about 940 cells restored from the ministry's workbook: estimated traces had lost their brackets, and nine figures were blank. We also restored three food names that the flat CSV cuts short (the two mayonnaises and the low-calorie mayonnaise-type dressing, foods 17042, 17043 and 17118). It leaves out the index number, the remarks and two marker columns.
- The files are in Japanese: food names and column headings, though each nutrient column in the Excel files also carries its international INFOODS code. MEXT's [English pages](https://www.mext.go.jp/en/policy/science_technology/policy/title01/detail01/1374030.htm) stop at the 2015 seventh edition.
- Values are marked "Tr" for trace, "-" for not measured (blank in the CSVs) and in brackets when estimated. Reading these as zero or as missing changes totals, so decide how to treat them before adding anything up.

