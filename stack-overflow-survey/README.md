Stack Overflow is a site where programmers ask and answer questions. Every year it asks its readers what they use, what they earn and what they think. We counted two things that change fast: the languages people use and whether they use AI.

![Stack Overflow Developer Survey home page](screenshot.png)

*Screenshot of [survey.stackoverflow.co](https://survey.stackoverflow.co/), taken 23 Dec 2026.*

## What it's good for

- Which languages are growing and which are fading?
- How fast did AI tools spread among programmers?

## Getting the data

- Hosted here: [languages by year](data/languages.csv), [AI use by year](data/ai-use.csv) and [the size of the survey](data/people.csv). They are our own counts.
- At the source: [every answer of every year since 2011](https://github.com/StackExchange/Survey), 80 to 200 MB a year since 2018.
- For questions asked on the site, see [Stack Overflow questions](https://datahub.io/core/stack-overflow-questions) in our Core datasets.
- Licence: the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/). Credit Stack Overflow and share changed versions under the same licence.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- People choose to take part, and they come mostly through Stack Overflow. They are not a fair sample of all programmers.
- The survey has shrunk from 99,000 people in 2018 to 31,000 in 2026, and only 14,000 of those answered on languages. Part of any change may come from who still answers.
- The AI question had the answers yes and no in 2023 and 2024, and daily to rarely in 2025. In 2026 it became a list of kinds of tool used in your job, and we count anyone who picked at least one.
- The language question changed in 2025: a yes or no question now comes first. That year almost every language jumps, Python from 51% to 58%, so part of the rise may come from the form.
- Stack Overflow itself gives Python 58% in 2026, because it also counts people who ticked another part of the question.
- A language missing in some year was not on the list that year. Spelling varies too, such as Matlab and MATLAB.
- Names of languages change. The shells and PowerShell are one answer in 2019 and 2020 and apart from 2021, and PowerShell was not on the list in 2018. HTML and CSS were apart in 2018.
