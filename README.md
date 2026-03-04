# E-commerce Sales Performance Analysis

Analyzed e-commerce sales data to identify trends, top products, and customer segments.
Built an interactive Power BI dashboard to track revenue, product performance, and customer behavior.

**Technologies:** Excel · Power BI · Python (pandas, matplotlib) · Data Cleaning · Business Analysis

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Key Findings](#key-findings)
3. [Repository Structure](#repository-structure)
4. [Dataset](#dataset)
5. [Data Cleaning](#data-cleaning)
6. [Analysis & Charts](#analysis--charts)
7. [Power BI Dashboard](#power-bi-dashboard)
8. [Getting Started](#getting-started)

---

## Project Overview

This project performs an end-to-end sales performance analysis for a fictional e-commerce
business covering two full years (2023–2024). The workflow mirrors a real business-intelligence
pipeline:

| Stage | Tool | Output |
|-------|------|--------|
| Raw data generation | Python | `data/ecommerce_sales_data.csv` / `.xlsx` |
| Data cleaning | Python / pandas | `data/cleaned_sales_data.csv` / `.xlsx` |
| Exploratory analysis | Python / matplotlib | `data/analysis_summary.xlsx`, `dashboard/charts/` |
| Interactive dashboard | Power BI | `dashboard/README.md` (DAX, page layouts, visuals) |

---

## Key Findings

| Metric | Value |
|--------|-------|
| Total Revenue (2023) | $336,485 |
| Total Revenue (2024) | $349,844 |
| YoY Growth | **+4.0 %** |
| Top Category | Electronics ($439,821 – 64 % of revenue) |
| #1 Product | Laptop Pro 15 ($288,338) |
| Largest Segment | Consumer (63.6 % of revenue) |
| Best Region | North ($215,574) |
| Peak Month | November 2024 ($51,099) |

---

## Repository Structure

```
E-commerce-Sales-Performance-Analysis/
├── data/
│   ├── ecommerce_sales_data.csv        # Raw synthetic dataset (2,000 orders)
│   ├── ecommerce_sales_data.xlsx       # Same data as a formatted Excel workbook
│   ├── cleaned_sales_data.csv          # Cleaned & enriched dataset
│   ├── cleaned_sales_data.xlsx         # Cleaned data as Excel workbook
│   └── analysis_summary.xlsx          # Multi-sheet analysis results
├── scripts/
│   ├── generate_data.py               # Generates the synthetic raw dataset
│   ├── data_cleaning.py               # Cleans and validates the raw data
│   └── analysis.py                    # Runs analyses & exports charts + summary
├── dashboard/
│   ├── README.md                      # Power BI dashboard spec (pages, DAX, visuals)
│   └── charts/                        # Reference PNG charts from analysis.py
│       ├── 01_monthly_revenue_trend.png
│       ├── 02_revenue_by_category.png
│       ├── 03_top10_products.png
│       ├── 04_revenue_by_segment.png
│       ├── 05_regional_performance.png
│       └── 06_yoy_revenue.png
└── README.md
```

---

## Dataset

The synthetic dataset contains **2,000 orders** across 2023–2024 with the following fields:

| Column | Description |
|--------|-------------|
| Order ID | Unique order identifier |
| Order Date | Date of purchase (2023-01-01 – 2024-12-31) |
| Customer ID | Anonymised customer reference |
| Customer Segment | Consumer / Corporate / Home Office |
| Region | North / South / East / West |
| Category | Electronics, Clothing, Home & Kitchen, Books, Sports |
| Product Name | 25 distinct products across 5 categories |
| Quantity | Units ordered (1–5) |
| Unit Price | Price per unit (USD) |
| Discount | Discount rate applied (0 – 20 %) |
| Revenue | Net revenue (negative for returns, 0 for cancellations) |
| Status | Completed / Returned / Cancelled |

---

## Data Cleaning

`scripts/data_cleaning.py` performs the following steps:

1. **Deduplication** – removes duplicate Order IDs.
2. **Null handling** – drops rows missing critical fields; fills optional fields with sensible defaults.
3. **Range validation** – filters out rows with non-positive Unit Price or Quantity.
4. **String standardisation** – trims whitespace and title-cases categorical columns.
5. **Date feature engineering** – derives `Year`, `Month`, `Month Name`, `Quarter`, `YearMonth` columns for easy slicing in Power BI.

---

## Analysis & Charts

`scripts/analysis.py` produces six analyses on completed orders:

### 1. Monthly Revenue Trend (2023–2024)
![Monthly Revenue Trend](dashboard/charts/01_monthly_revenue_trend.png)

Revenue fluctuates between ~$19 k and ~$51 k per month with a strong Black-Friday spike
in November 2024 ($51,099) and a secondary peak in October 2023 ($40,452).

---

### 2. Revenue by Category
![Revenue by Category](dashboard/charts/02_revenue_by_category.png)

Electronics dominates with **$439,821** (64 % of total), driven entirely by high-ticket
items such as the Laptop Pro 15 and Tablet 10". Home & Kitchen is a distant second at
$111,634 (16 %).

---

### 3. Top 10 Products by Revenue
![Top 10 Products](dashboard/charts/03_top10_products.png)

The Laptop Pro 15 alone accounts for **$288,338**, nearly 42 % of all revenue. The next
three products (Tablet 10", Robot Vacuum, Smart Watch) together add another $184,601.

---

### 4. Revenue by Customer Segment
![Revenue by Customer Segment](dashboard/charts/04_revenue_by_segment.png)

The **Consumer** segment is the primary revenue driver at 63.6 %, followed by Corporate
(21.2 %) and Home Office (15.2 %). Corporate customers show a higher average order value.

---

### 5. Regional Performance
![Regional Performance](dashboard/charts/05_regional_performance.png)

The **North** region leads in both revenue ($215,574) and order count (547). The West
region lags behind with $123,234 and only 322 orders, suggesting an opportunity for
targeted marketing.

---

### 6. Year-over-Year Revenue
![YoY Revenue](dashboard/charts/06_yoy_revenue.png)

Revenue grew **4.0 %** from $336,485 in 2023 to $349,844 in 2024, indicating steady
business growth.

---

## Power BI Dashboard

The dashboard spec in [`dashboard/README.md`](dashboard/README.md) describes:

- **4 report pages:** Executive Summary · Product Performance · Customer Segments · Regional Performance
- **DAX measures:** Total Revenue, Total Orders, Avg Order Value, Return Rate %, YoY Growth %, MoM Change
- **Interactivity:** cross-filtering, drill-through, bookmarks, custom tooltips, Row-Level Security

To open the dashboard:
1. Install [Power BI Desktop](https://powerbi.microsoft.com/desktop/).
2. Open `E-commerce Sales Performance.pbix`.
3. If prompted, update the data source path to point to `data/cleaned_sales_data.xlsx`.
4. Click **Refresh** to reload data.

---

## Getting Started

### Prerequisites
```
Python 3.9+
pandas
openpyxl
matplotlib
```

### Installation
```bash
pip install pandas openpyxl matplotlib
```

### Run the full pipeline
```bash
# 1. Generate raw dataset
python scripts/generate_data.py

# 2. Clean the data
python scripts/data_cleaning.py

# 3. Run analysis and export charts
python scripts/analysis.py
```

All output files are written to `data/` and `dashboard/charts/` as described in the
[Repository Structure](#repository-structure) section above.