# E-commerce Sales Performance Analysis

An end-to-end analysis of e-commerce sales data for 2023, covering data cleaning, exploratory analysis, KPI tracking, and interactive Power BI dashboarding.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Dataset](#dataset)
3. [Data Cleaning](#data-cleaning)
4. [Key Findings](#key-findings)
5. [Visualisations](#visualisations)
6. [Power BI Dashboard](#power-bi-dashboard)
7. [Technologies](#technologies)
8. [How to Run](#how-to-run)

---

## Project Overview

The goal of this project is to analyse one year of e-commerce transaction data to answer the following business questions:

- How is revenue trending month-over-month?
- Which products and categories drive the most revenue?
- How do customer segments (New, Returning, VIP) differ in spend and order behaviour?
- Which regions and payment methods are most popular?
- What proportion of orders are completed, returned, or cancelled?

---

## Dataset

| File | Description |
|------|-------------|
| `data/ecommerce_sales_raw.csv`   | 1 304 raw transactions (Jan–Dec 2023) with intentional quality issues |
| `data/ecommerce_sales_clean.csv` | 1 294 cleaned records output by `data_cleaning.py`                   |

### Columns

| Column | Type | Description |
|--------|------|-------------|
| `order_id` | string | Unique order identifier |
| `order_date` | date | Date the order was placed |
| `customer_id` | string | Anonymised customer ID |
| `customer_segment` | string | New / Returning / VIP |
| `product_id` | string | SKU code |
| `product_name` | string | Product description |
| `category` | string | Product category |
| `quantity` | integer | Units ordered |
| `unit_price` | float | Price per unit (USD) |
| `discount` | float | Fractional discount applied (0–1) |
| `revenue` | float | Net revenue after discount |
| `region` | string | North / South / East / West / Central |
| `payment_method` | string | Credit Card / PayPal / Debit Card / etc. |
| `order_status` | string | Completed / Returned / Cancelled |
| `year` | integer | Derived — order year |
| `month` | integer | Derived — order month number |
| `month_name` | string | Derived — abbreviated month name |
| `quarter` | string | Derived — Q1 … Q4 |

---

## Data Cleaning

Cleaning is performed by `data_cleaning.py` and includes:

1. **Date validation** — unparseable `order_date` values are dropped (10 rows removed).
2. **Deduplication** — duplicate `order_id` rows are removed.
3. **Revenue imputation** — missing revenue is back-calculated from `unit_price × quantity × (1 − discount)` (19 values imputed).
4. **Type casting** — numeric columns are cast to `float`/`int`.
5. **Invalid record removal** — rows with non-positive prices or quantities are dropped.
6. **Text standardisation** — categorical columns are stripped and title-cased.
7. **Derived columns** — `year`, `month`, `month_name`, `quarter` are added.

Run the cleaner:

```bash
python data_cleaning.py
```

---

## Key Findings

| KPI | Value |
|-----|-------|
| Total Revenue (completed orders) | **$144,355.82** |
| Total Orders | **1,294** |
| Completed Orders | **1,195** (92.3 %) |
| Average Order Value | **$120.80** |
| Unique Customers | **454** |
| Top Product | **Mechanical Keyboard** |
| Top Category | **Electronics** |

### Revenue Trend
- Revenue shows a clear **Q4 seasonal spike**, peaking in November and December — consistent with holiday shopping behaviour.
- The lowest months are January and February, suggesting a post-holiday lull.

### Product & Category Performance
- **Electronics** is the highest-grossing category, driven by Mechanical Keyboards, Wireless Headphones, and Webcams.
- **Sports** and **Home & Kitchen** follow as the second and third strongest categories.

### Customer Segments
| Segment | Revenue | Orders | Avg Order Value |
|---------|---------|--------|-----------------|
| Returning | $66,397 | 569 | $116.69 |
| New | $55,192 | 452 | $122.11 |
| VIP | $22,767 | 174 | $130.84 |

VIP customers have the highest average order value despite comprising a smaller share of orders, indicating strong upsell potential.

### Regional Performance
Revenue is distributed relatively evenly across all five regions, with the **West** and **North** regions slightly ahead.

---

## Visualisations

All charts are saved in the `charts/` directory.

| # | Chart | Insight |
|---|-------|---------|
| 1 | `01_monthly_revenue_trend.png` | Month-over-month revenue with Q4 peak |
| 2 | `02_top_products_by_revenue.png` | Top 10 products ranked by revenue |
| 3 | `03_revenue_by_category.png` | Category revenue — bar + pie |
| 4 | `04_customer_segments.png` | Revenue, order count, and AOV by segment |
| 5 | `05_regional_performance.png` | Revenue by geographic region |
| 6 | `06_payment_methods.png` | Order volume by payment method |
| 7 | `07_order_status.png` | Completed / Returned / Cancelled split |

To regenerate all charts:

```bash
python analysis.py
```

---

## Power BI Dashboard

The Power BI dashboard (`dashboard/E-commerce_Sales_Dashboard.pbix`) provides an interactive view of all the above KPIs and trends.

### Dashboard Pages

| Page | Contents |
|------|----------|
| **Overview** | Total revenue, orders, AOV, completion rate — KPI cards + monthly trend line |
| **Product Performance** | Revenue by product and category; top 10 products bar chart; category slicer |
| **Customer Insights** | Segment breakdown; revenue and AOV by segment; customer retention metrics |
| **Regional Analysis** | Revenue heat map by region; regional trend lines |

### Connecting the Data

1. Open `dashboard/E-commerce_Sales_Dashboard.pbix` in Power BI Desktop.
2. Go to **Transform Data → Data Source Settings**.
3. Update the file path to point to `data/ecommerce_sales_clean.csv` on your machine.
4. Click **Refresh** to reload all visuals.

> **Power BI Desktop** is required (free download from [microsoft.com/power-bi](https://powerbi.microsoft.com/desktop/)).

---

## Technologies

| Tool | Purpose |
|------|---------|
| **Python 3** | Data generation, cleaning, and analysis |
| **pandas** | Data manipulation and aggregation |
| **matplotlib / seaborn** | Static chart generation |
| **Excel / CSV** | Data storage and inspection |
| **Power BI Desktop** | Interactive dashboard and business reporting |

---

## How to Run

```bash
# 1. Install Python dependencies
pip install pandas matplotlib seaborn openpyxl

# 2. Clean the raw data
python data_cleaning.py

# 3. Run the analysis and generate charts
python analysis.py
```

Output files:
- `data/ecommerce_sales_clean.csv` — cleaned dataset
- `charts/*.png` — seven analysis charts
