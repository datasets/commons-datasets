Before using a new feature on a website, developers look it up on Can I use, to see which browsers can handle it. Alexis Deveria put it online in January 2009, still runs it and publishes its data. For each of 554 features this gives a short explanation and the share of people whose browser supports it, weighted by how much each browser is used.

![The front page of Can I use](screenshot.png)

*Screenshot of [caniuse.com](https://caniuse.com/), taken 23 Dec 2026.*

## What it's good for

- Which features can I use now without a fallback, and which are still rare?
- How far have newer ones got, such as the AVIF image format or WebGPU?

## Getting the data

- Hosted here: [every feature](data/features.csv) (0.2 MB) and [a count by support](data/features-by-support.csv).
- At the source: [the data on GitHub](https://github.com/Fyrd/caniuse), with support for every version of every browser, usage of each version, notes and known bugs. It is updated about every week.
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Say somewhere that the data is from caniuse.com.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- Shares are of web use in November 2026 as measured by StatCounter. It counts page views, not people, and they lean towards sites and countries it covers well.
- No feature gets to 100%. The shares the file keeps add up to about 97.5%, so that means nearly everyone.
- Some features need a prefix or a setting. The site has notes on these that our table leaves out.
- A low figure can mean that no browser has taken a feature up yet, that browsers have dropped it, or that it works only in part. Look at the partial share as well.
- This is not every feature of the web. The site's search also returns results from Mozilla's compatibility data, which are not in this file.
