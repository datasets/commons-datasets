Many scientific journals are free to read because the author's university pays a fee for each article, and few people outside the library know how much. OpenAPC collects the actual bills: €570 million paid by 490 universities, research institutes and funders, mostly in Europe, for 274,000 articles. Bielefeld University Library in Germany runs it.

![The OpenAPC repository on GitHub](screenshot.png)

*Screenshot of [github.com/OpenAPC/openapc-de](https://github.com/OpenAPC/openapc-de), taken 22 Dec 2026.*

## What it's good for

- What does it really cost to publish in a given journal, as opposed to the listed price?
- How do average fees differ between publishers?

## Getting the data

- Hosted here: fees [by year](data/fees-by-year.csv) and [by publisher](data/fees-by-publisher.csv).
- At the source: [every payment as CSV](https://raw.githubusercontent.com/OpenAPC/openapc-de/master/data/apc_de.csv) (68 MB), [the repository](https://github.com/OpenAPC/openapc-de) and [charts you can explore](https://treemaps.openapc.net/).
- Licence: [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/). Our tables carry the same licence.

## Caveats

- Our copy is a snapshot taken on 22 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Universities report by choice, and different ones report each year. Part of a rise can be a change in who reports or which journals they use.
- Articles published under deals with publishers are kept in a [separate file](https://github.com/OpenAPC/openapc-de/tree/master/data/transformative_agreements) and not counted here, even the 25,000 billed one by one (€60 million). So the publisher table understates Springer Nature, Wiley and Elsevier, which have the biggest deals.
- The publisher table leaves out publishers with fewer than 100 articles.
- Fees are what was paid, converted to euros where needed, and include tax and any discount, with a few exceptions. They are not adjusted for inflation.
- 2025 is still filling up, and 2026 has too few reports to chart.
