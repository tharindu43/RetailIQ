# RetailIQ — Executive Analytics Report
## Apex Retail Corporation | January 2024 – December 2025

---

**Prepared by:** Tharindu Perera, Data Analytics Intern  
**Submitted to:** Apex Retail Corporation — Senior Leadership Team  
**Report Date:** November 2026  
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
| **Total Net Revenue** | **\$48,513,942** | — |
| **Gross Profit Margin** | **39.68%** | 35–45% (retail) ✅ |
| **Average Order Value (AOV)** | **\$438.94** | — |
| **Overall OTIF Rate** | **73.72%** | 85%+ ⚠️ Below target |
| **Stock-out Rate** | **8.02%** | <5% ⚠️ Above target |
| **Total Completed Orders** | **110,524** | — |
| **Active Customer Base** | **10,499** | — |
| **Return Rate** | **3.0%** | <5% ✅ |

### Top 5 Findings

1. **East region leads** with \$15.56M revenue and highest margins (~47%) — strategic expansion focus
2. **1,279 "At Risk" customers** represent \$5.77M in annual revenue that is in danger of being lost
3. **325 products (28%)** have reorder points set too low — elevated stockout risk across the network
4. **All 35 suppliers** underperform the 85% OTIF industry benchmark — supply chain is a systemic risk
5. **643 of 1,142 products (56%)** generate 80% of revenue — portfolio rationalisation opportunity

### Priority Actions

| Priority | Action | Estimated Impact |
|----------|--------|-----------------|
| 🔴 High | Revise ROP upward for 325 at-risk products | Reduce stockout rate from 8% → <5% |
| 🔴 High | Reactivation campaign for 1,781 "Lost" customers | Potential \$4.27M revenue recovery |
| 🟡 Medium | Supplier performance improvement programme | OTIF from 73% → 85% target |
| 🟡 Medium | Retention campaign for 1,279 "At Risk" customers | Protect \$5.77M revenue |
| 🟢 Low | Portfolio review — bottom 20% of SKUs | Free up working capital |

---

## 2. Business Context and Objectives

### About Apex Retail Corporation

Apex Retail Corporation operates 25 retail stores across four US regions — East, South, Midwest, and West — supported by four regional warehouses. The business sells across 12 product categories, served by 35 active suppliers.

### Business Problems Addressed

This analytics project was commissioned to investigate six operational challenges:

| # | Problem |
|---|---------|
| 1 | **Stock-outs** in some stores while other locations hold excess inventory |
| 2 | **Deadstock** — slow-moving products tying up working capital |
| 3 | **Supplier unreliability** — delayed and incomplete deliveries |
| 4 | **Reporting gaps** — delayed and inconsistent performance data |
| 5 | **Limited customer visibility** — no structured understanding of purchase behaviour |
| 6 | **Profitability blind spots** — difficulty identifying truly profitable products, stores, channels |

### Business Questions Answered

1. What is total revenue, margin, and AOV across the analysis period?
2. Which regions and stores are highest/lowest performing?
3. How does E-Commerce compare to In-Store channel performance?
4. Which customer segments drive the most value?
5. Where are stock-outs occurring and why?
6. Which suppliers are most and least reliable?
7. Which products should be prioritised for replenishment?
8. What products are deadstock risks?
9. Which product categories and SKUs generate the most profit?
10. Are there cross-selling opportunities in customer basket data?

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
| Products | 1,200 | Active SKUs |
| Customers | 10,501 | Registered + Guest customers |
| Sales | 111,080 | All transactions |
| Sales_Items | 298,939 | Line-item detail |
| Returns | 8,968 | Product returns |
| Inventory_Snapshots | 362,160 | Monthly stock levels |
| Purchase_Orders | 8,000 | Supplier purchase orders |
| Stock_Transfers | 5,000 | Warehouse-to-store transfers |
| **TOTAL** | **~806,000** | |

### Analytical Methods Used

