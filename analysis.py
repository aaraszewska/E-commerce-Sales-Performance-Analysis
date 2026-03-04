"""
analysis.py
-----------
Performs exploratory and business analysis on the cleaned e-commerce
sales dataset and saves charts to the charts/ directory.

Analyses performed
------------------
1. Revenue trend  – monthly revenue across the year
2. Top products   – top 10 products by total revenue
3. Category mix   – revenue share by product category
4. Customer segments – revenue & order count by segment (New / Returning / VIP)
5. Regional performance – revenue by region
6. Payment methods – order count by payment method
7. Order status breakdown – completed vs returned vs cancelled

Usage
-----
    python analysis.py
"""

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

CLEAN_PATH  = "data/ecommerce_sales_clean.csv"
CHARTS_DIR  = "charts"
MONTH_ORDER = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# ── Colour palette ────────────────────────────────────────────────────────────
PALETTE    = sns.color_palette("Blues_d", 12)
CAT_COLORS = sns.color_palette("Set2")

sns.set_theme(style="whitegrid", font_scale=1.1)
os.makedirs(CHARTS_DIR, exist_ok=True)


def load(path: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    df = pd.read_csv(path, parse_dates=["order_date"])
    # Only completed orders count toward revenue KPIs
    completed = df[df["order_status"] == "Completed"].copy()
    print(f"[load] {len(df):,} total rows | {len(completed):,} completed orders")
    return df, completed


# ── 1. Monthly revenue trend ──────────────────────────────────────────────────
def plot_monthly_revenue(df: pd.DataFrame) -> None:
    monthly = (
        df.groupby("month_name", observed=True)["revenue"]
        .sum()
        .reindex(MONTH_ORDER)
        .reset_index()
    )
    monthly.columns = ["Month", "Revenue"]

    fig, ax = plt.subplots(figsize=(12, 5))
    bars = ax.bar(monthly["Month"], monthly["Revenue"],
                  color=PALETTE, edgecolor="white", linewidth=0.6)
    ax.plot(monthly["Month"], monthly["Revenue"],
            color="#1a4e8a", marker="o", linewidth=1.8, markersize=5, zorder=3)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.set_title("Monthly Revenue Trend (2023)", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue (USD)")
    # annotate peak month
    peak_idx = monthly["Revenue"].idxmax()
    ax.annotate(
        f"Peak: ${monthly.loc[peak_idx,'Revenue']:,.0f}",
        xy=(peak_idx, monthly.loc[peak_idx, "Revenue"]),
        xytext=(peak_idx - 1.5, monthly.loc[peak_idx, "Revenue"] * 1.04),
        arrowprops=dict(arrowstyle="->", color="grey"),
        fontsize=9, color="grey",
    )
    plt.tight_layout()
    path = os.path.join(CHARTS_DIR, "01_monthly_revenue_trend.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"[chart] saved {path}")


# ── 2. Top 10 products by revenue ─────────────────────────────────────────────
def plot_top_products(df: pd.DataFrame) -> None:
    top = (
        df.groupby("product_name")["revenue"]
        .sum()
        .nlargest(10)
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(top.index, top.values,
                   color=sns.color_palette("Blues_d", len(top))[::-1],
                   edgecolor="white")
    for bar, val in zip(bars, top.values):
        ax.text(val + 50, bar.get_y() + bar.get_height() / 2,
                f"${val:,.0f}", va="center", fontsize=8.5)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.set_title("Top 10 Products by Revenue (2023)", fontsize=14,
                 fontweight="bold", pad=12)
    ax.set_xlabel("Total Revenue (USD)")
    ax.set_ylabel("")
    plt.tight_layout()
    path = os.path.join(CHARTS_DIR, "02_top_products_by_revenue.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"[chart] saved {path}")


# ── 3. Revenue by category ────────────────────────────────────────────────────
def plot_category_revenue(df: pd.DataFrame) -> None:
    cat = df.groupby("category")["revenue"].sum().sort_values(ascending=False)

    fig, axes = plt.subplots(1, 2, figsize=(13, 6))

    # bar chart
    ax = axes[0]
    ax.bar(cat.index, cat.values,
           color=CAT_COLORS[:len(cat)], edgecolor="white")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.set_title("Revenue by Category", fontsize=13, fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Revenue (USD)")
    ax.tick_params(axis="x", rotation=20)

    # pie chart
    ax2 = axes[1]
    wedges, texts, autotexts = ax2.pie(
        cat.values, labels=cat.index,
        autopct="%1.1f%%", colors=CAT_COLORS[:len(cat)],
        startangle=140, pctdistance=0.8,
        wedgeprops=dict(edgecolor="white", linewidth=1.2),
    )
    for at in autotexts:
        at.set_fontsize(9)
    ax2.set_title("Category Revenue Share", fontsize=13, fontweight="bold")

    plt.tight_layout()
    path = os.path.join(CHARTS_DIR, "03_revenue_by_category.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"[chart] saved {path}")


# ── 4. Customer segment analysis ──────────────────────────────────────────────
def plot_customer_segments(df: pd.DataFrame) -> None:
    seg = (
        df.groupby("customer_segment")
        .agg(total_revenue=("revenue", "sum"),
             order_count=("order_id", "count"),
             avg_order_value=("revenue", "mean"))
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )
    seg["avg_order_value"] = seg["avg_order_value"].round(2)

    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    colors = CAT_COLORS[:len(seg)]
    titles = ["Total Revenue (USD)", "Number of Orders", "Avg Order Value (USD)"]
    cols   = ["total_revenue", "order_count", "avg_order_value"]

    for ax, col, title in zip(axes, cols, titles):
        ax.bar(seg["customer_segment"], seg[col], color=colors, edgecolor="white")
        ax.set_title(title, fontsize=11, fontweight="bold")
        ax.set_xlabel("Segment")
        ax.yaxis.set_major_formatter(
            mticker.FuncFormatter(lambda x, _: f"${x:,.0f}")
            if "value" in col or "revenue" in col
            else mticker.FuncFormatter(lambda x, _: f"{x:,.0f}")
        )

    fig.suptitle("Customer Segment Performance (2023)", fontsize=14,
                 fontweight="bold", y=1.02)
    plt.tight_layout()
    path = os.path.join(CHARTS_DIR, "04_customer_segments.png")
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"[chart] saved {path}")
    print("\nCustomer Segment Summary:")
    print(seg.to_string(index=False))


# ── 5. Regional performance ───────────────────────────────────────────────────
def plot_regional_performance(df: pd.DataFrame) -> None:
    reg = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(reg.index, reg.values,
           color=sns.color_palette("muted", len(reg)), edgecolor="white")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.set_title("Revenue by Region (2023)", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Region")
    ax.set_ylabel("Total Revenue (USD)")
    for i, (r, v) in enumerate(zip(reg.index, reg.values)):
        ax.text(i, v + 200, f"${v:,.0f}", ha="center", fontsize=8.5)
    plt.tight_layout()
    path = os.path.join(CHARTS_DIR, "05_regional_performance.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"[chart] saved {path}")


# ── 6. Payment method distribution ───────────────────────────────────────────
def plot_payment_methods(df: pd.DataFrame) -> None:
    pay = df["payment_method"].value_counts()

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(pay.index, pay.values,
           color=sns.color_palette("pastel", len(pay)), edgecolor="grey", linewidth=0.5)
    ax.set_title("Orders by Payment Method (2023)", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Payment Method")
    ax.set_ylabel("Number of Orders")
    for i, v in enumerate(pay.values):
        ax.text(i, v + 2, str(v), ha="center", fontsize=9)
    ax.tick_params(axis="x", rotation=15)
    plt.tight_layout()
    path = os.path.join(CHARTS_DIR, "06_payment_methods.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"[chart] saved {path}")


# ── 7. Order status breakdown ─────────────────────────────────────────────────
def plot_order_status(df: pd.DataFrame) -> None:
    status = df["order_status"].value_counts()

    fig, ax = plt.subplots(figsize=(7, 5))
    wedges, texts, autotexts = ax.pie(
        status.values, labels=status.index,
        autopct="%1.1f%%",
        colors=sns.color_palette("Set3", len(status)),
        startangle=90,
        wedgeprops=dict(edgecolor="white", linewidth=1.2),
    )
    for at in autotexts:
        at.set_fontsize(10)
    ax.set_title("Order Status Distribution (2023)", fontsize=14,
                 fontweight="bold", pad=12)
    plt.tight_layout()
    path = os.path.join(CHARTS_DIR, "07_order_status.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"[chart] saved {path}")


# ── Summary KPIs ──────────────────────────────────────────────────────────────
def print_kpis(all_df: pd.DataFrame, completed: pd.DataFrame) -> None:
    total_revenue = completed["revenue"].sum()
    total_orders  = len(all_df)
    completed_orders = len(completed)
    avg_order_val = completed["revenue"].mean()
    unique_customers = all_df["customer_id"].nunique()
    top_product = (
        completed.groupby("product_name")["revenue"].sum().idxmax()
    )
    top_category = (
        completed.groupby("category")["revenue"].sum().idxmax()
    )

    print("\n" + "=" * 50)
    print("  KEY PERFORMANCE INDICATORS (2023)")
    print("=" * 50)
    print(f"  Total Revenue (completed):  ${total_revenue:>12,.2f}")
    print(f"  Total Orders:               {total_orders:>12,}")
    print(f"  Completed Orders:           {completed_orders:>12,}")
    print(f"  Avg Order Value:            ${avg_order_val:>12,.2f}")
    print(f"  Unique Customers:           {unique_customers:>12,}")
    print(f"  Top Product:                {top_product}")
    print(f"  Top Category:               {top_category}")
    print("=" * 50 + "\n")


def main() -> None:
    all_df, completed = load(CLEAN_PATH)

    print_kpis(all_df, completed)

    plot_monthly_revenue(completed)
    plot_top_products(completed)
    plot_category_revenue(completed)
    plot_customer_segments(completed)
    plot_regional_performance(completed)
    plot_payment_methods(all_df)
    plot_order_status(all_df)

    print("\nAll charts saved to the charts/ directory.")


if __name__ == "__main__":
    main()
