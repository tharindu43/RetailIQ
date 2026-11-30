# RetailIQ — Presentation Slide Deck
## Apex Retail Corporation | Analytics Findings & Recommendations

---

**Presenter:** Tharindu Perera, Data Analytics Intern  
**Audience:** Apex Retail Senior Leadership Team  
**Date:** November 2026  
**Duration:** 25–30 minutes (20 slides)

> *Use this document as a speaker script and slide-by-slide guide. Convert to PowerPoint using the section headers as slide titles.*

---

---

## SLIDE 1 — Title Slide

### RetailIQ
#### Retail Sales & Inventory Performance Analytics
**Apex Retail Corporation | January 2024 – December 2025**

Tharindu Perera | Data Analytics Intern  
November 2026

> 🎤 *"Good morning / afternoon. I'm Tharindu Perera, and over the past 8 weeks I've been building RetailIQ — an end-to-end analytics solution for Apex Retail. Today I'll walk you through what the data tells us, and more importantly, what we should do about it."*

---

---

## SLIDE 2 — Agenda

### What We'll Cover Today

1. The business problems we set out to solve
2. How we analysed the data
3. The numbers — financial performance
4. Where we win and where we don't — regional and store insights
5. Who our customers really are — segmentation
6. Supply chain: our biggest risk area
7. Products — what's driving revenue vs what's dragging it
8. What we recommend — prioritised action plan

> 🎤 *"I'll keep this practical. Every chart and table connects back to a decision you can make. We have about 25 minutes, and I've left 10 minutes for questions at the end."*

---

---

## SLIDE 3 — The Business Problem

### Why RetailIQ Exists

**We had six operational blind spots:**

| # | Problem |
|---|---------|
| 1 | 📦 Stock-outs in some stores while others hold excess |
| 2 | 💀 Deadstock products tying up working capital |
| 3 | 🚚 Supplier delays we couldn't see or measure |
| 4 | 📊 No consistent, timely performance reporting |
| 5 | 👥 No structured view of customer behaviour |
| 6 | 💰 Unable to identify which products, stores, channels are truly profitable |

> 🎤 *"These weren't hypothetical problems. They were costing us money every month — through lost sales from stock-outs, capital tied up in dead inventory, and missed opportunities with our best customers."*

---

---

## SLIDE 4 — The Data

### What We Analysed

```
806,000+ database records
13 tables
25 stores | 4 regions | 4 warehouses
35 suppliers | 1,200 products | 10,500 customers
January 2024 – December 2025 (2 full years)
```

**Tools used:** Python · pandas · SQL · SQLite · Jupyter Notebooks · Power BI

> 🎤 *"The dataset covers every transaction, every stock snapshot, every purchase order, and every customer interaction over two years. We built a SQLite database and ran over 29 KPI queries against it, then validated everything independently."*

---

---

## SLIDE 5 — Headline Numbers

### The Business at a Glance

| | |
|-|-|
| 💵 **Total Net Revenue** | **\$48.5 Million** |
| 📈 **Gross Profit Margin** | **39.68%** |
| 🛒 **Avg Order Value** | **\$438.94** |
| ✅ **Completed Orders** | **110,524** |
| 👥 **Active Customers** | **10,499** |
| 🔄 **Return Rate** | **3.0%** |

**Revenue grew ~10% from 2024 to 2025.**  
**Margin held stable at ~39.7% — pricing discipline is working.**

> 🎤 *"The headline is positive. \$48.5 million across two years, healthy margin, growing order volumes. But averages hide the real story — and the real story is in the segments."*

---

---

## SLIDE 6 — Regional Performance

### East Dominates. The Gap Is Bigger Than It Looks.

| Region | Revenue | Margin | Key Insight |
|--------|---------|--------|-------------|
| 🏆 **East** | **\$15.6M** | **46.9%** | Best margin in the network |
| South | \$14.2M | 41.8% | Strong volume, lower margin |
| Midwest | \$9.6M | 39.4% | Under-indexed — growth opportunity |
| West | \$9.1M | 39.1% | Fewest stores, lowest revenue |

**The East margin advantage is 7+ percentage points above Midwest and West.**