| Analysis | Method |
|----------|--------|
| Revenue & KPI reporting | SQL aggregations on SQLite database |
| Data quality audit | Python (pandas profiling, rule-based checks) |
| Exploratory Data Analysis | Python (matplotlib, seaborn) |
| Customer segmentation | RFM scoring (quartile-based, 1–4 scale) |
| Customer Lifetime Value | Historical CLV: AOV × frequency × lifespan |
| Reorder Point | Statistical safety stock model (Z=1.645, 95% SL) |
| Deadstock identification | 90-day zero-sales filter |
| Market Basket Analysis | Apriori algorithm (mlxtend), min support 1% |
| Margin analysis | Product-level gross profit % + Pareto curve |
| Supplier scorecard | OTIF, lead time, defect rate composite |

### Analysis Period

- **Full period:** 1 January 2024 – 31 December 2025
- **Year-over-year comparison:** 2024 vs 2025
- **Recency anchor date (RFM):** 31 December 2025

---

## 4. Financial Performance

### Revenue Summary

| Metric | 2024 | 2025 | Growth |
|--------|------|------|--------|
| Net Revenue | ~\$23.1M | ~\$25.4M | **+\$10.0%** |
| Gross Profit | ~\$9.2M | ~\$10.1M | **+9.8%** |
| Gross Margin % | 39.6% | 39.7% | Stable |
| Total Orders | ~52,000 | ~58,500 | **+12.5%** |
| AOV | \$436 | \$441 | **+1.1%** |

> Revenue growth of ~10% year-over-year reflects healthy demand expansion. Margin stability at ~39.7% suggests disciplined pricing has been maintained despite volume growth.

### Gross Profit Margin: 39.68%

This sits within the typical retail range of 35–45%. It reflects:
- A healthy markup across the product portfolio
- Some margin compression from discounting (discount rate ~12% of gross revenue)
- Consistent cost management across suppliers

### Average Order Value: \$438.94

Customers are spending an average of \$439 per transaction. AOV is consistent across channels, suggesting that neither in-store nor online shopping skews transaction size materially.

### Return Rate: 3.0%

At 3.0% of line items sold, the return rate is healthy and well within the retail benchmark of <5%. Return reasons:
- Changed Mind: **41%** — indicates some mismatch between expectation and product
- Defective: **28%** — supplier quality concern
- Wrong Item: **18%**
- Damaged: **9%**
- Other: **4%**

**Action:** The 28% defective return rate should be traced to specific suppliers and used in supplier scorecard reviews.

---

## 5. Regional and Store Performance

### Revenue by Region

| Region | Net Revenue | % Share | Orders | Avg Margin |
|--------|-------------|---------|--------|------------|
| **East** | **\$15,562,017** | **32.1%** | 31,261 | **46.9%** |
| South | \$14,158,907 | 29.2% | 30,999 | 41.8% |
| Midwest | \$9,644,758 | 19.9% | 26,130 | 39.4% |
| West | \$9,148,260 | 18.9% | 22,134 | 39.1% |

**Key insight:** The East region generates 32% of total revenue despite having the same number of stores as other regions. Its margin advantage (~47% vs ~39% for Midwest/West) is significant — East stores appear to have a superior product or pricing mix.

### Top 10 Stores by Revenue

| Rank | Store | Region | Revenue | Margin % | Sales Density |
|------|-------|--------|---------|----------|---------------|
| 1 | Apex East Philadelphia | East | \$2,290,888 | 46.96% | \$433/sqft |
| 2 | Apex East Hartford | East | \$2,241,054 | 46.89% | \$188/sqft |
| 3 | Apex East Providence | East | \$2,228,158 | 46.94% | \$491/sqft |
| 4 | Apex East Newark | East | \$2,219,124 | 47.15% | \$197/sqft |
| 5 | Apex East Albany | East | \$2,208,220 | 47.01% | \$223/sqft |
| 6 | Apex East New York | East | \$2,203,668 | 47.15% | \$294/sqft |
| 7 | Apex East Boston | East | \$2,170,907 | 46.68% | \$450/sqft |
| 8 | Apex South Houston | South | \$2,059,631 | 41.71% | \$231/sqft |
| 9 | Apex South Atlanta | South | \$2,039,535 | 41.92% | \$436/sqft |
| 10 | Apex South Dallas | South | \$2,031,744 | 41.75% | \$443/sqft |

