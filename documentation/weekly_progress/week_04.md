# Week 4 Progress Log
**RetailIQ | Apex Retail Corporation**  
**Week:** 4 of 8  
**Focus:** Exploratory Data Analysis — Sales, Inventory, Customers, Suppliers, Stores

---

## Work Completed This Week

### Notebook 2 — Exploratory Data Analysis (`02_exploratory_data_analysis.ipynb`)

Conducted a full EDA across the cleaned dataset, producing 12 EDA PNG charts and 3 summary CSV exports (`product_performance.csv`, `store_performance.csv`, `supplier_performance.csv`).

---

## Key Findings by Analysis Area (Verified Against Database & Notebook 2)

### Sales Trends
- **2024 vs 2025 Net Revenue:** \$24,194,121.74 (55,335 orders) → \$24,319,820.42 (55,189 orders) = **+0.52% YoY**
- Strong **November–December peak** (\$3.14M in Dec 2024; \$3.05M in Dec 2025) and **January trough** (\$1.48M / \$1.50M)
- **Weekend boost:** Sunday (\$7.83M) and Saturday (\$7.81M) significantly outperform weekdays (\$6.51M–\$6.66M)

### Regional Performance
| Region | Revenue | Gross Margin | Orders | Key Insight |
|--------|---------|--------------|--------|-------------|
| East | \$15.56M | **46.97%** | 31,261 | Highest revenue and highest margin |
| South | \$14.16M | 41.92% | 30,999 | Second highest volume and margin |
| Midwest | \$9.64M | **28.17%** | 26,130 | 18.80 pp margin gap behind East |
| West | \$9.15M | 35.94% | 22,134 | Smallest store count (5 stores) |

### Channel Analysis
- **In-Store:** 72,141 orders (65.27%), \$31.65M (65.23%), 39.66% margin, \$438.68 AOV
- **E-Commerce:** 38,383 orders (34.73%), \$16.87M (34.77%), 39.70% margin, \$439.45 AOV

### Category Performance
- Top revenue & margin categories: **Apparel** (\$5.59M, 50.49%), **Beauty & Personal** (\$5.06M, 53.80%), **Health & Wellness** (\$4.90M, 48.15%)
- Lowest margin categories: **Food & Grocery** (\$2.86M, 19.11%) and **Electronics** (\$3.44M, 25.16%)

### Customer & Loyalty Behaviour
- 10,499 active registered customers average **8.13 purchases** and **\$3,564.45** spend over 2024–2025
- Average spend per customer is uniform across loyalty tiers (**\$3,552–\$3,573**), while Bronze holds the largest total spend (\$18.77M across 5,261 customers)

### Supplier & Returns Overview
- **Overall OTIF Rate:** **73.72%** (corrected NB2 Cell 23 from on-time-only 82.0% to true On-Time AND In-Full OTIF matching SQL & NB3)
- **Average Actual Lead Time:** 23.1 days (~1.1–1.9 days behind promised lead times)
- **Return Rate:** 3.00% (8,968 items; \$1.19M refunded). Top reason: **Defective (30.16%)**, followed by **Changed Mind (25.03%)** and **Wrong Item (19.93%)**

---

## EDA Charts Produced (`data/exports/`)

12 PNG charts: `eda_monthly_annual_revenue.png`, `eda_seasonality.png`, `eda_regional_performance.png`, `eda_store_performance.png`, `eda_channel_analysis.png`, `eda_category_performance.png`, `eda_customer_behaviour.png`, `eda_supplier_otif.png`, `eda_top_bottom_products.png`, `eda_returns_analysis.png`, `eda_discount_analysis.png`, `eda_inventory_overview.png`.