> 🎤 *"This isn't just about revenue. The East region generates 32% of total revenue AND has a 7-point margin advantage over Midwest and West. That's a \$1M+ annual profit difference from margin alone. We need to understand what East is doing differently and replicate it."*

---

---

## SLIDE 7 — Store Performance

### Top Performers and What Makes Them Different

**Top 3 Stores:**

| Store | Revenue | Margin | Sales Density |
|-------|---------|--------|---------------|
| Apex East Philadelphia | \$2.29M | 47.0% | \$433/sqft |
| Apex East Hartford | \$2.24M | 46.9% | \$188/sqft |
| Apex East Providence | \$2.23M | 46.9% | \$491/sqft |

**Key observation:** Providence generates \$491 of revenue per square foot — the most efficient store in the network. Hartford generates \$188/sqft with similar revenue, using 2.6× more floor space.

> 🎤 *"Sales density is our most honest efficiency metric. Providence and Philadelphia are using their space brilliantly. Hartford is achieving similar revenue in a much larger footprint — there's a conversation to have about that space."*

---

---

## SLIDE 8 — Channel Performance

### In-Store vs E-Commerce

| | In-Store | E-Commerce |
|-|----------|------------|
| Orders | 72,141 (65%) | 38,383 (35%) |
| Revenue | \$31.6M (65%) | \$16.9M (35%) |
| Avg Order Value | \$439 | \$440 |

**E-Commerce is growing faster than In-Store (est. +15% vs +7% YoY).**  
**Margins are identical across channels.**

> 🎤 *"This is a healthy digital contribution. And the identical AOV tells us that E-Commerce customers are not bargain hunters — they spend the same amount as in-store customers. With faster growth and the same margin, every dollar invested in the digital channel is at least as productive as physical retail."*

---

---

## SLIDE 9 — Customer Segmentation

### Who Are Our Customers Really?

**RFM Segmentation — 10,499 Registered Customers:**

```
Champions (845)         ████░░░░░░░░░░  8%  | Avg \$5,493/customer
Loyal Customers (2298)  █████████░░░░░  22% | Avg \$4,290/customer
At Risk (1279)          █████░░░░░░░░░  12% | Avg \$4,513/customer  ⚠️
Needs Attention (1936)  ████████░░░░░░  18% | Avg \$2,806/customer
Lost (1781)             ███████░░░░░░░  17% | Avg \$2,400/customer  🔴
Cannot Lose Them (827)  ████░░░░░░░░░░  8%  | Avg \$4,257/customer  ⚠️
New Customers (1043)    █████░░░░░░░░░  10% | Avg \$2,720/customer
Promising (490)         ██░░░░░░░░░░░░  5%  | Avg \$2,217/customer
```

> 🎤 *"This is where it gets interesting. Champions and Loyal Customers — 30% of our base — generate \$14.5M or 30% of revenue. But look at At Risk: 1,279 customers, \$4,513 average spend — they haven't bought recently and they're slipping away. That's \$5.77M at risk right now."*

---

---

## SLIDE 10 — Customer Strategy

### Three Segments Need Immediate Action

**🔴 Lost Customers — 1,781 people, \$4.27M in annual revenue**
- Last purchase: 210+ days ago
- Action: "We miss you" reactivation email with personalised offer
- Target: 10% reactivation = \$427K revenue recovery

**⚠️ At Risk — 1,279 people, \$5.77M at stake**
- High-value customers who bought frequently but have gone quiet
- Action: Urgent win-back campaign, loyalty tier upgrade offer
- Target: Retain 50% = \$2.9M protected

**🌟 Champions — 845 people, \$4.64M revenue**
- Action: VIP programme, exclusive early access, personal relationship
- These customers must never feel like "just another customer"

> 🎤 *"The CRM action plan here has an estimated \$3.3M revenue impact if we hit even conservative targets. That's not a marketing cost — that's a commercial priority."*

---

---

## SLIDE 11 — Inventory: The Hidden Risk

### Our Stock-out Rate Is Too High

**Current stock-out rate: 8.02%**  
**Target: <5%**

> On any given month, **8 out of every 100 product-store combinations** have zero stock available.

