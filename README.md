After inflation, US house prices have nearly doubled since 1975, while the cost of building a house rose by about 40%, and most of that rise came after 2020. The rest of the gap is the price of the land underneath. Annual indexes, 1975–2025, of house prices (FHFA), the construction cost of new houses excluding land (Census Bureau), new-house prices including the lot (Census Bureau) and consumer prices (BLS), with ready-made inflation-adjusted series.

This is a frozen snapshot of the sources as retrieved on 13 December 2026.

## What stands out

From 1975 to 2025, US house prices rose 11.5 times and the cost of building a house 8.3 times, while consumer prices rose 6 times. After inflation, house prices are up 92% and building costs 39%.

For a quarter of a century building costs did not move at all after inflation: the index was 100 in 1975 and 100 in 2000 and again in 2010. Over the same years house prices rose 21% by 2000 and 58% by 2005, the peak of the bubble. Building costs then rose 22% after inflation between 2010 and 2020 and another 13% from 2020 to 2025.

## Data

### data/house-prices-and-building-costs.csv

One row per year, 1975–2025 (51 rows).

- `year`: calendar year.
- `house_prices_real`: house prices after inflation, 1975 = 100. The FHFA all-transactions house price index (average of the four quarters) divided by the consumer price index.
- `construction_costs_real`: the cost of building the same new single-family house, excluding land, after inflation, 1975 = 100. From the Census Bureau's constant-quality index of houses under construction.
- `new_house_prices_real`: prices of new single-family houses sold, including the lot, after inflation, 1975 = 100. From the Census Bureau's constant-quality index of new houses sold.
- `fhfa_hpi`: the FHFA all-transactions index as published (1980 Q1 = 100), annual average.
- `census_construction_cost_index`: the Census Bureau's Laspeyres (constant quality) price index of new single-family houses under construction as published (2005 = 100).
- `census_new_house_price_index`: the Census Bureau's price index of new single-family houses sold including lot value as published (2005 = 100).
- `cpi_u`: the consumer price index for all urban consumers (CPI-U), all items, US city average, annual average (1982–84 = 100).

The three `_real` columns are calculated here: each index divided by CPI-U, then rebased so that 1975 = 100. The other columns are copied from the sources.

## How to read it

- **Both measures hold the house fixed.** FHFA's index follows repeat sales and refinancing appraisals of the same houses; the Census indexes price a house with the same characteristics (size, region, features) every year. Neither is driven by houses getting bigger.
- **Existing houses against new ones.** FHFA covers existing single-family houses with mortgages bought or guaranteed by Fannie Mae or Freddie Mac. The building-cost index covers new houses. The Census new-house price, which includes the lot, rose 48% after inflation, much less than FHFA's 92%, because new houses tend to be built where land is cheap.
- **Building cost here is the builder's price for the structure.** The Census Bureau describes it as construction cost that "excludes the value of land and other nonconstruction costs". It is estimated from a regression on the Survey of Construction, not from builders' input prices. Potter and Syverson (Journal of Economic Perspectives, 2025) use RSMeans construction costs, which are licensed and not included here.
- 2026 is left out because only part of the year is published.

## Source and licence

- FHFA House Price Index, all-transactions index for the United States, quarterly, https://www.fhfa.gov/hpi/download/quarterly_datasets/hpi_at_us_and_census.csv
- US Census Bureau and US Department of Housing and Urban Development, Survey of Construction: Constant Quality (Laspeyres) Price Index of New Single-Family Houses Under Construction, https://www.census.gov/construction/nrs/xls/price_uc_cust.xlsx, and Price Index of New Single-Family Houses Sold Including Lot Value, https://www.census.gov/construction/nrs/xls/price_sold_cust.xlsx. Documentation: https://www.census.gov/construction/cpi/index.html
- US Bureau of Labor Statistics, CPI-U (series CUUR0000SA0, not seasonally adjusted), annual average, retrieved from FRED as CPIAUCNS: https://fred.stlouisfed.org/series/CPIAUCNS

All three are works of the US federal government and in the public domain. Please credit FHFA, the US Census Bureau and BLS. The original files, their checksums and the build script are in the repository (`archive/`, `scripts/build.py`).

## Upkeep

Frozen snapshot, retrieved 13 December 2026 (FHFA to 2026 Q3, Census indexes to October 2026, CPI-U to 2025). To refresh, download the four files listed in `archive/PROVENANCE.md` and run `python3 scripts/build.py`.
