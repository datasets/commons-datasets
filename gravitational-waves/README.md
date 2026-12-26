When two black holes or neutron stars spiral into each other, they shake space itself, and the ripples reach Earth as gravitational waves. LIGO in the United States caught the first on 14 September 2015. Together with Virgo in Italy, it has now caught nearly 500. This is the list they keep with KAGRA in Japan, taken from the Gravitational Wave Open Science Center. It runs to November 2025, when the detectors were switched off for upgrades.

![The catalogue page at the Gravitational Wave Open Science Center](screenshot.png)

*Screenshot of [gwosc.org](https://gwosc.org/eventapi/html/GWTC/), taken 23 Dec 2026.*

## What it's good for

- How heavy are the black holes that collide, and how far away are they?
- How much faster do discoveries come as the detectors get better?

## Getting the data

- Hosted here: [every signal](data/signals.csv) (0.1 MB) and [the running total](data/signals-so-far.csv).
- At the source: [the catalogue](https://gwosc.org/eventapi/html/GWTC/), also as [CSV](https://gwosc.org/eventapi/csv/GWTC/) and JSON, with error margins for each number. The [strain data](https://gwosc.org/data/), the recordings themselves, are there too.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the Gravitational Wave Open Science Center and follow its [guidelines](https://gwosc.org/acknowledgement/).

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Some signals are likely but not certain: the catalogue takes those with at least a 50% chance of being real. About 160 have a chance below 90%. Ten of the eleven found up to 2017 have no such figure.
- We left out two signals that the online list still has, GW230630_070659 and GW250210_123213. The scientists checked both and judged them to be noise ([the first](https://arxiv.org/abs/2508.18082), [the second](https://arxiv.org/abs/2612.23563)).
- 140 signals have no masses in the catalogue. The scientists work them out only for signals that noise alone would imitate less than once a year, and all but one of the 140 miss that mark.
- We left out the error margins, which are wide for many masses and distances, and the figures for chirp mass and spin. Take them from the source for any analysis.