### Root Cause: Reorder Points Are Wrong

| ROP Status | Products | Action |
|------------|----------|--------|
| ⚠️ Set Too Low | **325 products (28%)** | **Increase now** |
| Set Too High | 530 products (46%) | Review — excess orders |
| Approximately Correct | 287 products (25%) | No change |
| No ROP Set | 179 products | Set using calculated values |

> 🎤 *"This is a solvable problem. We've calculated the statistically correct reorder point for every product using actual demand data and supplier lead times. 325 products have ROPs set too low — these are the ones generating our stock-outs. We can fix this in weeks, not months."*

---

---

## SLIDE 12 — Reorder Point Deep Dive

### What "Set Too Low" Looks Like in Practice

**Example — Resistance Bands Green 3-Pack:**

| Metric | Current Setting | Calculated Value |
|--------|----------------|-----------------|
| Avg Daily Demand | 2.22 units/day | — |
| Supplier Lead Time | 13 days | — |
| Safety Stock (95% SL) | — | 9 units |
| **Reorder Point** | (not set / too low) | **38 units** |

> *If stock falls below 38 units and no order is placed, there is a 5% chance of a stock-out before the next delivery arrives.*

**Formula used:**  
`ROP = (2.22 × 13) + 1.645 × σ × √13 = 29 + 9 = 38 units`

> 🎤 *"This is the science behind the reorder point. The 325 products with under-set ROPs are sitting on a stockout time bomb. The fix is simply uploading the new ROP values into the ERP system. We've generated the full list — it's ready to action."*

---

---

## SLIDE 13 — Supplier Performance

### Our Entire Supply Chain Is Below Target

**Overall OTIF: 73.72%** ← Industry benchmark: **85%+**

That means **1 in 4 purchase orders** arrives either late, incomplete, or both.

| Performance Tier | Supplier Count | OTIF Range |
|-----------------|----------------|------------|
| 🟢 Best | Top 5 | 76–79% |
| 🟡 Average | Middle 25 | 72–76% |
| 🔴 Worst | Bottom 5 | 68–70% |

**Worst performer: EverGreen Products — 68.57% OTIF, 0.10% defect rate**  
**Best performer: SunRise Merchandise — 78.80% OTIF, 0.09% defect rate**

> 🎤 *"I want to be direct here. No single supplier is meeting the 85% OTIF standard. This is a systemic supply chain issue, not an isolated problem. The good news is that we now have the data to have a performance conversation with every single one of them, backed by numbers they can't argue with."*

---

---

## SLIDE 14 — Supplier Action Plan

### From Data to Negotiation

**Immediate actions (this quarter):**

| Action | Suppliers | Expected Outcome |
|--------|-----------|-----------------|
| Formal review meeting | Bottom 5 by OTIF | Performance improvement agreement |
| Share scorecard data | All 35 suppliers | Accountability and transparency |
| Preferred volume allocation | Top 5 by OTIF | Incentivise reliability |

**Medium-term (next 6 months):**

| Action | Detail |
|--------|--------|
| Contractual OTIF clauses | Penalty for <80% OTIF at contract renewal |
| Dual-sourcing | For top 20 highest-demand SKUs — reduce single-supplier risk |
| Delivery lead time audit | Actual vs promised — identify chronic over-promisers |

> 🎤 *"The supplier scorecard is exportable as a CSV — it's ready to take into supplier meetings today. The data shows OTIF, average lead time, defect rate, and total spend per supplier. That last column matters: we're their customer too."*

---

---

## SLIDE 15 — Product Performance

### 56% of Products Drive 80% of Revenue

**Pareto Analysis:**
- **643 of 1,142 products (56%)** → generate 80% of net revenue
- **499 products (44%)** → generate only 20% of revenue

| Metric | Value |
|--------|-------|
| Highest revenue product | \$110,099 |
| Median revenue product | \$40,341 |
| Lowest revenue product | \$1,490 |

> 🎤 *"The long tail is real. Almost 500 products are each generating less than \$20K per year on average. That's supplier relationships, inventory space, and ordering overhead for products that may not justify their presence in the catalogue. A SKU rationalisation review could free up significant working capital."*

