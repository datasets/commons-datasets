Machines beat people at this reading test, 90.9 to 86.8. SQuAD, the Stanford Question Answering Dataset, is a set of reading comprehension questions that crowdworkers wrote about Wikipedia paragraphs, where each answer is a span of text copied from the paragraph. Version 1.1 ([Rajpurkar et al., 2016](https://arxiv.org/abs/1606.05250)) has 98,169 public questions; version 2.0 ([Rajpurkar, Jia and Liang, 2018](https://arxiv.org/abs/1806.03822)) keeps 92,749 of them and adds 49,443 questions that have no answer in the text, written to look as if they do, for 142,192 in all (counted from the [official files](https://rajpurkar.github.io/SQuAD-explorer/) on 9 Dec 2026). It became one of the standard benchmarks for machine reading: the top model on the SQuAD 2.0 leaderboard scores 90.9 exact match against 86.8 for humans.

![SQuAD explorer page with downloads and leaderboard](screenshot.png)

*Screenshot of [rajpurkar.github.io/SQuAD-explorer](https://rajpurkar.github.io/SQuAD-explorer/), taken 9 Dec 2026.*

## What it's good for

- How well does a question-answering model find the answer span in a passage, and does it know when to say there is no answer?
- Which kinds of Wikipedia questions (dates, people, causes) do models still get wrong, using the explorer's per-question model predictions?

## Getting the data

- Official JSON files from the [SQuAD explorer](https://rajpurkar.github.io/SQuAD-explorer/), no account needed: [train-v2.0.json](https://rajpurkar.github.io/SQuAD-explorer/dataset/train-v2.0.json) (42 MB; 130,319 questions, 43,498 unanswerable, from 442 articles) and [dev-v2.0.json](https://rajpurkar.github.io/SQuAD-explorer/dataset/dev-v2.0.json) (4 MB; 11,873 questions, 5,945 unanswerable, from 35 articles). The 1.1 files are still served: [train-v1.1.json](https://rajpurkar.github.io/SQuAD-explorer/dataset/train-v1.1.json) (30 MB; 87,599 questions) and [dev-v1.1.json](https://rajpurkar.github.io/SQuAD-explorer/dataset/dev-v1.1.json) (5 MB; 10,570 questions). Each file nests articles, paragraphs and questions, with answer text and its character offset.
- Hugging Face mirror, as Parquet: [rajpurkar/squad](https://huggingface.co/datasets/rajpurkar/squad) (1.1) and [rajpurkar/squad_v2](https://huggingface.co/datasets/rajpurkar/squad_v2) (2.0), loadable with `datasets.load_dataset("rajpurkar/squad_v2")`. Its `validation` split is the dev set, with the same row counts.
- The evaluation script and a sample predictions file are linked from the explorer page.
- Cached here: [`data/questions-by-version.csv`](data/questions-by-version.csv), question counts by version, answerable or not (training plus dev sets), counted from the four official files on 9 Dec 2026.
- Licence: [CC BY-SA 4.0](http://creativecommons.org/licenses/by-sa/4.0/legalcode), as stated on the explorer page (the passages come from Wikipedia, which uses the same licence). Credit the authors and share derived datasets under the same terms.

## Caveats

- The test sets are hidden. Official test scores come only from submitting a model on CodaLab, following the explorer's submission tutorial.
- The benchmark is saturated: dozens of leaderboard entries beat the human baseline, and the newest of them dates from October 2022.
- The 2.0 dev set covers only 35 of the 48 articles in the 1.1 dev set and adds unanswerable questions, so scores on the two versions are not directly comparable.
- Questions were written while looking at the paragraph, so they often reuse its wording and are easier than questions people ask in the wild.

