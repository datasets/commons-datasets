Bank of Scotland has more than 3,500 codes in this file, almost one in ten of all of them, while most companies have just one. A BIC, often called a SWIFT code, says where to send money. An LEI says which legal company you are dealing with. This file joins the two: 38,851 pairs in December 2026. SWIFT, which hands out the BICs, works out the matches.

![The BIC-to-LEI download page at GLEIF](screenshot.png)

*Screenshot of [gleif.org](https://www.gleif.org/en/lei-data/lei-mapping/download-bic-to-lei-relationship-files), taken 1 Jan 2027.*

## What it's good for

- Which company is behind the SWIFT code on an invoice?
- Join payment data to company records: the LEI opens up names, addresses and parent companies in GLEIF's free database.

## Getting the data

- At the source: [the December 2026 file](https://mapping.gleif.org/api/v2/bic-lei/b612d7d6-b795-46a0-bdb4-33774c4bf8be/download) (366 KB zipped CSV), and [every month](https://www.gleif.org/en/lei-data/lei-mapping/download-bic-to-lei-relationship-files) on the download page. There are two columns, LEI and BIC.
- To turn an LEI into a name, look it up with [GLEIF's free API](https://www.gleif.org/en/lei-data/gleif-api).
- Terms: the [licence agreement](https://www.gleif.org/lei-data/lei-mapping/download-bic-to-lei-relationship-files/2017-12-21_annex-2_bic-to-lei-mapping-table-license-agreement_final.pdf) allows use "for any purpose whatsoever", business included, as long as every copy carries SWIFT's copyright notice. It is not a standard open licence, so we link to the file and don't host it.

## Caveats

- It is not a full list of BICs: codes with no LEI are left out. Some banks, mostly British, list a code for every branch; many list only the head office (ending XXX).
- It has no names or addresses, only the two codes.
- One company can have many codes: 1,160 of the 19,534 companies have more than one. A few codes match two companies.
- Old pairs are removed, so keep earlier files if you need history.
- Opening the CSV straight in Excel can spoil some LEIs. GLEIF's page has a guide to importing it.