---

---

## SLIDE 16 — Market Basket Analysis

### Cross-Sell Opportunity

**Apriori algorithm applied across 110,524 transactions:**
- 69 frequent category combinations found
- Strong same-category purchasing patterns observed
- Cross-category rules: statistically significant pairs not yet confirmed at current thresholds

**Natural affinity patterns observed (EDA):**

| "If customer buys..." | "They often also buy..." | Recommendation |
|----------------------|--------------------------|---------------|
| Sporting Goods | Nutrition / Food | Bundle promotions, shelf adjacency |
| Electronics | Stationery / Office | E-commerce "frequently bought together" |
| Home & Garden | Tools | Seasonal bundles |

> 🎤 *"The Apriori algorithm didn't surface hard statistical rules at category level — the categories are too broad. But we can see the patterns. I recommend running product-level analysis on the top 100 SKUs. That will give us the specific cross-sell rules we need for E-Commerce recommendations and in-store shelf placement."*

---

---

## SLIDE 17 — Prioritised Recommendations

### The Action Plan — Ranked by Impact

| Priority | Action | Revenue / Cost Impact | Timeline |
|----------|--------|-----------------------|----------|
| 🔴 1 | Fix 325 under-set reorder points | Reduce stockouts → recover lost sales | 2 weeks |
| 🔴 2 | At Risk customer win-back campaign | Protect \$5.77M | 4 weeks |
| 🔴 3 | Lost customer reactivation | Potential \$427K+ recovery | 4 weeks |
| 🟡 4 | Supplier performance programme | OTIF from 74% → 85% target | 3 months |
| 🟡 5 | East margin playbook → West + Midwest | 7% margin upside on \$18.8M revenue | 6 months |
| 🟡 6 | SKU rationalisation — bottom 20% | Free working capital | 3 months |
| 🟢 7 | E-Commerce cross-sell recommendations | Increase basket size | 6 months |
| 🟢 8 | Expand East region | Highest ROI per store opened | 12–18 months |

> 🎤 *"I've ranked these by commercial impact and speed of execution. The first three are wins we can achieve in a month. The supplier programme is a bigger undertaking but arguably the most important — supply chain is our biggest systemic risk."*

---

---

## SLIDE 18 — What We Built

### The RetailIQ Analytics Platform

```
DATA LAYER          ANALYTICS LAYER        REPORTING LAYER
─────────────       ───────────────        ───────────────
13 raw CSVs    →    Notebook 1:        →   Cleaned datasets
(806K rows)         Data Quality            (13 CSVs)
                    Audit

SQLite DB      →    Notebook 2:        →   13 EDA charts
(retailiq.db)       EDA                    Regional insights
                                           Trend analysis

SQL KPI        →    Notebook 3:        →   8 advanced models
Queries             Advanced               RFM, CLV, ROP,
(29 KPIs)           Analytics              Market Basket

                                           Power BI Dashboard
                                           Executive Report
                                           This Presentation
```

**All code, data, and documentation is version-controlled on GitHub.**

> 🎤 *"This isn't a one-off analysis. The pipeline is fully automated — regenerate the data, run three notebooks, and every output updates. This is a repeatable, scalable analytics foundation."*

---

---

## SLIDE 19 — Limitations (Intellectual Honesty)

### What This Analysis Doesn't Cover

| Limitation | Impact |
|------------|--------|
| Synthetic data | Results are illustrative — real data may show different patterns |
| No operating costs | Margins are gross, not net — store profitability excludes rent, staff |
| 2-year window only | CLV estimates are compressed; long-term patterns need more data |
| No foot traffic data | We can't measure conversion rate — only completed transactions |
| Category-level market basket | Product-level rules require further analysis |
| Partial Cash-to-Cash cycle | DSO and DPO data not available |

> 🎤 *"I'd rather tell you what we can't conclude than overstate what we can. The strategic directions are sound. The specific numbers will sharpen as we bring in real operational data."*

---

---

## SLIDE 20 — Summary and Next Steps

### The Three Things to Remember

1. **Our supply chain needs fixing.** 73.72% OTIF, 8% stock-out rate — both below target. The data to fix this exists. We need to act on it.

