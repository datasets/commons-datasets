The US drug register lists nearly twice as many unapproved homeopathic products as approved new drugs. The National Drug Code (NDC) Directory is the US Food and Drug Administration's register of drugs that companies have listed for sale in the United States, each identified by a three-part National Drug Code for labeler, product and package. The file of 9 December 2026 holds 117,259 finished drug products and 220,061 package codes from 7,871 labelers, covering prescription and over-the-counter drugs, approved and unapproved, plus repackaged and relabeled ones ([FDA](https://www.fda.gov/drugs/drug-approvals-and-databases/national-drug-code-directory)). For each product it gives brand and generic names, active ingredients and strengths, dosage form, route, marketing category and application number, pharmacological class and DEA schedule. FDA rebuilds it every day.

![FDA National Drug Code Directory page](screenshot.png)

*Screenshot of [the NDC Directory page on fda.gov](https://www.fda.gov/drugs/drug-approvals-and-databases/national-drug-code-directory), taken 9 Dec 2026.*

## What it's good for

- What is the drug behind an NDC on a pharmacy claim or a pill bottle, who sells it, and in what strengths and pack sizes?
- How many companies sell a given ingredient, such as metformin or tirzepatide, and how many of those products are generics?

## Getting the data

- Bulk files, no account needed, linked from the [NDC Directory page](https://www.fda.gov/drugs/drug-approvals-and-databases/national-drug-code-directory): [finished drugs](https://www.accessdata.fda.gov/cder/ndctext.zip) (about 11 MB zipped; tab-separated `product.txt` and `package.txt`, 71 MB unzipped), the same as an "Excel version" ([ndcxls.zip](https://www.accessdata.fda.gov/cder/ndcxls.zip)), [unfinished drugs](https://www.accessdata.fda.gov/cder/ndc_unfinished.zip) such as bulk active ingredients (3.5 MB), [compounded drugs](https://www.accessdata.fda.gov/cder/compounders_ndc_directory.zip) (0.6 MB) and [excluded drugs](https://www.accessdata.fda.gov/cder/ndc_excluded.zip) (32 MB), the listings that were discontinued, inactivated or allowed to lapse. Columns are explained on the [product](https://www.fda.gov/drugs/drug-approvals-and-databases/ndc-product-file-definitions) and [package](https://www.fda.gov/drugs/drug-approvals-and-databases/ndc-package-file-definitions) definition pages.
- API: [openFDA /drug/ndc](https://open.fda.gov/apis/drug/ndc/) serves 138,906 records (117,246 finished and 21,660 unfinished, updated 8 Dec 2026) as JSON, with RxNorm codes (RxCUIs) added by openFDA. No key is needed for up to 1,000 requests a day; a free key raises that to 120,000. The whole set is also a [27 MB JSON download](https://download.open.fda.gov/drug/ndc/drug-ndc-0001-of-0001.json.zip).
- Web search: [NDC Directory search](https://www.accessdata.fda.gov/scripts/cder/ndc/).
- Cached here: [`data/products-by-marketing-category.csv`](data/products-by-marketing-category.csv), the number of finished products under each marketing category, counted from the 9 Dec 2026 `product.txt`. Generics approved through abbreviated applications (ANDAs) are 51,000, or 44%; over-the-counter monograph drugs 37,000; unapproved homeopathic products 13,000; new-drug applications (NDAs) 7,400; and biologics 4,100.
- Licence: US government work in the public domain; openFDA dedicates its data under [CC0 1.0](https://open.fda.gov/license/).
- Related: the National Library of Medicine's [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/docs/rxnormfiles.html) gives normalised names for clinical drugs and maps NDCs to them. Its prescribable-content subset needs no licence; the full monthly release needs a free UMLS licence.

## Caveats

- A listing is not an approval. FDA says the labeler is responsible for each entry, it does not verify them, and an NDC does not mean a product is FDA-approved or covered by Medicare or Medicaid.
- The directory is not complete: it leaves out animal drugs, blood products, drugs made under contract and drugs sold only inside kits. It shows only products currently on the market, so for discontinued codes use the excluded file.
- One drug has many NDCs, one per labeler, product and pack size, so count by ingredient or by RxNorm concept, not by code. FDA has adopted a uniform 12-digit NDC format that takes effect on 7 March 2033.

