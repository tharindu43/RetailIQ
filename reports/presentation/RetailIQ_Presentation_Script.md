# RetailIQ — Presentation Slide Deck
## Apex Retail Corporation | Analytics Findings & Recommendations

---

**Presenter:** Tharindu Perera, Data Analytics Intern  
**Audience:** Apex Retail Senior Leadership Team  
**Date:** December 2026  
**Deliverables:** PDF Slide Deck (`RetailIQ_Presentation.pdf`) + Speaker Script (`RetailIQ_Presentation_Script.md`)

---

## SLIDE 1 — Title Slide

### RetailIQ
#### Retail Sales & Inventory Performance Analytics
**Apex Retail Corporation | January 2024 – December 2025**

Tharindu Perera | Data Analytics Intern  
December 2026

> 🎤 *"Good morning / afternoon. Over the past 8 weeks I built RetailIQ — an end-to-end analytics pipeline for Apex Retail Corporation covering 805,928 database records across two full years."*

---

## SLIDE 2 — The Business Problems

### Six Operational Blind Spots

1. Store stock-outs (8.02%) occurring alongside poorly calibrated reorder points
2. Potential deadstock tying up working capital
3. Supplier delays and short deliveries (73.72% OTIF vs 85%+ benchmark)
4. Fragmented reporting across 25 stores and 4 warehouses
5. Limited visibility into customer churn risk and lifetime value
6. Regional and category margin blind spots

---

## SLIDE 3 — Data & Platform Architecture

### 805,928 Database Records Across 13 Relational Tables

- **Stores & Network:** 25 stores, 4 regions, 4 warehouses, 35 suppliers
- **Catalog & Customers:** 1,200 products (1,142 active), 10,501 customer records (10,500 Registered + 1 Guest)
- **Transactions:** 111,080 sales (110,524 completed, 556 cancelled), 298,939 line items, 8,968 returns
- **Supply Chain:** 362,160 monthly inventory snapshots, 8,000 purchase orders, 5,000 stock transfers
- **Stack:** Python 3.12 · SQLite · SQL · Jupyter · mlxtend · ReportLab · Interactive BI Dashboard + Power BI DAX

---

## SLIDE 4 — Headline Financial Numbers

| KPI | Verified Value | Context |
|-----|----------------|---------|
| **Gross Revenue** | \$50.74M | 4.39% avg discount (\$2.23M) |
| **Net Revenue** | **\$48.51M** | 2024: \$24.19M → 2025: \$24.32M (+0.52% YoY) |
| **Gross Profit** | **\$19.25M** | **39.68%** Gross Margin |
| **Completed Orders** | **110,524** | AOV: **\$438.94** |
| **Return Rate** | **3.00%** | \$1.19M refunded; #1 reason: Defective (30.16%) |

> 🎤 *"Revenue held steady at \$24.2M in 2024 and \$24.3M in 2025 with stable ~39.7% gross margins. However, drilling below the headline reveals major regional and supply-chain gaps."*

---

## SLIDE 5 — Regional & Channel Performance

### East Leads by 18.80 Percentage Points on Margin

| Region | Net Revenue | Gross Profit | Margin % | Orders | AOV |
|--------|-------------|--------------|----------|--------|-----|
| 🏆 **East** | **\$15.56M** | \$7.31M | **46.97%** | 31,261 | \$497.81 |
| South | \$14.16M | \$5.93M | 41.92% | 30,999 | \$456.75 |
| Midwest | \$9.64M | \$2.72M | **28.17%** | 26,130 | \$369.11 |
| West | \$9.15M | \$3.29M | 35.94% | 22,134 | \$413.31 |

- **Top Revenue Store:** Apex East Philadelphia (\$2.29M, 46.96% margin, \$433.39/sqft)
- **Highest Sales Density:** Apex Midwest Indianapolis (\$515.05/sqft) & Apex East Providence (\$491.32/sqft)
- **Channel Parity:** In-Store \$31.65M (65.2%, +1.11% YoY) vs E-Commerce \$16.87M (34.8%, -0.58% YoY); ~39.7% margin and ~\$439 AOV on both channels.

---

## SLIDE 6 — Customer Segmentation (RFM & Historical CLV)

### \$9.29M Sitting in At-Risk & Cannot-Lose Segments

