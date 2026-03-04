# Power BI Dashboard – Setup Guide

## File
`E-commerce_Sales_Dashboard.pbix`

## Requirements
- Power BI Desktop (free) – https://powerbi.microsoft.com/desktop/

## How to Open
1. Download and install Power BI Desktop.
2. Open `E-commerce_Sales_Dashboard.pbix`.
3. When prompted, update the data source path to the local path of
   `data/ecommerce_sales_clean.csv` on your machine.
4. Click **Refresh All** to load data.

## Dashboard Pages

### 1 – Overview
- KPI cards: Total Revenue, Total Orders, Avg Order Value, Completion Rate
- Monthly revenue trend line chart
- Quarterly revenue comparison

### 2 – Product Performance
- Top 10 Products by Revenue (bar chart)
- Revenue by Category (donut chart)
- Product-level data table with slicers for category and date range

### 3 – Customer Insights
- Revenue and Order Count by Segment (clustered bar)
- Average Order Value by Segment
- New vs Returning vs VIP trend over time

### 4 – Regional Analysis
- Revenue by Region (map and bar chart)
- Region vs Category heatmap
- Regional trend lines

## Data Refresh
The dashboard connects directly to `data/ecommerce_sales_clean.csv`.
Re-run `data_cleaning.py` followed by `analysis.py` to update the
source file, then click **Refresh** in Power BI to pull in the latest data.
