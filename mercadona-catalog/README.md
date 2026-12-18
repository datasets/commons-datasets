On 14 December 2026 the online shop of Mercadona, the Spanish supermarket chain, listed about 4,450 products in 26 sections, each with its price, price per kilo or litre, VAT rate, ingredients, allergens and origin. Datania, a Spanish open data project, copies the whole catalogue from the shop's public web API every Monday and publishes it on Hugging Face. Snapshots go back to 10 February 2026, so prices can be compared week by week.

![The datania/mercadona-catalog dataset page on Hugging Face, describing the files](screenshot.png)

*Screenshot of [huggingface.co/datasets/datania/mercadona-catalog](https://huggingface.co/datasets/datania/mercadona-catalog), taken 18 Dec 2026.*

## What it's good for

- How have the prices of everyday groceries such as milk, olive oil and eggs changed at Mercadona since February 2026?
- Which products contain a given allergen, or come from outside Spain?

## Getting the data

- The [Hugging Face dataset](https://huggingface.co/datasets/datania/mercadona-catalog) holds JSON files, about 30 MB in all: [product_ids.json](https://huggingface.co/datasets/datania/mercadona-catalog/resolve/main/product_ids.json) lists the current product IDs, [categories.json](https://huggingface.co/datasets/datania/mercadona-catalog/resolve/main/categories.json) the category tree, and `products/<id>.json` one file per product, for example [10005.json](https://huggingface.co/datasets/datania/mercadona-catalog/resolve/main/products/10005.json).
- Each weekly upload is a commit, so earlier weeks can be downloaded from the dataset's [history](https://huggingface.co/datasets/datania/mercadona-catalog/commits/main) by revision; each weekly upload is spread over many commits, so use the last commit of each Monday to get a complete week.
- The [code](https://github.com/datania/mercadona-catalog) that downloads the catalogue is on GitHub, with notes on the shop's API.
- Licence: datania labels both the code and the dataset MIT. The underlying product information and prices come from Mercadona's shop, through an API that datania calls unofficial.

## Caveats

- Files for products that have left the shop stay in the folder (about 5,500 product files against 4,450 current IDs), so start from product_ids.json to get the current catalogue.
- These are online-shop prices, which may differ from prices in stores and, since the scraper sets no warehouse, reflect one default shop's range and prices, which vary by region; and the weekly series has gaps, the longest from late September to late October 2026. The API is unofficial and could change without notice.
