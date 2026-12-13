AI Science Tracker is a catalogue of scientific results that were reached with the help of AI, from protein structures and new antibiotics to materials, climate models and mathematics. Each record links to the original paper, preprint or announcement and says what the AI did, what was tested and what is still unknown. On 12 December 2026 it held about 5,700 results published between 2020 and December 2026, more than half of them in medicine. The catalogue is run by Marcello Pichini and is updated daily.

![AI Science Tracker dataset and download page](screenshot.png)

*Screenshot of [aisciencetracker.org/dataset.html](https://aisciencetracker.org/dataset.html), taken 13 Dec 2026.*

## What it's good for

- In which fields have AI-assisted results been tested directly or checked independently, rather than only on benchmarks or past data?
- How many AI-assisted results in chemistry or materials science have reached peer review, compared with preprints and press releases?

## Getting the data

- Current files, updated daily, from the [GitHub repository](https://github.com/marcello-pichini/ai-science-tracker): [discoveries.csv](https://raw.githubusercontent.com/marcello-pichini/ai-science-tracker/main/data/discoveries.csv) (about 10 MB) and [discoveries.json](https://raw.githubusercontent.com/marcello-pichini/ai-science-tracker/main/data/discoveries.json) (about 12 MB). One row per result, with title, summary, field, AI method, organisation, source links, dates, publication status, test type and 1 to 5 scores for impact, validation and novelty.
- A citable snapshot is on [Zenodo](https://doi.org/10.5281/zenodo.24748543) (2 December 2026, about 5,400 records), and the same files are mirrored on [Hugging Face](https://huggingface.co/datasets/marcello-pichini/ai-science-tracker).
- The [dataset page](https://aisciencetracker.org/dataset.html) lists the other collections (AI models, open problems, software vulnerabilities) and a read-only API.
- Licence: the discoveries catalogue is CC BY 4.0. Some other components on the site carry different terms, including a non-commercial benchmark file.

## Caveats

- The entries are drafted and reviewed by AI models, and new entries now get a second model checking the draft against its source; older ones may have been checked differently ([methodology](https://aisciencetracker.org/methodology.html)). The tracker does not repeat experiments: figures are as the sources report them.
- Coverage leans to recent work: about 2,200 of the records were published in 2026, against about 370 in 2020. Every current record was added between 11 November and 12 December 2026, so counts by year say more about the catalogue than about science.
- The scores and test types are the catalogue's own judgements. Most records (about 3,600) rest on retrospective or benchmark tests; fewer than 200 have a prospective or independent check.

