Psychic, bingo caller and astronaut are all official EU job titles. ESCO is the European Commission's multilingual dictionary of jobs and skills. Version 1.2.1, last updated on 10 December 2025, lists [3,039 occupations and 13,939 skills](https://esco.ec.europa.eu/en/about-esco/what-esco) in 28 languages: all the official EU languages plus Icelandic, Norwegian, Ukrainian and Arabic. Each occupation has a preferred title and a description in every language, alternative titles in many of them, and links to the skills it needs. Alternative titles are what make it a synonym list: "specialist nurse" has 13 in English, from "vascular nurse" to "diabetes nurse" ([API record](https://ec.europa.eu/esco/api/resource/occupation?uri=http://data.europa.eu/esco/occupation/18e14e61-495b-44cc-a7c6-df4c625934ba&language=en&selectedVersion=v1.2.1), checked 23 Dec 2026). It is run by the Commission's Directorate-General for Employment, Social Affairs and Inclusion and EU countries use its codes for the CVs and vacancies they send to the [EURES](https://esco.ec.europa.eu/en/about-esco/faq) job-matching portal.

![ESCO download page](screenshot.png)

*Screenshot of [esco.ec.europa.eu/en/use-esco/download](https://esco.ec.europa.eu/en/use-esco/download), taken 9 Dec 2026.*

## What it's good for

- What are all the names people use for a given job, in English, German or Polish, and which standard occupation do they map to?
- Which skills does an occupation call for, and which other occupations share them?

## Getting the data

- Hosted here: [every occupation with its title in 28 languages](data/occupations.csv) (4 MB) and [occupations by group](data/occupations-by-group.csv). Skills, alternative titles and descriptions are at the source. These files use the ESCO classification of the European Commission; we took codes and titles only, added the group and tidied spaces.
- Download: [esco.ec.europa.eu/en/use-esco/download](https://esco.ec.europa.eu/en/use-esco/download). Free and no account, but you pick a package (version, content, language, format), accept a privacy statement and give an email address, and a download link is sent to you. Formats: CSV and ODS per language, or RDF, TTL, XML and JSON-LD for all languages at once. Past versions back to v1.0.3 and change ("delta") files between versions are also offered.
- A per-language CSV package holds [19 files](https://esco.ec.europa.eu/en/structure-esco-downloadable-datasets), among them `occupations`, `skills`, `occupationSkillRelations` and `ISCOGroups`. Relations between concepts are by URI, so they are the same in every language.
- API: the [ESCO web-service API](https://esco.ec.europa.eu/en/use-esco/use-esco-services-api/esco-web-service-api) returns JSON with no key, for example [occupation search](https://ec.europa.eu/esco/api/search?type=occupation&language=en&selectedVersion=v1.2.1). A downloadable local version of the API is offered too.
- Licence: under the Commission's reuse decision [2011/833/EU](https://esco.ec.europa.eu/en/about-esco/faq), ESCO may be used and reused for any purpose free of charge. Credit it ("This service uses the ESCO classification of the European Commission.") and say if you have changed it.

## Caveats

- The files hosted here are a snapshot taken on 23 Dec 2026. We don't maintain them: go to the source for updates and corrections.
- About 1,200 of the 3,039 occupations are narrower versions of another one on the list, such as 3D animator under animator. Our counts by group include both levels.
- Without `selectedVersion`, the API answers from v1.0 and reports 2,942 occupations; pass `selectedVersion=v1.2.1` to get the current 3,039.
- Each occupation maps to exactly one ISCO-08 code, which gives the top four levels of the hierarchy. ESCO occupations sit below that and are finer than most national codes.
- Translations are not all equally complete, and alternative titles vary in number from language to language: the "specialist nurse" record has 13 in English, 51 in German and none in Czech or Arabic.

