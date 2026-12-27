OpenMercantil turns the notices in Spain's official company gazette, the Boletín Oficial del Registro Mercantil (BORME), into structured records for about 2.5 million companies, with daily editions from 2009 up to 24 Dec 2026. Each record pulls out the company name, tax ID (CIF) where known, province, sector and registry acts such as incorporations, appointments, capital increases and insolvencies. It is an independent aggregator, not the Registro Mercantil or the BOE, and its records carry no legal weight. One free file lists 10,000 companies with many registry acts, from 25 each up to about 1,600 for Ibercaja Banco. It is not a true top 10,000: Banco Santander, with about 2,500 acts on [its own page](https://openmercantil.es/empresa/banco-santander-sa), is missing.

![The OpenMercantil downloads page, listing sample files and the top 10,000 companies file under CC BY 4.0](screenshot.png)

*Screenshot of [openmercantil.es/descargas](https://openmercantil.es/descargas), taken 18 Dec 2026.*

## What it's good for

- Which companies have just been set up in a province or sector, and who was appointed to run them?
- Who sits on the boards of a group of related companies, and when did they join or leave?

## Getting the data

- Two free files need no registration: a [list of 10,000 companies](https://openmercantil.es/descargas/company_top.json) ranked by number of registry acts, with some of the largest missing (JSON, about 2.4 MB: name, CIF, province, sector, act count, first and last appearance) and a [sample of 50 new incorporations](https://openmercantil.es/assets/samples/muestra_nuevas_50.json). As of 26 Dec 2026 both still download from these links, but the [downloads page](https://openmercantil.es/descargas) no longer lists them: it now offers only an example file of three made-up companies for free, and says its samples of real companies by date are under review.
- The [REST API](https://openmercantil.es/api) covers search, company records, daily BORME summaries, officers, public contracts and grants, described in an [OpenAPI file](https://openmercantil.es/openapi.json) with about 120 paths. Free use without a key is limited to 60 requests a minute and 200 a day per IP address; paid plans raise the limits. There are also RSS feeds of new companies for each province and an MCP server.
- There is no free bulk download of all companies. As of 26 Dec 2026 the downloads page sells lists of real companies as CSV on paid plans, in selections of up to 500 companies.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as stated on the downloads page and in the [terms of use](https://openmercantil.es/terminos-de-uso), citing BOE/BORME as the source and OpenMercantil as the intermediary. The API's machine-readable metadata say the BORME data follow the BOE's [reuse conditions](https://www.boe.es/informacion/aviso_legal/index.php), with the credit "Basado en datos de la Agencia Estatal Boletín Oficial del Estado".

## Caveats

- Records are extracted automatically from the gazette's PDFs and XML. OpenMercantil [reports](https://openmercantil.es/metodologia) accuracy above 98% for tax IDs, 96% for company names and 92% for act types; check anything important against the original notice, whose BORME identifier each record keeps.
- The terms forbid presenting the data as an official source and building commercial profiles of individuals, under EU data protection law.
- The site carries ads and sells paid plans alongside the free tier.
- The official gazette itself is free from the BOE at [boe.es/diario_borme](https://www.boe.es/diario_borme/).
