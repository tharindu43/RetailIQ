# Week 4 Progress Log
**RetailIQ | Apex Retail Corporation**  
**Week:** 4 of 8  
**Focus:** Exploratory Data Analysis — Sales, Inventory, Customers, Suppliers, Stores

---

## Work Completed This Week

### Notebook 2 — Exploratory Data Analysis (`02_exploratory_data_analysis.ipynb`)

Conducted a full EDA across the cleaned dataset, producing 13 publication-quality charts and uncovering key patterns in the data.

---

## Key Findings by Analysis Area

### Sales Trends
- **2025 revenue up ~8% vs 2024** — consistent growth trajectory
- Strong **December peak** (Christmas) and **January trough** (post-holiday slump) visible in monthly data
- Sales are highest on **weekends** — consistent with retail norms

### Regional Performance
| Region | Revenue | Key Insight |
|--------|---------|-------------|
| East | \$15.56M | Highest revenue — 7 stores in densely populated cities |
| South | \$14.16M | Second highest — large store sizes |
| Midwest | \$9.64M | Below average — strong growth potential |
| West | \$9.15M | Lowest — fewest stores (6) |

### Channel Analysis
- **In-Store** accounts for 65% of orders and 65% of revenue
- **E-Commerce** punches at proportional weight — same margin as in-store
- No significant AOV difference between channels (\$436 vs \$440)

### Category Performance
- **Electronics** and **Sporting Goods** are top revenue categories
- **Stationery** and **Clothing** have thinner margins
- Category mix is well-diversified — no single category dominates

### Customer Behaviour
- Average customer makes **8.1 purchases** over the analysis period
- Average spend per customer: **\$3,564**
- Platinum loyalty tier customers spend 2.4× more than Bronze tier
- Online customers have slightly higher AOVs (fewer impulse items)

### Supplier Performance (EDA level)
- OTIF range: 69% (worst) to 79% (best) — all suppliers below 80%
- Average actual lead time is **1.4× the promised lead time**
- Best performers: SunRise Merchandise, CoreBridge Distributors
- Worst performer: EverGreen Products (68.6% OTIF)

### Store Performance
- Top store: **Apex East Philadelphia** — \$2.29M revenue, 47% margin
- Best sales density: **Apex East Providence** — \$491/sq ft
- South stores consistently show lower margins (~42% vs East's ~47%)

### Returns Analysis
- Overall return rate: **3.0%** of line items
- Top return reason: **Changed Mind** (41%), followed by **Defective** (28%)
- Return rates are consistent across channels — no significant in-store vs online difference

---

## EDA Charts Produced

| Chart | Key Insight |
|-------|-------------|
| `eda_monthly_annual_revenue.png` | Growth trend + seasonality |
| `eda_seasonality.png` | Month-of-year revenue pattern |
| `eda_regional_performance.png` | Regional revenue comparison |
| `eda_store_performance.png` | Top 10 stores by revenue |
| `eda_channel_analysis.png` | In-Store vs E-Commerce split |
| `eda_category_performance.png` | Revenue and margin by category |
| `eda_customer_behaviour.png` | Spend distribution and loyalty tier |
| `eda_supplier_otif.png` | OTIF by supplier (ranked) |
| `eda_top_bottom_products.png` | Top 10 and bottom 10 products by revenue |
| `eda_returns_analysis.png` | Return reasons and rates |
| `eda_discount_analysis.png` | Discount depth and frequency |
| `eda_inventory_overview.png` | Stock-out frequency by store |

---

## Deliverables Produced

| File | Location | Status |
|------|---------|--------|
| EDA Notebook | `notebooks/02_exploratory_data_analysis.ipynb` | ✅ Executed |
| EDA charts (13 PNGs) | `data/exports/` | ✅ Complete |
| Week 4 progress log | `documentation/weekly_progress/week_04.md` | ✅ This file |

---

## Next Week Plan (Week 5)

- Run Notebook 3: Advanced Analytics
- RFM Customer Segmentation
- Customer Lifetime Value (CLV)
- Reorder Point (ROP) calculations
- Deadstock identification
- Market Basket Analysis (Apriori)
- Product Margin Contribution (Pareto)
- Supplier Performance Scorecard
- Store KPI Analysis