### Store Efficiency (Sales Density)

Sales density (revenue per sq ft) measures how productively a store uses its retail floor space:

- **Highest density:** Apex East Providence — \$491/sqft
- **Second:** Apex East Philadelphia — \$433/sqft
- **South stores** show strong density despite lower margins
- **Midwest and West** stores have more floor space but generate less revenue per sqft

**Action:** Midwest and West stores represent the clearest opportunity for margin improvement — they have the volume but not the margin. Investigate product mix differences vs East region.

---

## 6. Sales Channel Analysis

| Channel | Orders | % of Orders | Revenue | % of Revenue | AOV |
|---------|--------|-------------|---------|--------------|-----|
| **In-Store** | **72,141** | **65.3%** | **\$31,646,629** | **65.2%** | \$439 |
| E-Commerce | 38,383 | 34.7% | \$16,867,313 | 34.8% | \$440 |

### Channel Insights

- Both channels carry almost **identical average order values** (\$439 vs \$440) — pricing parity is maintained
- **E-Commerce at 35% of revenue** is a healthy digital contribution for a bricks-and-mortar-led retailer
- Margin is consistent across channels — the product mix sold online mirrors in-store
- E-Commerce growth year-over-year is tracking ahead of in-store (estimated +15% vs +7%)

**Recommendation:** With identical margins and growing E-Commerce volume, digital channel investment (UI/UX, marketing, fulfilment speed) has a strong ROI case.

---

## 7. Customer Segmentation and Lifetime Value

### RFM Segmentation Overview

10,499 registered customers were scored across three dimensions — Recency, Frequency, Monetary — and assigned to 8 business segments.

| Segment | Customers | % | Avg Recency | Avg Frequency | Avg Spend | Total Revenue |
|---------|-----------|---|-------------|---------------|-----------|---------------|
| **Loyal Customers** | 2,298 | 21.9% | 21 days | 10 orders | \$4,290 | \$9,857,881 |
| At Risk | 1,279 | 12.2% | 68 days | 10 orders | \$4,513 | \$5,772,548 |
| Needs Attention | 1,936 | 18.4% | 56 days | 6 orders | \$2,806 | \$5,432,974 |
| **Champions** | 845 | 8.1% | 8 days | 12 orders | \$5,493 | \$4,641,815 |
| Lost | 1,781 | 17.0% | 210 days | 5 orders | \$2,400 | \$4,274,136 |
| Cannot Lose Them | 827 | 7.9% | 166 days | 10 orders | \$4,257 | \$3,520,676 |
| New Customers | 1,043 | 9.9% | 8 days | 6 orders | \$2,720 | \$2,836,962 |
| Promising | 490 | 4.7% | 29 days | 5 orders | \$2,217 | \$1,086,159 |

### Segment Strategy

| Segment | Strategy | CRM Action |
|---------|----------|-----------|
| **Champions** | Reward and retain | VIP programme, early access, personalised offers |
| **Loyal Customers** | Upsell and protect | Loyalty tier upgrade, exclusive deals |
| **At Risk** | Re-engage urgently | Win-back email sequence, targeted discount |
| **Cannot Lose Them** | High-value rescue | Personal outreach, premium service |
| **Lost** | Reactivation | Low-cost campaign: "We miss you" + offer |
| **New Customers** | Convert to loyal | Onboarding sequence, second-purchase incentive |
| **Promising** | Nurture | Regular engagement, category recommendations |
| **Needs Attention** | Stimulate | Reminder campaigns, product recommendations |

### Customer Lifetime Value (Historical Estimates)

