METR, a non-profit that tests AI systems, gives AI models software tasks that take people anywhere from seconds to many hours, then works out how long a task each model can finish half the time. Among record-setting models the answer has doubled about every four months since 2023 (METR's 95% range is three and a half to five months). METR added its last model in May 2026 and said in September that it no longer updates the page, so this is the finished series: 26 models released between 2019 and April 2026.

![METR's time horizons page and chart](screenshot.png)

*Screenshot of [metr.org/time-horizons](https://metr.org/time-horizons/), taken 22 Dec 2026.*

## What it's good for

- How fast is AI getting better at long pieces of work?
- How much shorter is the task if you need the AI to succeed four times in five rather than half the time?

## Getting the data

- Hosted here: [every model's time horizon](data/time-horizons.csv) (2 KB).
- At the source: [the original YAML file](https://metr.org/assets/benchmark_results_1_1.yaml), [METR's page](https://metr.org/time-horizons/) and [the analysis code](https://github.com/METR/eval-analysis-public).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit METR.

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- "12 hours" is not how long the AI worked. It is how long the task takes a skilled person new to the project. The AI is usually several times faster.
- The tasks are software engineering, machine learning and cybersecurity, with clear right answers. They say little about other work.
- The ranges are wide, and widest for the two longest. METR calls anything above 16 hours unreliable with its current tasks.
- This is METR's current version, 1.1. It leaves out 14 models METR measured only with its older test, most of them behind the leaders at the time; those are in [the older file](https://metr.org/assets/benchmark_results_1_0.yaml). METR never measured some others, so this is not a full ranking.
- The figures for GPT-2, GPT-3 and GPT-3.5 come from the older test, which gives somewhat different answers.
