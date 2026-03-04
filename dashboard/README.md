# Power BI Dashboard – E-commerce Sales Performance

## Overview
This document describes the structure, pages, visuals, and DAX measures used in the
`E-commerce Sales Performance.pbix` Power BI dashboard.

The dashboard connects to `data/cleaned_sales_data.xlsx` (or the CSV equivalent) and
provides an interactive, drill-through experience across four report pages.

---

## Data Source
| File | Sheet / Table | Role |
|------|--------------|------|
| `data/cleaned_sales_data.xlsx` | `Cleaned Data` | Fact table – one row per order line |

### Column reference
| Column | Type | Description |
|--------|------|-------------|
| Order ID | Text | Unique order identifier |
| Order Date | Date | Date the order was placed |
| Customer ID | Text | Unique customer identifier |
| Customer Segment | Text | Consumer / Corporate / Home Office |
| Region | Text | North / South / East / West |
| Category | Text | Product category |
| Product Name | Text | Individual product name |
| Quantity | Whole Number | Units ordered |
| Unit Price | Decimal | Price per unit (USD) |
| Discount | Decimal | Discount rate applied (0–1) |
| Revenue | Decimal | Net revenue (negative for returns) |
| Status | Text | Completed / Returned / Cancelled |
| Year | Whole Number | Derived from Order Date |
| Month | Whole Number | Derived from Order Date |
| Month Name | Text | Abbreviated month (Jan–Dec) |
| Quarter | Text | Q1–Q4 |
| YearMonth | Text | YYYY-MM period label |

---

## DAX Measures

```dax
-- Total Revenue (completed orders only)
Total Revenue =
    CALCULATE(
        SUM(Sales[Revenue]),
        Sales[Status] = "Completed"
    )

-- Total Orders
Total Orders =
    CALCULATE(
        DISTINCTCOUNT(Sales[Order ID]),
        Sales[Status] = "Completed"
    )

-- Average Order Value
Avg Order Value =
    DIVIDE([Total Revenue], [Total Orders], 0)

-- Return Rate %
Return Rate % =
    DIVIDE(
        CALCULATE(COUNTROWS(Sales), Sales[Status] = "Returned"),
        COUNTROWS(Sales),
        0
    ) * 100

-- YoY Revenue Growth %
YoY Growth % =
    VAR CurrentYear = CALCULATE([Total Revenue], YEAR(Sales[Order Date]) = MAX(YEAR(Sales[Order Date])))
    VAR PriorYear   = CALCULATE([Total Revenue], YEAR(Sales[Order Date]) = MAX(YEAR(Sales[Order Date])) - 1)
    RETURN DIVIDE(CurrentYear - PriorYear, PriorYear, BLANK()) * 100

-- Revenue vs Prior Month
MoM Revenue Change =
    VAR CurrentMonth = [Total Revenue]
    VAR PriorMonth   =
        CALCULATE(
            [Total Revenue],
            DATEADD(Sales[Order Date], -1, MONTH)
        )
    RETURN DIVIDE(CurrentMonth - PriorMonth, PriorMonth, BLANK()) * 100
```

---

## Report Pages

### Page 1 – Executive Summary
**Purpose:** High-level KPI snapshot for leadership.

| Visual | Type | Fields |
|--------|------|--------|
| Total Revenue | KPI Card | `[Total Revenue]` |
| Total Orders | KPI Card | `[Total Orders]` |
| Avg Order Value | KPI Card | `[Avg Order Value]` |
| Return Rate | KPI Card | `[Return Rate %]` |
| YoY Revenue | KPI Card | `[YoY Growth %]` |
| Revenue by Month | Line Chart | X: `YearMonth`, Y: `[Total Revenue]` |
| Revenue by Category | Donut Chart | Legend: `Category`, Values: `[Total Revenue]` |
| Revenue by Region | Filled Map | Location: `Region`, Color saturation: `[Total Revenue]` |

**Slicers:** Year, Quarter, Customer Segment

---

### Page 2 – Product Performance
**Purpose:** Identify top-performing and underperforming products.

| Visual | Type | Fields |
|--------|------|--------|
| Top 10 Products by Revenue | Bar Chart | Y: `Product Name`, X: `[Total Revenue]`, Top N filter: 10 |
| Revenue by Category | Clustered Bar | Y: `Category`, X: `[Total Revenue]` |
| Units Sold by Product | Matrix | Rows: `Category` > `Product Name`, Values: `SUM(Quantity)`, `[Total Revenue]` |
| Discount vs Revenue Scatter | Scatter Chart | X: `AVG(Discount)`, Y: `[Total Revenue]`, Details: `Product Name` |

**Slicers:** Category, Year, Region

---

### Page 3 – Customer Segments
**Purpose:** Understand revenue contribution and behaviour by customer segment.

| Visual | Type | Fields |
|--------|------|--------|
| Revenue by Segment | Pie Chart | Legend: `Customer Segment`, Values: `[Total Revenue]` |
| Orders by Segment | Funnel Chart | Category: `Customer Segment`, Values: `[Total Orders]` |
| Avg Order Value by Segment | Column Chart | X: `Customer Segment`, Y: `[Avg Order Value]` |
| Segment Trend | Line Chart | X: `YearMonth`, Y: `[Total Revenue]`, Legend: `Customer Segment` |
| Segment Detail Table | Table | `Customer Segment`, `[Total Orders]`, `[Total Revenue]`, `[Avg Order Value]`, `[Return Rate %]` |

**Slicers:** Year, Region, Category

---

### Page 4 – Regional Performance
**Purpose:** Compare sales performance across North, South, East, West regions.

| Visual | Type | Fields |
|--------|------|--------|
| Revenue by Region | Column Chart | X: `Region`, Y: `[Total Revenue]` |
| Orders by Region | Column Chart | X: `Region`, Y: `[Total Orders]` |
| Region & Category Matrix | Matrix | Rows: `Region`, Columns: `Category`, Values: `[Total Revenue]` |
| Regional Trend | Line Chart | X: `YearMonth`, Y: `[Total Revenue]`, Legend: `Region` |
| Top Products per Region | Slicer-driven Bar Chart | filtered by Region slicer |

**Slicers:** Year, Quarter, Customer Segment

---

## Interactivity & Features
- **Cross-filtering:** All visuals on a page filter each other on click.
- **Drill-through:** Right-click any Category bar → drill through to Page 2 (Product
  Performance) pre-filtered to that category.
- **Bookmarks:** "Reset Filters" bookmark clears all slicers on each page.
- **Tooltips:** Custom tooltip page showing `[Total Revenue]`, `[Total Orders]`, and
  `[Return Rate %]` on hover.
- **Row-Level Security (RLS):** Regional Manager role restricts data to the user's region.

---

## Refresh Schedule
Connect Power BI Desktop to the Excel file via **Get Data → Excel Workbook**.
For automated refresh, publish to Power BI Service and schedule daily refresh via the
dataset settings page.

---

## Screenshots
Reference chart images (generated by `scripts/analysis.py`) are stored in `dashboard/charts/`:

| File | Content |
|------|---------|
| `01_monthly_revenue_trend.png` | Monthly Revenue Trend (2023–2024) |
| `02_revenue_by_category.png` | Revenue by Product Category |
| `03_top10_products.png` | Top 10 Products by Revenue |
| `04_revenue_by_segment.png` | Revenue Share by Customer Segment |
| `05_regional_performance.png` | Regional Performance: Revenue & Orders |
| `06_yoy_revenue.png` | Year-over-Year Revenue (2023 vs 2024) |