| Segment | Customers | Avg Recency | Avg Freq | Avg CLV | Total Revenue |
|---------|-----------|-------------|----------|---------|---------------|
| Loyal Customers | 2,298 | 21 days | 10.0 | \$4,290 | \$9.86M |
| At Risk ⚠️ | 1,279 | 68 days | 10.3 | \$4,513 | \$5.77M |
| Needs Attention | 1,936 | 56 days | 6.4 | \$2,806 | \$5.43M |
| Champions 🌟 | 845 | 8 days | 12.1 | \$5,493 | \$4.64M |
| Lost 🔴 | 1,781 | 210 days | 5.4 | \$2,400 | \$4.27M |
| Cannot Lose Them ⚠️ | 827 | 166 days | 9.7 | \$4,257 | \$3.52M |
| New Customers | 1,043 | 8 days | 6.3 | \$2,720 | \$2.84M |
| Promising | 490 | 29 days | 5.0 | \$2,217 | \$1.09M |

> 🎤 *"Note also that average spend across Bronze, Silver, Gold, and Platinum tiers is flat (\$3,552–\$3,573/customer), meaning our loyalty programme should reward spend velocity more directly."*

---

## SLIDE 7 — Inventory Health & Reorder Point Audit

### 8.02% Stock-out Rate Driven by Under-Set ROPs

- **325 active SKUs (28.5%)** have Reorder Points set too low relative to statistical 95% service-level demand (`Z = 1.645`).
- **530 SKUs (46.4%)** are set too high; **287 SKUs (25.1%)** are calibrated properly.
- **187 catalog SKUs (179 active sold)** have `NULL` reorder_point in the product master table.
- **0 SKUs** met the 90-day deadstock rule — catalog velocity is healthy; stock-out prevention is the main inventory lever.

---

## SLIDE 8 — Supplier Performance & Returns Quality

### 73.72% Overall OTIF vs 85%+ Industry Benchmark

- **Average Actual Lead Time:** 23.1 days (~1.1–1.9 days behind promised lead times)
- **Best OTIF:** SunRise Merchandise (78.80%), CoreBridge Distributors (78.60%, 0.00% defect rate)
- **Bottom 5 (<70% OTIF):** EverGreen Products (68.57%), BrightPath Wholesale (69.41%, 0.28% defect rate), SilverBridge Supply (69.72%), FreshStart Goods (69.89%), NexGen Distributors (69.91%)
- **Returns Link:** **Defective** is the #1 return reason (**30.16%** / 2,705 returns / \$364K refunded), ahead of Changed Mind (25.03%).

---

## SLIDE 9 — Product Margin & Market Basket Analysis

- **Pareto Distribution:** **643 of 1,142 active sold SKUs (56.3%)** generate 80% of revenue.
- **Category Leaders:** Apparel (\$5.59M, 50.49% margin), Beauty & Personal (\$5.06M, 53.80% margin), Health & Wellness (\$4.90M, 48.15% margin).
- **Lowest Margin Categories:** Food & Grocery (19.11%), Electronics (25.16%).
- **Market Basket (Apriori):** 69 frequent category itemsets found; 0 category rules satisfied both lift ≥ 1.5 and confidence ≥ 30% simultaneously → recommend SKU-level Apriori next.

---

## SLIDE 10 — Prioritised Action Plan

| Priority | Action | Owner | Target Impact |
|----------|--------|-------|---------------|
| 🔴 0–30 Days | Raise ROP on 325 under-set SKUs + configure 187 NULL ROPs | Supply Chain | Stock-out rate 8.02% → <5% |
| 🔴 0–30 Days | Launch retention offers for At Risk & Cannot Lose Them | CRM / Marketing | Protect \$9.29M customer revenue |
| 🟡 1–3 Months | Run QBRs with Bottom 5 suppliers & enforce OTIF targets | Procurement | OTIF 73.72% → 85%+ |
| 🟡 3–6 Months | Replicate East product mix/pricing in Midwest & West | Merchandising | Close 18.80 pp margin gap |
| 🟢 3–6 Months | Deploy SKU-level Market Basket cross-sell bundles | Analytics / Digital | Grow multi-item AOV |

---

*Questions & Discussion — Full code, SQL scripts, PDF reports, and interactive BI dashboard available at `github.com/tharindu43/RetailIQ`.*
