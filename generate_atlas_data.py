
from pathlib import Path
import csv
import random
from datetime import date, timedelta

random.seed(42)

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)


def save_csv(filename, rows):
    path = RAW / filename

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Created {filename}: {len(rows):,} records")


# ==================================================
# 1. REGIONS
# ==================================================

regions = [
    {"RegionID": 1, "Region": "North", "City": "Pretoria"},
    {"RegionID": 2, "Region": "South", "City": "Johannesburg"},
    {"RegionID": 3, "Region": "East", "City": "Durban"},
    {"RegionID": 4, "Region": "West", "City": "Cape Town"},
    {"RegionID": 5, "Region": "Central", "City": "Bloemfontein"},
    {"RegionID": 6, "Region": "Coastal", "City": "Gqeberha"},
    {"RegionID": 7, "Region": "Highveld", "City": "Mbombela"},
    {"RegionID": 8, "Region": "Midlands", "City": "Pietermaritzburg"},
    {"RegionID": 9, "Region": "Northern", "City": "Polokwane"},
    {"RegionID": 10, "Region": "Southern", "City": "East London"},
]

save_csv("DimRegion.csv", regions)


# ==================================================
# 2. SALES CHANNELS
# ==================================================

channels = [
    {"ChannelID": 1, "Channel": "Online"},
    {"ChannelID": 2, "Channel": "In-Store"},
    {"ChannelID": 3, "Channel": "Wholesale"},
    {"ChannelID": 4, "Channel": "Mobile"},
]

save_csv("DimChannel.csv", channels)


# ==================================================
# 3. PRODUCTS
# ==================================================

categories = {
    "Electronics": ["Computers", "Accessories", "Audio"],
    "Furniture": ["Office", "Living Room", "Bedroom"],
    "Clothing": ["Menswear", "Womenswear", "Footwear"],
    "Home & Kitchen": ["Kitchenware", "Decor", "Appliances"],
    "Sports": ["Fitness", "Outdoor", "Equipment"],
}

products = []
product_id = 1

for category, subcategories in categories.items():

    for i in range(40):

        subcategory = random.choice(subcategories)
        cost = round(random.uniform(80, 3500), 2)
        markup = random.uniform(1.25, 2.4)
        price = round(cost * markup, 2)

        products.append({
            "ProductID": product_id,
            "ProductName": f"{subcategory} Product {i + 1}",
            "Category": category,
            "Subcategory": subcategory,
            "Brand": f"Brand_{random.randint(1, 15)}",
            "UnitCost": cost,
            "UnitPrice": price,
        })

        product_id += 1

save_csv("DimProduct.csv", products)


# ==================================================
# 4. CUSTOMERS
# ==================================================

segments = ["Consumer", "Corporate", "Small Business"]

customers = []

for customer_id in range(1, 5001):

    customers.append({
        "CustomerID": customer_id,
        "CustomerName": f"Customer_{customer_id}",
        "Segment": random.choice(segments),
        "CustomerAgeGroup": random.choice(
            ["18-25", "26-35", "36-45", "46-55", "56+"]
        ),
        "CustomerType": random.choice(["New", "Returning"]),
    })

save_csv("DimCustomer.csv", customers)


# ==================================================
# 5. DATE TABLE
# ==================================================

start_date = date(2024, 1, 1)
end_date = date(2026, 11, 30)

dates = []
current = start_date

while current <= end_date:

    dates.append({
        "Date": current.isoformat(),
        "Year": current.year,
        "MonthNumber": current.month,
        "MonthName": current.strftime("%B"),
        "Quarter": f"Q{((current.month - 1) // 3) + 1}",
        "Day": current.day,
        "DayOfWeek": current.strftime("%A"),
        "WeekdayFlag": int(current.weekday() < 5),
    })

    current += timedelta(days=1)

save_csv("DimDate.csv", dates)


# ==================================================
# 6. SALES TRANSACTIONS
# ==================================================

sales = []

for sale_id in range(1, 60001):

    product = random.choice(products)
    customer = random.choice(customers)
    region = random.choice(regions)
    channel = random.choice(channels)

    sale_date = start_date + timedelta(
        days=random.randint(
            0, (end_date - start_date).days
        )
    )

    quantity = random.randint(1, 8)

    discount = random.choice([
        0, 0, 0, 0.05, 0.10, 0.15, 0.20, 0.25
    ])

    if product["Category"] == "Electronics":
        discount = random.choice([
            0.05, 0.10, 0.15, 0.20, 0.30
        ])

    if channel["Channel"] == "Wholesale":
        discount = random.choice([
            0.10, 0.15, 0.20, 0.25, 0.30
        ])

    unit_price = product["UnitPrice"]
    unit_cost = product["UnitCost"]

    gross_sales = quantity * unit_price

    discount_amount = round(
        gross_sales * discount, 2
    )

    net_sales = round(
        gross_sales - discount_amount, 2
    )

    total_cost = round(
        quantity * unit_cost, 2
    )

    profit = round(
        net_sales - total_cost, 2
    )

    sales.append({
        "SalesID": sale_id,
        "Date": sale_date.isoformat(),
        "ProductID": product["ProductID"],
        "CustomerID": customer["CustomerID"],
        "RegionID": region["RegionID"],
        "ChannelID": channel["ChannelID"],
        "Quantity": quantity,
        "UnitPrice": unit_price,
        "UnitCost": unit_cost,
        "DiscountRate": discount,
        "GrossSales": round(gross_sales, 2),
        "DiscountAmount": discount_amount,
        "NetSales": net_sales,
        "TotalCost": total_cost,
        "Profit": profit,
    })

save_csv("FactSales.csv", sales)


# ==================================================
# GENERATION SUMMARY
# ==================================================

print("\n" + "=" * 50)
print("PROJECT ATLAS DATA GENERATION COMPLETE")
print("=" * 50)

print(f"Sales transactions: {len(sales):,}")
print(f"Products: {len(products):,}")
print(f"Customers: {len(customers):,}")
print(f"Dates: {len(dates):,}")
print(f"Regions: {len(regions):,}")
print(f"Channels: {len(channels):,}")

print(f"\nOutput directory: {RAW}")
print("All six datasets generated successfully.")
