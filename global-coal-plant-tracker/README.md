In mid-2026 the world had about 2,200 gigawatts of coal power operating, 57% of it in China, according to the Global Coal Plant Tracker. A further 260 gigawatts were being built, 204 of them in China. The tracker is Global Energy Monitor's list of coal-fired power units of 30 megawatts and up: proposed since 2010, operating, or retired since 2000. A unit is one generator; a power station often has several. Coal is the most carbon-intensive fossil fuel, so where these units are built and where they stop burning coal matters for the climate.

![World map of coal power units from the Global Coal Plant Tracker, coloured by status, with a count of 14,674 units](screenshot.png)

*Screenshot of the [tracker map](https://globalenergymonitor.org/projects/global-coal-plant-tracker/), taken 27 Dec 2026.*

## What it's good for

- **Which countries are still building coal power?** 16 had units under construction in mid-2026. China had 204 gigawatts of the 260, India 41 and Indonesia 5.
- **Where has coal power been retired?** The United States retired 173 gigawatts from 2000 to mid-2026 and China 138. The United Kingdom retired 36 and had none left operating. Outside China, more was retired than opened in 2018, 2020, 2021, 2022 and 2024.

## Getting the data

**Here**, copied from Global Energy Monitor's summary tables:

- [world-by-year.csv](data/world-by-year.csv): capacity opened and retired worldwide, 2000 to 2025, in gigawatts.
- [capacity-by-country.csv](data/capacity-by-country.csv): 111 countries and areas by status, in megawatts, as of the July 2026 release.
- [country-by-year.csv](data/country-by-year.csv): capacity opened and retired in each country, 2000 to 2025, in megawatts.

**At the source:**

- [The unit-by-unit data](https://globalenergymonitor.org/projects/global-coal-plant-tracker/#download): 14,674 units, in spreadsheet form. It is free, but you fill in a form with your name, email and a few details and confirm you have reviewed the licence. We don't host it.
- [Summary tables](https://globalenergymonitor.org/projects/global-coal-plant-tracker/), open without the form as Google Sheets: also by region, unit counts, carbon dioxide emissions and planned retirements.
- [GEM.wiki](https://www.gem.wiki/Category:Coal_power_stations): a footnoted page for each power station.

Global Energy Monitor updates the tracker twice a year, around January and July, so check for a newer release than July 2026. For coal alongside gas, nuclear, wind, solar and other power, see its [Global Integrated Power Tracker](https://globalenergymonitor.org/projects/global-integrated-power-tracker).

**Licence:** [Creative Commons Attribution 4.0](https://globalenergymonitor.org/creative-commons-license). The tracker's download form names it for the dataset; the summary tables carry no licence line of their own. Credit: "Global Coal Plant Tracker, Global Energy Monitor, July 2026 release."

## Caveats

- Our copy is a snapshot taken on 27 December 2026. We don't maintain it: go to the source for updates.
- "Retired" includes units switched to another fuel, such as gas, not only plants that closed.
- Capacity is what a unit could produce at full power (gross), not the electricity it generated. The two can move apart: in 2025 the world's coal capacity rose 3.5% while the electricity made from coal fell 0.6%, by Global Energy Monitor's [May 2026 report](https://globalenergymonitor.org/report/boom-and-bust-coal-2026/).
- Units under 30 megawatts are left out.
- The May 2026 report gives 97 gigawatts opened in 2025. The July release used here has 96.
- The yearly files stop at 2025. The source also gives the first half of 2026: 35.5 gigawatts opened and 4.9 retired.
- "Retired since 2000" in the country file includes the first half of 2026, so it can be more than the yearly figures add up to.
- Figures are rounded (countries to whole megawatts, the world file to 0.1 gigawatts), so they may not add up exactly.
- We reshaped the source's tables, renamed the columns and left out its subtotal rows. The world totals are the source's own.
- "Announced", "pre-permit" and "permitted" are proposals, many of which are never built. Since 2010, about 1,800 gigawatts have been cancelled, including projects with no sign of progress for four years. "Shelved" means stalled for two; "mothballed" units are idle and not counted as operating.
