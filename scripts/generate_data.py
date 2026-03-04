"""
generate_data.py
----------------
Generates a synthetic e-commerce sales dataset and saves it to
data/ecommerce_sales_data.csv and data/ecommerce_sales_data.xlsx.

Run:  python scripts/generate_data.py
"""

import random
import csv
import os
from datetime import date, timedelta

# ---------------------------------------------------------------------------
# Seed for reproducibility
# ---------------------------------------------------------------------------
random.seed(42)

# ---------------------------------------------------------------------------
# Lookup tables
# ---------------------------------------------------------------------------
REGIONS = ["North", "South", "East", "West"]
SEGMENTS = ["Consumer", "Corporate", "Home Office"]
STATUSES = ["Completed", "Completed", "Completed", "Returned", "Cancelled"]

PRODUCTS = {
    "Electronics": [
        ("Laptop Pro 15",       1299.99),
        ("Wireless Earbuds",     79.99),
        ("Smart Watch",         199.99),
        ("Tablet 10\"",         449.99),
        ("USB-C Hub",            39.99),
    ],
    "Clothing": [
        ("Men's Casual Shirt",   34.99),
        ("Women's Running Shoes",79.99),
        ("Winter Jacket",        89.99),
        ("Sports Leggings",      44.99),
        ("Formal Blazer",        99.99),
    ],
    "Home & Kitchen": [
        ("Air Fryer",            89.99),
        ("Coffee Maker",         59.99),
        ("Non-Stick Pan Set",    49.99),
        ("Robot Vacuum",        249.99),
        ("Knife Block Set",      69.99),
    ],
    "Books": [
        ("Python Data Science",  39.99),
        ("Business Strategy",    24.99),
        ("Fiction Bestseller",   14.99),
        ("Self-Help Guide",      19.99),
        ("Cookbook Deluxe",      29.99),
    ],
    "Sports": [
        ("Yoga Mat",             29.99),
        ("Resistance Bands Set", 24.99),
        ("Dumbbell Pair 10kg",   54.99),
        ("Cycling Helmet",       69.99),
        ("Water Bottle 1L",      19.99),
    ],
}

# ---------------------------------------------------------------------------
# Helper: generate one order row
# ---------------------------------------------------------------------------

def random_date(start: date, end: date) -> date:
    return start + timedelta(days=random.randint(0, (end - start).days))


def make_row(order_id: int) -> dict:
    category = random.choice(list(PRODUCTS.keys()))
    product_name, unit_price = random.choice(PRODUCTS[category])
    quantity = random.randint(1, 5)

    # Seasonal bias: electronics spike in Nov-Dec, clothing in Mar-Apr
    order_date = random_date(date(2023, 1, 1), date(2024, 12, 31))

    discount = round(random.choice([0, 0, 0, 0.05, 0.10, 0.15, 0.20]), 2)
    revenue = round(unit_price * quantity * (1 - discount), 2)

    customer_id = f"CUST-{random.randint(1000, 3999):04d}"
    segment = random.choices(SEGMENTS, weights=[60, 25, 15])[0]
    region = random.choices(REGIONS, weights=[30, 25, 25, 20])[0]
    status = random.choices(STATUSES, weights=[70, 70, 70, 10, 5])[0]

    # Returned / cancelled orders yield negative or zero revenue in reporting
    if status == "Returned":
        revenue = -revenue
    elif status == "Cancelled":
        revenue = 0.0

    return {
        "Order ID":       f"ORD-{order_id:06d}",
        "Order Date":     order_date.strftime("%Y-%m-%d"),
        "Customer ID":    customer_id,
        "Customer Segment": segment,
        "Region":         region,
        "Category":       category,
        "Product Name":   product_name,
        "Quantity":       quantity,
        "Unit Price":     unit_price,
        "Discount":       discount,
        "Revenue":        revenue,
        "Status":         status,
    }


# ---------------------------------------------------------------------------
# Generate dataset
# ---------------------------------------------------------------------------

NUM_ROWS = 2000
FIELDNAMES = [
    "Order ID", "Order Date", "Customer ID", "Customer Segment",
    "Region", "Category", "Product Name", "Quantity",
    "Unit Price", "Discount", "Revenue", "Status",
]

rows = [make_row(i + 1) for i in range(NUM_ROWS)]

# ---------------------------------------------------------------------------
# Save as CSV
# ---------------------------------------------------------------------------
out_dir = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(out_dir, exist_ok=True)

csv_path = os.path.join(out_dir, "ecommerce_sales_data.csv")
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
    writer.writeheader()
    writer.writerows(rows)

print(f"CSV saved  → {csv_path}  ({NUM_ROWS} rows)")

# ---------------------------------------------------------------------------
# Save as Excel workbook (requires openpyxl)
# ---------------------------------------------------------------------------
try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sales Data"

    # Header row styling
    header_fill = PatternFill("solid", fgColor="1F4E79")
    header_font = Font(bold=True, color="FFFFFF", size=11)

    ws.append(FIELDNAMES)
    for col_num, _ in enumerate(FIELDNAMES, start=1):
        cell = ws.cell(row=1, column=col_num)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    # Data rows
    for row in rows:
        ws.append([row[f] for f in FIELDNAMES])

    # Auto-fit column widths (approximate)
    col_widths = {
        "Order ID": 14, "Order Date": 14, "Customer ID": 14,
        "Customer Segment": 20, "Region": 10, "Category": 16,
        "Product Name": 28, "Quantity": 10, "Unit Price": 12,
        "Discount": 10, "Revenue": 12, "Status": 12,
    }
    for col_num, field in enumerate(FIELDNAMES, start=1):
        ws.column_dimensions[get_column_letter(col_num)].width = col_widths.get(field, 15)

    # Freeze header row
    ws.freeze_panes = "A2"

    xlsx_path = os.path.join(out_dir, "ecommerce_sales_data.xlsx")
    wb.save(xlsx_path)
    print(f"Excel saved → {xlsx_path}")
except ImportError:
    print("openpyxl not installed – skipping Excel export (CSV is available).")
