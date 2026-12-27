More than 100 of the brain studies here looked inside just one person's head. OpenNeuro is a free public archive of brain imaging studies: MRI, PET, MEG, EEG and intracranial EEG recordings shared by research groups around the world, each dataset with its participants, task descriptions and scanner metadata. Every dataset follows the BIDS standard for organising neuroimaging files, so they can be read with the same tools. It is run by Stanford University's Center for Reproducible Neuroscience. On 13 December 2026 its front page counted 1,974 public datasets covering about 94,000 participants, with about eight new ones a week lately.

![OpenNeuro home page with participant and dataset counts](screenshot.png)

*Screenshot of [openneuro.org](https://openneuro.org/), taken 13 Dec 2026.*

## What it's good for

- Is there an existing fMRI or EEG dataset for a given task, such as a reward or memory task, to test a new analysis method on before collecting data?
- Does a published brain imaging result replicate when the analysis is rerun on the authors' own shared data?

## Getting the data

- Hosted here: [every public dataset](data/datasets.csv) with its date, type, participants and size, and [the number published each year](data/datasets-per-year.csv).
- [Search](https://openneuro.org/search) by modality or keyword; each dataset page, such as [ds000001](https://openneuro.org/datasets/ds000001) (a risk-taking task, about 2.4 GB), lets you browse files and download a version.
- Amazon S3: every public dataset is in the bucket `s3://openneuro.org/`, readable with no account; see the [AWS Open Data registry](https://registry.opendata.aws/openneuro/).
- Git and DataLad: each dataset is a git-annex repository, mirrored read-only on GitHub under [OpenNeuroDatasets](https://github.com/OpenNeuroDatasets) (for example [ds000001](https://github.com/OpenNeuroDatasets/ds000001)); see the [git access guide](https://docs.openneuro.org/git.html).
- The [command-line tool](https://docs.openneuro.org/packages/openneuro-cli.html) and a [GraphQL API](https://docs.openneuro.org/api.html) cover download and metadata search.
- Licence: per the [FAQ](https://docs.openneuro.org/faq.html), all newly published datasets are released under CC0, and so are new versions of earlier ones. Some earlier datasets carry CC BY or PDDL, and a few are share-alike or non-commercial, so check each dataset's licence. Each version has its own DOI; cite the dataset as its authors ask.

## Caveats

- The files hosted here are a snapshot taken on 22 Dec 2026. We don't maintain them: go to the source for updates and corrections. 2026 runs to 22 December, and the 2016 and 2017 counts include older studies moved from its predecessor, OpenfMRI.
- Downloading means agreeing not to try to re-identify or contact participants. The data is de-identified but comes from real people.
- Not every participant is a person: two datasets of September 2026 (ds008807 and ds008811) hold 10,000 computer-generated brains each, out of 115,000 participants in our file.
- Datasets vary widely in size, quality and documentation: they are deposited by individual labs and checked by the BIDS validator, not curated by OpenNeuro.
- Uploads can stay private for up to 36 months (48 with extensions) before becoming public, so a study's data may appear well after its paper.