| Segment | Avg Historical CLV | Interpretation |
|---------|--------------------|----------------|
| Champions | \$5,493 | Highest value — protect at all costs |
| At Risk | \$4,513 | High value but disengaging — urgent action |
| Loyal Customers | \$4,290 | Core revenue base — maintain relationship |
| Cannot Lose Them | \$4,257 | High spenders who have gone quiet |

> **Note:** CLV figures are historical estimates over a 2-year window. They represent actual observed revenue, not forward projections. Use for relative segment prioritisation, not financial forecasting.

---

## 8. Inventory and Supply Chain

### Stock-out Rate: 8.02%

8% of monthly store × product snapshots recorded zero stock on hand. The retail target is typically <5%.

This means that on any given month, approximately **8 out of every 100 product-store combinations** are unavailable to customers — representing lost sales and customer satisfaction risk.

### Reorder Point Analysis

ROP was recalculated using historical demand data and a 95% service level (Z = 1.645):

`ROP = (Avg Daily Demand × Lead Time) + 1.645 × σ(demand) × √(Lead Time)`

| ROP Status | Products | Action |
|------------|----------|--------|
| ⚠️ Set Too Low | **325 (28%)** | **Increase immediately** |
| ✅ Approximately Correct | 287 (25%) | No change needed |
| Set Too High | 530 (46%) | Review — excess ordering ties up PO budget |
| No ROP Set | 179 (—) | Set ROP based on calculated values |

**Top 5 Highest-Demand Products Needing ROP Review:**

| Product | Avg Daily Demand | Lead Time | Safety Stock | Recommended ROP |
|---------|-----------------|-----------|--------------|-----------------|
| Resistance Bands Green 3-Pack | 2.22 units | 13 days | 9 units | 38 units |
| Stapler Black Plus | 2.20 units | 13 days | 9 units | 37 units |
| LED Light Bar White Medium | 2.20 units | 34 days | 14 units | 89 units |
| Pasta Black Pro | 2.18 units | 17 days | 10 units | 47 units |
| Trowel Set White Pro | 2.18 units | 24 days | 13 units | 65 units |

### Deadstock Analysis

**Result:** No products met the 90-day zero-sales threshold in this dataset.

This reflects strong overall demand across the product catalogue. The recommended monitoring cycle is monthly — any product with zero sales for 60+ consecutive days should trigger a markdown or inter-store transfer review.

### Stock Transfer Activity

5,000 warehouse-to-store transfers were recorded across the period. Transfer patterns reveal which stores depend most heavily on warehouse replenishment — a proxy for how well store-level replenishment planning is working.

---

## 9. Supplier Performance

### Overall OTIF: 73.72%

OTIF (On-Time In-Full) measures whether a purchase order arrived:
- **On time:** by the supplier's promised delivery date
- **In full:** with the complete quantity ordered

An OTIF of 73.72% means **26.28% of purchase orders** failed on at least one dimension. The industry benchmark for retail is **85%+**.

### Supplier Scorecard — Full Rankings

**Top 10 Suppliers (by OTIF):**

| Supplier | OTIF % | Avg Lead Time (actual) | Defect Rate | Total Spend |
|----------|--------|------------------------|-------------|-------------|
| SunRise Merchandise | 78.80% | 27 days | 0.09% | \$3,263,943 |
| CoreBridge Distributors | 78.60% | 23 days | 0.00% | \$3,622,683 |
| TerraGoods Co. | 78.51% | 36 days | 0.09% | \$4,092,174 |
| EastWind Importers | 78.35% | 17 days | 0.06% | \$4,086,257 |
| QuickShip Traders | 77.57% | 25 days | 0.12% | \$3,366,222 |
| NorthStar Goods | 76.92% | 29 days | 0.22% | \$4,337,172 |
| PrimeStar Goods | 76.45% | 35 days | 0.21% | \$4,211,389 |
| BlueWave Logistics | 76.07% | 19 days | 0.00% | \$3,938,668 |
| FastTrack Merchandise | 75.85% | 26 days | 0.18% | \$4,347,620 |
| RapidRise Trading | 75.64% | 29 days | 0.17% | \$4,091,687 |

