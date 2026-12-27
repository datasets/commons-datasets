A black garden ant queen can live as long as a lion: 28 years. AnAge covers 4,645 species and gives a maximum lifespan for about 4,100 of them, along with body weight, age at maturity, litter size and how reliable each record is. The oldest animal with an accepted record is a clam, the ocean quahog, at 507 years. The human entry is 122.5 years. The Human Ageing Genomic Resources group, led by João Pedro de Magalhães, runs it; the current build dates from July 2023.

![AnAge entry for the bowhead whale](screenshot.png)

*Screenshot of the [AnAge entry for the bowhead whale](https://genomics.senescence.info/species/entry.php?species=Balaena_mysticetus), taken 22 Dec 2026.*

## What it's good for

- Which animals live much longer than their size suggests? (Naked mole-rats reach 31 years; house mice, four.)
- Do species that mature late also live long?

## Getting the data

- Hosted here: [all species](data/anage.csv) (670 KB) and [the 15 in the chart](data/longest-lived-animals.csv).
- [Original file](https://genomics.senescence.info/species/dataset.zip), tab-separated, with reference numbers.
- [Browse by species](https://genomics.senescence.info/species/).
- Licence: [CC BY 3.0](https://genomics.senescence.info/legal.html). Cite de Magalhães et al. (2024), *Nucleic Acids Research* 52 (D1): D900–D908.

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Maximum lifespan is a record, not an average, and some are estimates with wide error, the Greenland shark's among them.
- The chart leaves out two sponges listed at 1,550 and 15,000 years, because AnAge marks both records as questionable. They are still in the full table, so filter on `data_quality`. The table also holds a few plants, fungi and a bacterium, such as the bristlecone pine at 5,062 years.
- The source file has seven more columns, among them growth and mortality rates and reference numbers.
- Well-studied species have better records, so a short lifespan may only mean few animals were followed.
