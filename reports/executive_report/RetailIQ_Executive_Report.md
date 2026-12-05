# RetailIQ — Executive Analytics Report
## Apex Retail Corporation | January 2024 – December 2025

---

**Prepared by:** Tharindu Perera, Data Analytics Intern  
**Submitted to:** Apex Retail Corporation — Senior Leadership Team  
**Report Date:** December 2026  
**Analysis Period:** 1 January 2024 – 31 December 2025  
**Data Classification:** Internal Use Only

---

> **Synthetic Data Notice:** All figures in this report are derived from a synthetically generated dataset created for educational and analytical purposes. No real customer, product, or financial data was used.

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Business Context and Objectives](#2-business-context-and-objectives)
3. [Data and Methodology](#3-data-and-methodology)
4. [Financial Performance](#4-financial-performance)
5. [Regional and Store Performance](#5-regional-and-store-performance)
6. [Sales Channel Analysis](#6-sales-channel-analysis)
7. [Customer Segmentation and Lifetime Value](#7-customer-segmentation-and-lifetime-value)
8. [Inventory and Supply Chain](#8-inventory-and-supply-chain)
9. [Supplier Performance](#9-supplier-performance)
10. [Product Performance and Margin Analysis](#10-product-performance-and-margin-analysis)
11. [Market Basket Analysis](#11-market-basket-analysis)
12. [Strategic Recommendations](#12-strategic-recommendations)
13. [Limitations and Assumptions](#13-limitations-and-assumptions)
14. [Appendix — KPI Reference](#14-appendix--kpi-reference)

---

## 1. Executive Summary

RetailIQ is a comprehensive analytics initiative undertaken to address six critical business challenges facing Apex Retail Corporation across its 25-store, 4-region retail network. Using two years of transactional data (2024–2025), this analysis delivers actionable insights across sales performance, customer behaviour, inventory health, and supplier reliability.

### Headline Metrics

| KPI | Value | Benchmark / Target |
|-----|-------|-------------------|
| **Gross Revenue (before discounts)** | **\$50,741,361.71** | Discount rate: 4.39% (\$2,227,414.29) |
| **Total Net Revenue** | **\$48,513,942.16** | +0.52% YoY (2024 → 2025) |
| **Gross Profit** | **\$19,248,481.60** | COGS: \$29,265,460.56 |
| **Gross Profit Margin** | **39.68%** | 35–45% (retail) ✅ |
| **Average Order Value (AOV)** | **\$438.94** | — |
| **Overall OTIF Rate** | **73.72%** | 85%+ ⚠️ Below target |
| **Stock-out Rate** | **8.02%** | <5% ⚠️ Above target |
| **Total Completed Orders** | **110,524** | 556 cancelled orders excluded |
| **Active Registered Customers** | **10,499** | 10,500 registered + 1 Guest ID |
| **Return Rate** | **3.00%** | <5% ✅ (\$1,192,033.38 refunded) |

### Top 5 Findings

1. **East region leads both revenue and margin:** East generates \$15.56M (32.1% of revenue) at **46.97%** gross margin — an **18.80 percentage point** margin lead over Midwest (28.17%)
2. **\$9.29M in high-value retention risk:** 1,279 **At Risk** (\$5.77M) and 827 **Cannot Lose Them** (\$3.52M) customers need urgent retention outreach
3. **325 active SKUs (28.5%)** have reorder points set too low (plus 187 catalog SKUs with NULL ROP) — driving an 8.02% stock-out rate
4. **All 35 suppliers** fall below the 85% OTIF industry benchmark (range: 68.57% to 78.80%), and **Defective** is the #1 return reason (30.16%)
5. **643 of 1,142 active sold products (56.3%)** generate 80% of revenue — diversified catalog with tail-SKU optimisation potential

### Priority Actions

| Priority | Action | Estimated Impact |
|----------|--------|-----------------|
| 🔴 High | Revise ROP upward for 325 under-set SKUs & configure 187 NULL ROPs | Reduce stock-out rate from 8.02% → <5% |
| 🔴 High | Win-back & reactivation campaigns for At Risk, Cannot Lose Them, and Lost segments | Protect \$9.29M + recover share of \$4.27M Lost |
| 🟡 Medium | Supplier OTIF improvement programme (start with Bottom 5 < 70%) | Lift OTIF from 73.72% → 85%+ |
| 🟡 Medium | Replicate East assortment/pricing mix across Midwest (28.17%) & West (35.94%) | Narrow 18.80 pp regional margin gap |
| 🟢 Low | SKU-level Market Basket analysis & bottom-20% SKU review | Increase basket size & free working capital |

---

## 2. Business Context and Objectives

### About Apex Retail Corporation

Apex Retail Corporation operates 25 retail stores across four US regions — East, South, Midwest, and West — supported by four regional warehouses. The business sells across 12 product categories, served by 35 active suppliers.

### Business Problems Addressed

| # | Problem |
|---|---------|
| 1 | **Stock-outs** in some stores while other locations hold excess inventory |
| 2 | **Deadstock** — slow-moving products tying up working capital |
| 3 | **Supplier unreliability** — delayed and incomplete deliveries |
| 4 | **Reporting gaps** — delayed and inconsistent performance data |
| 5 | **Limited customer visibility** — no structured understanding of purchase behaviour |
| 6 | **Profitability blind spots** — difficulty identifying truly profitable products, stores, channels |

---

## 3. Data and Methodology

### Dataset Overview

| Table | Rows | Description |
|-------|------|-------------|
| Regions | 4 | 4 US regions |
| Stores | 25 | Retail store master data |
| Warehouses | 4 | Regional warehouse data |
| Categories | 12 | Product categories |
| Suppliers | 35 | Supplier master data |
| Products | 1,200 | Product catalog SKUs (1,142 active) |
| Customers | 10,501 | 10,500 Registered + 1 Guest record |
| Sales | 111,080 | All transactions (110,524 Completed, 556 Cancelled) |
| Sales_Items | 298,939 | Line-item detail |
| Returns | 8,968 | Product returns |
| Inventory_Snapshots | 362,160 | Monthly stock levels |
| Purchase_Orders | 8,000 | Supplier purchase orders |
| Stock_Transfers | 5,000 | Warehouse-to-store transfers |
| **TOTAL** | **805,928** | |

### Analytical Methods Used

| Analysis | Method |
|----------|--------|
| Revenue & KPI reporting | SQL aggregations on SQLite database (`database/kpis/`) |
| Data quality audit | Python (`01_data_quality_audit.ipynb`) + SQL validation (`03_cleaning_validation.sql`) |
| Exploratory Data Analysis | Python (`02_exploratory_data_analysis.ipynb`) |
| Customer segmentation | RFM scoring (quartile-based, 1–4 scale) |
| Customer Lifetime Value | Historical CLV: AOV × frequency × lifespan |
| Reorder Point | Statistical safety stock model (Z = 1.645, 95% service level) |
| Deadstock identification | 90-day zero-sales filter |
| Market Basket Analysis | Apriori algorithm (`mlxtend`), min support 1% |
| Margin analysis | Product-level gross profit % + Pareto curve |
| Supplier scorecard | OTIF, lead time, defect rate composite |

---

## 4. Financial Performance

### Revenue Summary (SQLite Verified)

| Metric | 2024 | 2025 | YoY Change |
|--------|------|------|------------|
| Net Revenue | \$24,194,121.74 | \$24,319,820.42 | **+0.52%** |
| COGS | \$14,587,130.19 | \$14,678,330.37 | +0.63% |
| Gross Profit | \$9,606,991.55 | \$9,641,490.05 | **+0.36%** |
| Gross Margin % | 39.71% | 39.64% | -0.07 pp (Stable) |
| Completed Orders | 55,335 | 55,189 | -0.26% |
| AOV | \$437.23 | \$440.66 | +0.78% |

> Revenue was steady across 2024 and 2025 (+0.52% YoY), with strong seasonal peaks every November–December (\$3.14M in Dec 2024; \$3.05M in Dec 2025) and post-holiday dips in January (\$1.48M / \$1.50M). Weekends (Saturday and Sunday) generate the highest daily revenue (\$7.81M and \$7.83M vs ~\$6.51M–\$6.66M on weekdays).

### Gross Profit Margin: 39.68%

Net Revenue of **\$48,513,942.16** minus COGS of **\$29,265,460.56** yields **\$19,248,481.60** in Gross Profit (39.68% margin). Total promotional discounts given across completed line items equal **\$2,227,414.29** (4.39% discount rate on \$50,741,361.71 gross revenue).

### Return Rate: 3.00%

8,968 line-item returns represent a 3.00% return rate (\$1,192,033.38 total refunded; net revenue after returns = **\$47,321,908.78**). Return reasons:
- **Defective:** 2,705 (**30.16%**, \$364,323.94 refunded) — #1 quality issue
- **Changed Mind:** 2,245 (**25.03%**, \$303,865.90)
- **Wrong Item:** 1,787 (**19.93%**, \$230,752.73)
- **Damaged:** 1,342 (**14.96%**, \$179,389.05)
- **Other:** 889 (**9.91%**, \$113,701.76)

---

## 5. Regional and Store Performance

### Revenue by Region

| Region | Net Revenue | % Share | Gross Profit | Margin % | Orders | AOV |
|--------|-------------|---------|--------------|----------|--------|-----|
| **East** | **\$15,562,016.71** | **32.1%** | \$7,309,412.38 | **46.97%** | 31,261 | \$497.81 |
| South | \$14,158,907.42 | 29.2% | \$5,934,975.34 | 41.92% | 30,999 | \$456.75 |
| Midwest | \$9,644,757.56 | 19.9% | \$2,716,561.17 | **28.17%** | 26,130 | \$369.11 |
| West | \$9,148,260.47 | 18.9% | \$3,287,532.71 | 35.94% | 22,134 | \$413.31 |

**Key insight:** East generates 32.1% of total revenue AND holds an **18.80 percentage point** gross margin lead over Midwest (46.97% vs 28.17%) and an 11.03 pp lead over West (35.94%). Midwest captures 23.6% of order volume but only 14.1% of gross profit due to lower AOV (\$369.11) and heavy low-margin mix.

### Top 10 Stores by Revenue

| Rank | Store | Region | Revenue | Margin % | Sales Density |
|------|-------|--------|---------|----------|---------------|
| 1 | Apex East Philadelphia | East | \$2,290,887.64 | 46.96% | \$433.39/sqft |
| 2 | Apex East Hartford | East | \$2,241,053.62 | 46.89% | \$187.77/sqft |
| 3 | Apex East Providence | East | \$2,228,157.46 | 46.94% | \$491.32/sqft |
| 4 | Apex East Newark | East | \$2,219,123.51 | 47.15% | \$196.75/sqft |
| 5 | Apex East Albany | East | \$2,208,220.09 | 47.01% | \$222.78/sqft |
| 6 | Apex East New York | East | \$2,203,667.75 | 47.15% | \$293.59/sqft |
| 7 | Apex East Boston | East | \$2,170,906.64 | 46.68% | \$450.02/sqft |
| 8 | Apex South Houston | South | \$2,059,630.60 | 41.71% | \$230.77/sqft |
| 9 | Apex South Atlanta | South | \$2,039,535.35 | 41.92% | \$436.36/sqft |
| 10 | Apex South Dallas | South | \$2,031,744.31 | 41.75% | \$443.23/sqft |

### Store Efficiency (Sales Density)

- **Highest sales density network-wide:** Apex Midwest Indianapolis — **\$515.05/sqft** (\$1.60M revenue in a compact footprint)
- **Highest in East:** Apex East Providence — **\$491.32/sqft**
- **Lowest density:** Apex Midwest Detroit — **\$133.34/sqft**

---

## 6. Sales Channel Analysis

| Channel | Orders | % of Orders | Revenue | % of Revenue | Margin % | AOV |
|---------|--------|-------------|---------|--------------|----------|-----|
| **In-Store** | **72,141** | **65.27%** | **\$31,646,628.69** | **65.23%** | 39.66% | \$438.68 |
| E-Commerce | 38,383 | 34.73% | \$16,867,313.47 | 34.77% | 39.70% | \$439.45 |

### Channel Insights

- **Pricing & margin parity:** AOV (\$438.68 vs \$439.45), gross margin (39.66% vs 39.70%), and discount rate (4.37% vs 4.40%) are virtually identical across In-Store and E-Commerce.
- **YoY stability:** In-Store grew **+1.11%** YoY (\$15.74M → \$15.91M) while E-Commerce edged down **-0.58%** (\$8.46M → \$8.41M).

---

## 7. Customer Segmentation and Lifetime Value

### RFM Segmentation Overview

10,499 active registered customers (excluding Guest `customer_id = 1`) were scored on Recency, Frequency, and Monetary value:

| Segment | Customers | % | Avg Recency | Avg Frequency | Avg Monetary / CLV | Total Revenue |
|---------|-----------|---|-------------|---------------|--------------------|---------------|
| **Loyal Customers** | 2,298 | 21.9% | 20.7 days | 9.98 orders | \$4,289.77 | \$9,857,880.70 |
| At Risk | 1,279 | 12.2% | 67.5 days | 10.25 orders | \$4,513.33 | \$5,772,547.50 |
| Needs Attention | 1,936 | 18.4% | 56.4 days | 6.38 orders | \$2,806.29 | \$5,432,974.27 |
| **Champions** | 845 | 8.1% | 7.7 days | 12.10 orders | \$5,493.27 | \$4,641,814.93 |
| Lost | 1,781 | 17.0% | 209.7 days | 5.44 orders | \$2,399.85 | \$4,274,136.38 |
| Cannot Lose Them | 827 | 7.9% | 165.9 days | 9.73 orders | \$4,257.17 | \$3,520,676.08 |
| New Customers | 1,043 | 9.9% | 8.3 days | 6.26 orders | \$2,720.00 | \$2,836,962.00 |
| Promising | 490 | 4.7% | 29.2 days | 5.00 orders | \$2,216.65 | \$1,086,158.53 |

### Loyalty Tier Behaviour

Across registered customers, **average spend per customer is remarkably uniform** across loyalty tiers (\$3,552.01 Silver to \$3,573.13 Gold; Platinum \$3,567.24; Bronze \$3,568.65). Bronze drives the largest total revenue (\$18.77M across 5,261 customers), showing that loyalty tier progression is currently driven by tenure/assignment rather than spend differentiation.

---

## 8. Inventory and Supply Chain

### Stock-out Rate: 8.02%

8.02% of monthly store × product snapshots recorded zero stock on hand (target <5%), and 15.97% had `reorder_flag = 1`. Closing Inventory Value in December 2025 stood at **\$154,333,822.85**.

### Reorder Point Analysis

ROP was recalculated at a 95% service level (Z = 1.645):

`ROP = (Avg Daily Demand × Lead Time) + 1.645 × σ(demand) × √(Lead Time)`

| ROP Status (1,142 active sold SKUs) | Products | % | Action |
|------------------------------------|----------|---|--------|
| ⚠️ Set Too Low | **325** | 28.5% | **Increase immediately** |
| ✅ Approximately Correct | 287 | 25.1% | No change needed |
| Set Too High | 530 | 46.4% | Review — excess buffer stock |
| No ROP Set (NULL in catalog) | 179 (187 total) | — | Populate calculated ROPs in ERP |

### Deadstock & Transfers

- **Deadstock (90-day rule):** **0 products** met the 90-day zero-sales threshold across active catalog SKUs.
- **Stock Transfers:** 5,000 warehouse-to-store transfers recorded (**4,415 Completed** [679,740 units], 404 In-Transit [64,127 units], 181 Cancelled [28,393 units]).

---

## 9. Supplier Performance

### Overall OTIF: 73.72% (Delivered & Partial POs)

26.28% of delivered/partial purchase orders missed either the promised delivery date or full ordered quantity (industry benchmark: **85%+**). Average actual lead time across delivered POs is **23.1 days**, typically running 1.1–1.9 days behind promised lead times.

**Top 5 Suppliers by OTIF:**

| Supplier | Country | OTIF % | Avg Lead Time | Defect Rate | Total PO Spend |
|----------|---------|--------|---------------|-------------|----------------|
| SunRise Merchandise | USA | 78.80% | 27.1 days | 0.09% | \$3,263,943.36 |
| CoreBridge Distributors | Mexico | 78.60% | 23.3 days | 0.00% | \$3,622,682.58 |
| TerraGoods Co. | USA | 78.51% | 36.3 days | 0.09% | \$4,092,174.41 |
| EastWind Importers | USA | 78.35% | 17.2 days | 0.06% | \$4,086,257.05 |
| QuickShip Traders | China | 77.57% | 25.4 days | 0.12% | \$3,366,221.91 |

**Bottom 5 Suppliers by OTIF:**

| Supplier | Country | OTIF % | Avg Lead Time | Defect Rate | Total PO Spend |
|----------|---------|--------|---------------|-------------|----------------|
| NexGen Distributors | India | 69.91% | 6.4 days | 0.15% | \$4,451,938.75 |
| FreshStart Goods | China | 69.89% | 22.7 days | 0.08% | \$3,865,222.18 |
| SilverBridge Supply | USA | 69.72% | 30.9 days | 0.08% | \$4,396,730.14 |
| BrightPath Wholesale | USA | 69.41% | 19.0 days | 0.28% | \$3,345,011.48 |
| **EverGreen Products** | USA | **68.57%** | 13.4 days | 0.10% | \$4,074,209.26 |

---

## 10. Product Performance and Margin Analysis

### Pareto Analysis & Category Breakdown

- **643 out of 1,142 active sold products (56.3%)** generate 80% of net revenue (mean product revenue: \$42,481.56; median: \$40,340.73; max: \$110,098.87 `Sunscreen SPF50 Grey Lite`; min: \$1,489.71).
- **Top Categories by Revenue & Margin:**
  - **Apparel:** \$5,588,003.72 (**50.49%** margin)
  - **Beauty & Personal:** \$5,063,112.22 (**53.80%** margin — highest margin)
  - **Health & Wellness:** \$4,901,755.62 (**48.15%** margin)
  - **Garden & Outdoor:** \$4,096,416.85 (41.59% margin)
  - **Sports & Outdoors:** \$4,040,219.90 (35.63% margin)
  - **Lowest margins:** Food & Grocery (\$2.86M, **19.11%**) and Electronics (\$3.44M, **25.16%**).

---

## 11. Market Basket Analysis

Apriori algorithm applied at **category level** across 110,524 transactions (min support = 1%):
- **69 frequent itemsets** discovered across the 12 product categories.
- **0 association rules** met both lift ≥ 1.5 and confidence ≥ 30% simultaneously, indicating that category-level purchasing is broadly independent.
- **Next step:** Run SKU-level Apriori on top 200 products within high-velocity categories (Apparel, Beauty & Personal, Health & Wellness) to extract actionable e-commerce bundle recommendations.

---

## 12. Strategic Recommendations

| Priority | Recommendation | Owner | Target KPI |
|----------|---------------|-------|------------|
| 🔴 Immediate | Update ROP upward for 325 under-set SKUs & set 187 NULL ROPs | Supply Chain | Stock-out rate 8.02% → <5% |
| 🔴 Immediate | Win-back campaign for At Risk (1,279) & Cannot Lose (827) | CRM / Marketing | Protect \$9.29M revenue |
| 🔴 Immediate | Reactivation campaign for 1,781 Lost customers | CRM / Marketing | Recover share of \$4.27M |
| 🟡 Medium | Formal OTIF & defect-rate QBRs with Bottom 5 suppliers | Procurement | Lift OTIF 73.72% → 85%+ |
| 🟡 Medium | Audit Midwest (28.17% margin) & West (35.94%) assortment vs East (46.97%) | Merchandising | Lift regional gross margin |
| 🟢 Long-term | SKU-level Market Basket modelling & loyalty-tier spend perks | Analytics / Digital | Grow repeat AOV & retention |

---

## 13. Limitations and Assumptions

- **Synthetic dataset:** Generated with fixed seed 42; patterns reflect simulated business rules.
- **No operating cost data:** Margins reflect Gross Margin only (excluding store rent, payroll, logistics).
- **2-year observation window:** Historical CLV is compressed to 2024–2025; treat as directional.
- **Partial Cash-to-Cash cycle:** DIO is calculable; DSO and DPO require AR/AP payment-term tables.
- **Power BI binary:** DAX measures and page specs are documented in `dashboard/dax_measures/dax_measures.txt`, alongside `dashboard/RetailIQ_Interactive_Dashboard.html` and preview PNGs.

---

## 14. Appendix — KPI Reference

| KPI | Verified Value |
|-----|----------------|
| Gross Revenue | \$50,741,361.71 |
| Net Revenue | \$48,513,942.16 |
| Net Revenue after Returns | \$47,321,908.78 |
| COGS | \$29,265,460.56 |
| Gross Profit | \$19,248,481.60 |
| Gross Profit Margin | 39.68% |
| Discount Rate | 4.39% |
| Average Order Value | \$438.94 |
| Return Rate | 3.00% |
| Stock-out Rate | 8.02% |
| Overall OTIF Rate | 73.72% |
| Average Actual Lead Time | 23.1 days |

---

*RetailIQ Executive Report | Apex Retail Corporation | Tharindu Perera | December 2026*
