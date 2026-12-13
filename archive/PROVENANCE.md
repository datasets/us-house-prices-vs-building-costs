# Provenance

All files retrieved 13 December 2026. Checksums in `SHA256SUMS`.

| File | Source URL | What it is |
|---|---|---|
| `hpi_at_us_and_census.csv` | https://www.fhfa.gov/hpi/download/quarterly_datasets/hpi_at_us_and_census.csv | FHFA House Price Index, all-transactions, United States and census divisions, quarterly 1975Q1–2026Q3 (index 1980Q1 = 100, not seasonally adjusted) |
| `price_uc_cust.xlsx` | https://www.census.gov/construction/nrs/xls/price_uc_cust.xlsx | Census Bureau, Price Indexes of New Single-Family Houses Under Construction (Laspeyres constant quality, sheet "Fixed"; 2005 = 100). Excludes land. |
| `price_sold_cust.xlsx` | https://www.census.gov/construction/nrs/xls/price_sold_cust.xlsx | Census Bureau, Price Indexes of New Single-Family Houses Sold Including Lot Value (sheet "Price Index"; 2005 = 100) |
| `fred_CPIAUCNS_annual.csv` | https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS&fq=Annual&fam=avg&cosd=1963-01-01 | BLS CPI-U, all items, US city average, not seasonally adjusted (1982–84 = 100), annual average, via FRED |
| `descpi_uc.pdf` | https://www.census.gov/construction/cpi/pdf/descpi_uc.pdf | Census description of the under-construction index ("Construction cost excludes the value of land and other nonconstruction costs.") |
| `comparisonofpriceindexes.pdf` | https://www.census.gov/construction/cpi/pdf/comparisonofpriceindexes.pdf | Census comparison of the sold and under-construction indexes |

Build: `python3 scripts/build.py` (needs openpyxl).
