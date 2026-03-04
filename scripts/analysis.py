"""
analysis.py
-----------
Performs exploratory analysis on the cleaned e-commerce sales data:
  1. Monthly revenue trend
  2. Revenue by category
  3. Top 10 products by revenue
  4. Revenue by customer segment
  5. Regional performance
  6. Year-over-year growth (2023 vs 2024)

Outputs
  - data/analysis_summary.xlsx  – multi-sheet summary tables
  - dashboard/charts/           – PNG chart files for reference

Run:  python scripts/analysis.py
"""

import os
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")           # non-interactive backend
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR   = os.path.join(os.path.dirname(__file__), "..")
CLEAN_PATH = os.path.join(BASE_DIR, "data", "cleaned_sales_data.csv")
SUMMARY_XLSX = os.path.join(BASE_DIR, "data", "analysis_summary.xlsx")
CHART_DIR  = os.path.join(BASE_DIR, "dashboard", "charts")
os.makedirs(CHART_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Load cleaned data
# ---------------------------------------------------------------------------
if not os.path.exists(CLEAN_PATH):
    sys.exit(
        f"Cleaned data not found: {CLEAN_PATH}\n"
        "Run  python scripts/data_cleaning.py  first."
    )

df = pd.read_csv(CLEAN_PATH, parse_dates=["Order Date"])
# Keep only completed orders for revenue analysis
completed = df[df["Status"].str.lower() == "completed"].copy()
print(f"Completed orders: {len(completed):,}")

# ---------------------------------------------------------------------------
# Helper: save figure
# ---------------------------------------------------------------------------
PALETTE = ["#1F4E79", "#2E75B6", "#70AD47", "#FFC000", "#ED7D31", "#A9D18E"]

def save_fig(name: str):
    path = os.path.join(CHART_DIR, name)
    plt.tight_layout()
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Chart saved → {path}")


# ---------------------------------------------------------------------------
# 1. Monthly Revenue Trend
# ---------------------------------------------------------------------------
monthly = (
    completed.groupby("YearMonth")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("YearMonth")
)
monthly.columns = ["YearMonth", "Total Revenue"]

fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(monthly["YearMonth"], monthly["Total Revenue"],
        marker="o", linewidth=2, color=PALETTE[0])
ax.fill_between(range(len(monthly)), monthly["Total Revenue"],
                alpha=0.12, color=PALETTE[0])
ax.set_xticks(range(len(monthly)))
ax.set_xticklabels(monthly["YearMonth"], rotation=45, ha="right", fontsize=8)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.set_title("Monthly Revenue Trend (2023–2024)", fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (USD)")
ax.grid(axis="y", linestyle="--", alpha=0.4)
save_fig("01_monthly_revenue_trend.png")

print("\n[1] Monthly Revenue Trend")
print(monthly.to_string(index=False))

# ---------------------------------------------------------------------------
# 2. Revenue by Category
# ---------------------------------------------------------------------------
by_category = (
    completed.groupby("Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
by_category.columns = ["Category", "Total Revenue"]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(by_category["Category"], by_category["Total Revenue"],
              color=PALETTE[:len(by_category)])
ax.bar_label(bars, labels=[f"${v:,.0f}" for v in by_category["Total Revenue"]],
             padding=5, fontsize=9)
ax.set_title("Revenue by Product Category", fontsize=14, fontweight="bold")
ax.set_ylabel("Revenue (USD)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.set_xlabel("Category")
ax.grid(axis="y", linestyle="--", alpha=0.4)
save_fig("02_revenue_by_category.png")

print("\n[2] Revenue by Category")
print(by_category.to_string(index=False))

# ---------------------------------------------------------------------------
# 3. Top 10 Products by Revenue
# ---------------------------------------------------------------------------
top_products = (
    completed.groupby("Product Name")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
top_products.columns = ["Product Name", "Total Revenue"]

fig, ax = plt.subplots(figsize=(10, 6))
colors = [PALETTE[i % len(PALETTE)] for i in range(len(top_products))]
bars = ax.barh(top_products["Product Name"][::-1],
               top_products["Total Revenue"][::-1],
               color=colors[::-1])
ax.bar_label(bars, labels=[f"${v:,.0f}" for v in top_products["Total Revenue"][::-1]],
             padding=5, fontsize=9)
ax.set_title("Top 10 Products by Revenue", fontsize=14, fontweight="bold")
ax.set_xlabel("Revenue (USD)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.grid(axis="x", linestyle="--", alpha=0.4)
save_fig("03_top10_products.png")

print("\n[3] Top 10 Products by Revenue")
print(top_products.to_string(index=False))

# ---------------------------------------------------------------------------
# 4. Revenue by Customer Segment
# ---------------------------------------------------------------------------
by_segment = (
    completed.groupby("Customer Segment")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
by_segment.columns = ["Customer Segment", "Total Revenue"]

fig, ax = plt.subplots(figsize=(7, 5))
wedges, texts, autotexts = ax.pie(
    by_segment["Total Revenue"],
    labels=by_segment["Customer Segment"],
    autopct="%1.1f%%",
    colors=PALETTE[:len(by_segment)],
    startangle=140,
    pctdistance=0.75,
)
for at in autotexts:
    at.set_fontsize(11)
    at.set_fontweight("bold")
ax.set_title("Revenue Share by Customer Segment", fontsize=14, fontweight="bold")
save_fig("04_revenue_by_segment.png")

print("\n[4] Revenue by Customer Segment")
print(by_segment.to_string(index=False))

# ---------------------------------------------------------------------------
# 5. Regional Performance
# ---------------------------------------------------------------------------
by_region = (
    completed.groupby("Region")
    .agg(Total_Revenue=("Revenue", "sum"), Orders=("Order ID", "count"))
    .sort_values("Total_Revenue", ascending=False)
    .reset_index()
)
by_region.columns = ["Region", "Total Revenue", "Order Count"]

fig, ax1 = plt.subplots(figsize=(8, 5))
x = range(len(by_region))
ax2 = ax1.twinx()
ax1.bar(x, by_region["Total Revenue"], color=PALETTE[0], alpha=0.8, label="Revenue")
ax2.plot(x, by_region["Order Count"], marker="o", color=PALETTE[2],
         linewidth=2, label="Orders")
ax1.set_xticks(list(x))
ax1.set_xticklabels(by_region["Region"])
ax1.set_ylabel("Revenue (USD)", color=PALETTE[0])
ax2.set_ylabel("Order Count", color=PALETTE[2])
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
ax1.set_title("Regional Performance: Revenue & Orders", fontsize=14, fontweight="bold")
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right")
save_fig("05_regional_performance.png")

print("\n[5] Regional Performance")
print(by_region.to_string(index=False))

# ---------------------------------------------------------------------------
# 6. Year-over-Year Growth
# ---------------------------------------------------------------------------
yoy = (
    completed.groupby("Year")["Revenue"]
    .sum()
    .reset_index()
)
yoy.columns = ["Year", "Total Revenue"]
if len(yoy) == 2:
    growth = (yoy.iloc[1]["Total Revenue"] / yoy.iloc[0]["Total Revenue"] - 1) * 100
    yoy["YoY Growth (%)"] = ["–", f"{growth:.1f}%"]

fig, ax = plt.subplots(figsize=(6, 5))
bars = ax.bar(yoy["Year"].astype(str), yoy["Total Revenue"],
              color=[PALETTE[0], PALETTE[2]], width=0.5)
ax.bar_label(bars, labels=[f"${v:,.0f}" for v in yoy["Total Revenue"]],
             padding=5, fontsize=10)
ax.set_title("Year-over-Year Revenue", fontsize=14, fontweight="bold")
ax.set_ylabel("Revenue (USD)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
ax.grid(axis="y", linestyle="--", alpha=0.4)
save_fig("06_yoy_revenue.png")

print("\n[6] Year-over-Year Revenue")
print(yoy.to_string(index=False))

# ---------------------------------------------------------------------------
# Save multi-sheet Excel summary
# ---------------------------------------------------------------------------
tables = {
    "Monthly Revenue":    monthly,
    "Revenue by Category": by_category,
    "Top 10 Products":    top_products,
    "By Segment":         by_segment,
    "Regional Performance": by_region,
    "YoY Revenue":        yoy,
}

try:
    with pd.ExcelWriter(SUMMARY_XLSX, engine="openpyxl") as writer:
        for sheet_name, table in tables.items():
            table.to_excel(writer, sheet_name=sheet_name, index=False)
    print(f"\nAnalysis summary saved → {SUMMARY_XLSX}")
except Exception as exc:
    print(f"Excel summary export skipped: {exc}")

print("\nAnalysis complete.")