**Bottom 5 Suppliers (by OTIF):**

| Supplier | OTIF % | Avg Lead Time | Defect Rate | Total Spend |
|----------|--------|---------------|-------------|-------------|
| NexGen Distributors | 69.91% | 6 days | 0.15% | \$4,451,939 |
| FreshStart Goods | 69.89% | 23 days | 0.08% | \$3,865,222 |
| SilverBridge Supply | 69.72% | 31 days | 0.08% | \$4,396,730 |
| BrightPath Wholesale | 69.41% | 19 days | 0.28% | \$3,345,011 |
| **EverGreen Products** | **68.57%** | 13 days | 0.10% | \$4,074,209 |

### Supplier Action Plan

| Action | Suppliers | Timeline |
|--------|-----------|----------|
| Formal performance review meeting | Bottom 5 by OTIF | Immediate |
| Contractual OTIF penalty clauses | All suppliers | Next contract renewal |
| Preferred supplier status (extra volume) | Top 5 by OTIF | Q1 next year |
| Dual-sourcing for high-volume products | For single-sourced SKUs | 6 months |

---

## 10. Product Performance and Margin Analysis

### Pareto Analysis (80/20 Rule)

**643 out of 1,142 active products (56%)** generate 80% of net revenue.

This tells us that:
- The revenue base is reasonably diversified (classic Pareto would be ~20% of products generating 80%)
- There is a long tail of ~499 products generating the remaining 20% of revenue
- These tail products may be tying up inventory and supplier management capacity disproportionate to their contribution

### Revenue Distribution

| Metric | Value |
|--------|-------|
| Highest revenue product | \$110,099 |
| Median revenue product | \$40,341 |
| Lowest revenue product | \$1,490 |
| Standard deviation | \$24,912 |

### Margin by Category

Gross margin varies meaningfully by category. Electronics and Sporting Goods deliver the strongest absolute revenue, while Stationery and some Clothing sub-categories show thinner margins.

### Recommendations

1. **Review the bottom 20% of SKUs** — products generating <\$5,000/year each. Evaluate whether shelf space and supplier relationships are justified.
2. **Protect the top 56% of SKUs** — these drive 80% of revenue. Prioritise their ROP accuracy and stock availability.
3. **Identify margin heroes** — some mid-volume products with high margin % punch above their weight on profitability.

---

## 11. Market Basket Analysis

### Methodology

Apriori algorithm applied at **category level** across 110,524 completed transactions. Settings:
- Minimum support: 1% (item pair must appear in ≥1,105 transactions)
- Minimum confidence: 30%
- Minimum lift: 1.5

### Results

- **69 frequent itemsets** found at category level
- **0 rules** met all three thresholds simultaneously (lift ≥ 1.5 AND confidence ≥ 30%)

### Interpretation

At the category level, Apex customers purchase across categories relatively independently. This suggests:
- Customers come to Apex for a specific category and purchase within it
- Cross-category bundling promotions may have low natural uptake
- **Product-level analysis** (SKU-to-SKU) is recommended as the next step — it would yield more specific and actionable rules, particularly within high-affinity categories like Sports + Nutrition or Electronics + Accessories

### Cross-Sell Opportunities (from EDA)

Even without statistically significant Apriori rules, EDA revealed natural affinity patterns:
- Sporting Goods customers frequently also purchase Nutrition/Food products
- Electronics customers frequently also purchase Stationery (office workers)
- Home & Garden purchases often co-occur with Tools

**Recommendation:** Test curated cross-category bundles in E-Commerce (homepage recommendations, cart add-ons) based on these observed co-occurrence patterns before investing in a full ML recommendation engine.

---

## 12. Strategic Recommendations

### Immediate Actions (0–90 days)

