"""Build data/house-prices-and-building-costs.csv from the archived source files."""
import csv, statistics
from pathlib import Path
import openpyxl

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
FIRST, LAST = 1975, 2025

def census_annual(fname, sheet):
    out = {}
    for r in openpyxl.load_workbook(A / fname, read_only=True, data_only=True)[sheet].iter_rows(values_only=True):
        if isinstance(r[0], int) and isinstance(r[1], (int, float)):
            out[r[0]] = float(r[1])
    return out

cost = census_annual("price_uc_cust.xlsx", "Fixed")
new_house = census_annual("price_sold_cust.xlsx", "Price Index")

q = {}
for code, y, qtr, v in csv.reader(open(A / "hpi_at_us_and_census.csv")):
    if code == "USA":
        q.setdefault(int(y), []).append(float(v))
fhfa = {y: statistics.mean(v) for y, v in q.items() if len(v) == 4}

cpi = {}
for r in csv.DictReader(open(A / "fred_CPIAUCNS_annual.csv")):
    if r["CPIAUCNS"]:
        cpi[int(r["observation_date"][:4])] = float(r["CPIAUCNS"])

years = range(FIRST, LAST + 1)
for name, s in [("cost", cost), ("new_house", new_house), ("fhfa", fhfa), ("cpi", cpi)]:
    missing = [y for y in years if y not in s]
    assert not missing, (name, missing)

def real(s, y):  # 1975 = 100, after inflation
    return round(100 * (s[y] / s[FIRST]) / (cpi[y] / cpi[FIRST]), 1)

rows = []
for y in years:
    rows.append({
        "year": y,
        "house_prices_real": real(fhfa, y),
        "construction_costs_real": real(cost, y),
        "new_house_prices_real": real(new_house, y),
        "fhfa_hpi": round(fhfa[y], 2),
        "census_construction_cost_index": cost[y],
        "census_new_house_price_index": new_house[y],
        "cpi_u": cpi[y],
    })

(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data/house-prices-and-building-costs.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader(); w.writerows(rows)

last = rows[-1]
print(f"{LAST}: house prices real x{last['house_prices_real']/100:.2f}, costs real x{last['construction_costs_real']/100:.2f}, new houses real x{last['new_house_prices_real']/100:.2f}")
print("nominal multiples:", round(fhfa[LAST]/fhfa[FIRST],2), round(cost[LAST]/cost[FIRST],2), round(new_house[LAST]/new_house[FIRST],2), round(cpi[LAST]/cpi[FIRST],2))