2. **We have a customer retention opportunity worth millions.** 1,279 At Risk customers (\$5.77M) and 1,781 Lost customers (\$4.27M) need targeted campaigns within the next 30 days.

3. **East region is our blueprint.** 46.9% margins, \$2.2M+ per store, highest density in the network. The question is: what are they doing that Midwest and West are not?

---

### Immediate Next Steps

| Owner | Action | By When |
|-------|--------|---------|
| Supply Chain | Upload 325 updated reorder points to ERP | Week 1 |
| CRM / Marketing | Brief "At Risk" win-back campaign | Week 2 |
| Procurement | Schedule performance reviews with bottom 5 suppliers | Week 2 |
| Regional Directors | East vs Midwest/West product mix comparison | Week 4 |
| Analytics | Product-level market basket analysis (top 100 SKUs) | Week 6 |

---

### Thank You

**Questions?**

📧 thariduperera09@gmail.com  
🔗 github.com/tharindu43/RetailIQ

> *"The full analysis, all code, and all data exports are in the GitHub repository. Everything is documented and reproducible. I'm happy to walk through any section in more detail."*

---

---

## Appendix Slides (For Reference)

### A1 — Full RFM Segment Table

| Segment | Customers | Avg Recency | Avg Frequency | Avg Monetary | Total Revenue |
|---------|-----------|-------------|---------------|--------------|---------------|
| Loyal Customers | 2,298 | 21 days | 10.0 orders | \$4,290 | \$9,857,881 |
| At Risk | 1,279 | 68 days | 10.3 orders | \$4,513 | \$5,772,548 |
| Needs Attention | 1,936 | 56 days | 6.4 orders | \$2,806 | \$5,432,974 |
| Champions | 845 | 8 days | 12.1 orders | \$5,493 | \$4,641,815 |
| Lost | 1,781 | 210 days | 5.4 orders | \$2,400 | \$4,274,136 |
| Cannot Lose Them | 827 | 166 days | 9.7 orders | \$4,257 | \$3,520,676 |
| New Customers | 1,043 | 8 days | 6.3 orders | \$2,720 | \$2,836,962 |
| Promising | 490 | 29 days | 5.0 orders | \$2,217 | \$1,086,159 |

---

### A2 — Full Supplier Scorecard

| Supplier | OTIF % | Avg Lead Time | Defect Rate | Total Spend |
|----------|--------|---------------|-------------|-------------|
| SunRise Merchandise | 78.80% | 27 days | 0.09% | \$3,263,943 |
| CoreBridge Distributors | 78.60% | 23 days | 0.00% | \$3,622,683 |
| TerraGoods Co. | 78.51% | 36 days | 0.09% | \$4,092,174 |
| EastWind Importers | 78.35% | 17 days | 0.06% | \$4,086,257 |
| QuickShip Traders | 77.57% | 25 days | 0.12% | \$3,366,222 |
| NexGen Distributors | 69.91% | 6 days | 0.15% | \$4,451,939 |
| FreshStart Goods | 69.89% | 23 days | 0.08% | \$3,865,222 |
| SilverBridge Supply | 69.72% | 31 days | 0.08% | \$4,396,730 |
| BrightPath Wholesale | 69.41% | 19 days | 0.28% | \$3,345,011 |
| EverGreen Products | 68.57% | 13 days | 0.10% | \$4,074,209 |

---

### A3 — KPI Glossary

| Term | Definition |
|------|-----------|
| AOV | Average Order Value = Revenue / Orders |
| OTIF | On-Time In-Full — PO arrived on time AND with full quantity |
| RFM | Recency, Frequency, Monetary — customer scoring model |
| CLV | Customer Lifetime Value — revenue a customer generates over their lifetime |
| ROP | Reorder Point — stock level at which a new order must be placed |
| Deadstock | Products with zero sales in the last 90 days with stock still on hand |
| Sales Density | Revenue per square foot of retail floor space |
| Gross Margin | (Revenue − COGS) / Revenue × 100 |
| Stock-out Rate | % of time a product has zero stock at a given store |
| Lift (MBA) | How much more likely two items are bought together vs independently |