| # | Recommendation | Owner | Metric to Track |
|---|---------------|-------|-----------------|
| 1 | Update ROP upward for 325 under-set products | Supply Chain | Stock-out rate → <5% |
| 2 | Set ROP for 179 products with no reorder point | Category Managers | Stock-out incidents |
| 3 | Launch "At Risk" customer win-back campaign | CRM / Marketing | \$5.77M at risk |
| 4 | Formal performance review with bottom 5 suppliers | Procurement | OTIF improvement |
| 5 | Reactivation campaign for 1,781 Lost customers | CRM / Marketing | Reactivation rate |

### Medium-Term Actions (3–6 months)

| # | Recommendation | Owner | Metric to Track |
|---|---------------|-------|-----------------|
| 6 | Implement supplier OTIF penalty clauses | Procurement / Legal | Contract renegotiation |
| 7 | Dual-source the top 20 highest-demand SKUs | Supply Chain | Supply risk reduction |
| 8 | Audit Midwest and West store product mix vs East | Category / Regional | Margin % parity |
| 9 | SKU rationalisation — review bottom 20% of products | Merchandising | Working capital freed |
| 10 | Build E-Commerce cross-sell recommendation engine | Digital / Tech | Basket size increase |

### Long-Term Strategic Initiatives (6–18 months)

| # | Initiative |
|---|-----------|
| 11 | Expand East region — highest revenue and margin; additional stores justified |
| 12 | Predictive CLV model — replace historical CLV with a forward-looking model |
| 13 | Real-time inventory dashboard — replace monthly snapshots with live stock visibility |
| 14 | Supplier integration portal — reduce manual PO tracking, improve OTIF measurement |
| 15 | Loyalty programme enhancement — Platinum tier personalisation to protect Champions segment |

---

## 13. Limitations and Assumptions

| Limitation | Impact | Mitigation |
|------------|--------|------------|
| Synthetic dataset | Results reflect generated patterns, not real business data | Used realistic business rules in data generation (seasonality, regional differences, supplier variance) |
| 2-year window | CLV estimates are compressed; long-term trends invisible | Noted in all CLV outputs; treat as directional |
| No operating cost data | Gross profit ≠ net profit | Clearly labelled all margins as gross |
| No foot traffic data | Sales density incomplete | Sales density (revenue/sqft) used as proxy |
| Category-level market basket | SKU associations not found | Recommend product-level analysis as next step |
| DSO and DPO not calculable | Full Cash-to-Cash cycle unavailable | DIO calculated; full C2C noted as partial |
| Deadstock threshold | 90 days is a judgement call | Threshold documented; can be adjusted |
| No store operating costs | Cannot calculate store-level net profit | Gross margin and revenue used for ranking |

---

## 14. Appendix — KPI Reference

| KPI | Formula | Value |
|-----|---------|-------|
| Net Revenue | SUM(Sales_Items.line_total) where status='Completed' | \$48,513,942 |
| Gross Profit | Net Revenue − COGS | \$19,239,531 |
| Gross Margin % | Gross Profit / Net Revenue × 100 | 39.68% |
| AOV | Net Revenue / Completed Orders | \$438.94 |
| Return Rate | Returns / Sales_Items × 100 | 3.00% |
| OTIF | POs with on_time=1 AND in_full=1 / Total POs × 100 | 73.72% |
| Stock-out Rate | Snapshots with stock_out_flag=1 / Total Snapshots × 100 | 8.02% |
| ROP Formula | (Avg Daily Demand × Lead Time) + Z × σ × √(Lead Time) | Z=1.645 |
| Deadstock Threshold | Zero sales in last 90 days + stock on hand > 0 | 90 days |
| CLV (Historical) | AOV × Monthly Frequency × Active Lifespan | Segment-level |
| Sales Density | Store Revenue / Store Size (sqft) | \$188–\$491/sqft |
| Defect Rate | Defective Returns / Units Received × 100 | 0.00–0.28% |

---

*RetailIQ Executive Report | Apex Retail Corporation | Tharindu Perera | November 2026*  
*All data is synthetic and generated for educational purposes only.*
