
from pathlib import Path
import csv
from collections import Counter
from math import isclose
from datetime import date

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"

results = []
failed = 0


def load_csv(filename):
    path = RAW / filename

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def check(name, condition, details=""):
    global failed

    status = "PASS" if condition else "FAIL"

    if not condition:
        failed += 1

    results.append((name, status, details))

    print(f"[{status}] {name}")

    if details:
        print(f"       {details}")


# ==================================================
# LOAD DATASETS
# ==================================================

regions = load_csv("DimRegion.csv")
channels = load_csv("DimChannel.csv")
products = load_csv("DimProduct.csv")
customers = load_csv("DimCustomer.csv")
dates = load_csv("DimDate.csv")
sales = load_csv("FactSales.csv")

print("\nPROJECT ATLAS | DATA QUALITY AUDIT")
print("=" * 55)


# ==================================================
# 1. RECORD COUNTS
# ==================================================

expected_counts = {
    "Regions": (regions, 10),
    "Channels": (channels, 4),
    "Products": (products, 200),
    "Customers": (customers, 5000),
    "Dates": (dates, 1065),
    "Sales": (sales, 60000),
}

for name, (rows, expected) in expected_counts.items():
    check(
        f"{name} record count",
        len(rows) == expected,
        f"Found {len(rows):,}; expected {expected:,}"
    )


# ==================================================
# 2. MISSING VALUES
# ==================================================

all_tables = {
    "Regions": regions,
    "Channels": channels,
    "Products": products,
    "Customers": customers,
    "Dates": dates,
    "Sales": sales,
}

for name, rows in all_tables.items():

    missing = sum(
        1
        for row in rows
        for value in row.values()
        if value is None or value.strip() == ""
    )

    check(
        f"{name} missing values",
        missing == 0,
        f"Missing cells: {missing:,}"
    )


# ==================================================
# 3. DUPLICATE PRIMARY KEYS
# ==================================================

primary_keys = {
    "Regions": (regions, "RegionID"),
    "Channels": (channels, "ChannelID"),
    "Products": (products, "ProductID"),
    "Customers": (customers, "CustomerID"),
    "Dates": (dates, "Date"),
    "Sales": (sales, "SalesID"),
}

for name, (rows, key) in primary_keys.items():

    values = [row[key] for row in rows]
    duplicates = len(values) - len(set(values))

    check(
        f"{name} primary key uniqueness",
        duplicates == 0,
        f"Duplicate keys: {duplicates:,}"
    )


# ==================================================
# 4. FOREIGN KEY VALIDATION
# ==================================================

valid_products = {r["ProductID"] for r in products}
valid_customers = {r["CustomerID"] for r in customers}
valid_regions = {r["RegionID"] for r in regions}
valid_channels = {r["ChannelID"] for r in channels}
valid_dates = {r["Date"] for r in dates}

foreign_keys = {
    "ProductID": valid_products,
    "CustomerID": valid_customers,
    "RegionID": valid_regions,
    "ChannelID": valid_channels,
    "Date": valid_dates,
}

for column, valid_values in foreign_keys.items():

    invalid = sum(
        1 for row in sales
        if row[column] not in valid_values
    )

    check(
        f"Sales {column} relationship",
        invalid == 0,
        f"Invalid references: {invalid:,}"
    )


# ==================================================
# 5. FINANCIAL CALCULATIONS
# ==================================================

profit_errors = 0
discount_errors = 0
gross_errors = 0
cost_errors = 0

for row in sales:

    quantity = int(row["Quantity"])
    price = float(row["UnitPrice"])
    cost = float(row["UnitCost"])
    discount = float(row["DiscountRate"])

    gross = float(row["GrossSales"])
    discount_amount = float(row["DiscountAmount"])
    net = float(row["NetSales"])
    total_cost = float(row["TotalCost"])
    profit = float(row["Profit"])

    expected_gross = quantity * price
    expected_discount = expected_gross * discount
    expected_net = expected_gross - expected_discount
    expected_cost = quantity * cost
    expected_profit = expected_net - expected_cost

    if not isclose(gross, expected_gross, abs_tol=0.011):
        gross_errors += 1

    if not isclose(discount_amount, expected_discount, abs_tol=0.011):
        discount_errors += 1

    if not isclose(total_cost, expected_cost, abs_tol=0.011):
        cost_errors += 1

    if not isclose(net, gross - discount_amount, abs_tol=0.011):
        profit_errors += 1

    if not isclose(profit, expected_profit, abs_tol=0.011):
        profit_errors += 1


check("Gross sales calculations", gross_errors == 0,
      f"Errors: {gross_errors:,}")

check("Discount calculations", discount_errors == 0,
      f"Errors: {discount_errors:,}")

check("Total cost calculations", cost_errors == 0,
      f"Errors: {cost_errors:,}")

check("Net sales and profit calculations", profit_errors == 0,
      f"Errors: {profit_errors:,}")


# ==================================================
# 6. VALUE VALIDATION
# ==================================================

invalid_quantities = sum(
    1 for row in sales
    if int(row["Quantity"]) <= 0
)

invalid_discounts = sum(
    1 for row in sales
    if not 0 <= float(row["DiscountRate"]) <= 1
)

invalid_prices = sum(
    1 for row in sales
    if float(row["UnitPrice"]) <= 0
    or float(row["UnitCost"]) <= 0
)

check("Positive quantities", invalid_quantities == 0,
      f"Invalid quantities: {invalid_quantities:,}")

check("Valid discount percentages", invalid_discounts == 0,
      f"Invalid discounts: {invalid_discounts:,}")

check("Positive prices and costs", invalid_prices == 0,
      f"Invalid values: {invalid_prices:,}")


# ==================================================
# 7. DATE VALIDATION
# ==================================================

invalid_dates = 0

for row in dates:
    try:
        parsed = date.fromisoformat(row["Date"])

        if not (date(2024, 1, 1) <= parsed <= date(2026, 11, 30)):
            invalid_dates += 1

    except ValueError:
        invalid_dates += 1

check("Calendar date validity", invalid_dates == 0,
      f"Invalid dates: {invalid_dates:,}")


# ==================================================
# FINAL AUDIT REPORT
# ==================================================

passed = len(results) - failed

print("\n" + "=" * 55)
print("PROJECT ATLAS | AUDIT SUMMARY")
print("=" * 55)

print(f"Total tests: {len(results)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

if failed == 0:
    print("\nALL DATA QUALITY TESTS PASSED.")
else:
    print("\nDATA QUALITY ISSUES DETECTED.")
    print("Review the failed checks before Power BI import.")

print("=" * 55)

# Save audit results
report_path = ROOT / "docs" / "data_quality_audit.txt"
report_path.parent.mkdir(parents=True, exist_ok=True)

with report_path.open("w", encoding="utf-8") as file:
    file.write("PROJECT ATLAS DATA QUALITY AUDIT\n")
    file.write("=" * 50 + "\n")

    for name, status, details in results:
        file.write(f"[{status}] {name} | {details}\n")

    file.write(f"\nTotal tests: {len(results)}\n")
    file.write(f"Passed: {passed}\n")
    file.write(f"Failed: {failed}\n")

print(f"\nAudit report saved: {report_path}")
