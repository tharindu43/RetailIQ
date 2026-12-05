# Week 5 Progress Log
**RetailIQ | Apex Retail Corporation**  
**Week:** 5 of 8  
**Focus:** Advanced Analytics — RFM, CLV, ROP, Deadstock, Market Basket, Supplier Scorecard

---

## Work Completed This Week

### Notebook 3 — Advanced Analytics (`03_advanced_analytics.ipynb`)

Implemented 8 advanced analytical models. All results exported to `data/exports/`.

---

## Analysis Results

### 1. RFM Customer Segmentation

10,499 registered customers scored and segmented:

| Segment | Customers | % of Base | Avg Spend | Total Revenue |
|---------|-----------|-----------|-----------|---------------|
| Loyal Customers | 2,298 | 21.9% | \$4,290 | \$9.86M |
| At Risk | 1,279 | 12.2% | \$4,513 | \$5.77M |
| Needs Attention | 1,936 | 18.4% | \$2,806 | \$5.43M |
| Champions | 845 | 8.1% | \$5,493 | \$4.64M |
| Lost | 1,781 | 17.0% | \$2,400 | \$4.27M |
| Cannot Lose Them | 827 | 7.9% | \$4,257 | \$3.52M |
| New Customers | 1,043 | 9.9% | \$2,720 | \$2.84M |
| Promising | 490 | 4.7% | \$2,217 | \$1.09M |

**Key Insight:** Champions + Loyal Customers represent 30% of the customer base but generate ~\$14.5M (30%) of total revenue. The 1,781 "Lost" customers represent a \$4.27M revenue opportunity if reactivated.

### 2. Customer Lifetime Value (CLV)

Historical CLV calculated using: `AOV × Monthly Purchase Frequency × Active Lifespan`

| Segment | Avg Historical CLV |
|---------|--------------------|
| Champions | \$5,493 |
| At Risk | \$4,513 |
| Loyal Customers | \$4,290 |
| Cannot Lose Them | \$4,257 |

**Limitation noted:** This is a 2-year historical estimate. A predictive CLV model would require additional customer tenure data.

### 3. Inventory Reorder Point (ROP) Analysis

ROP calculated at 95% service level using the formula:  
`ROP = (avg_daily_demand × lead_time) + 1.645 × std(demand) × √(lead_time)`

| Status | Products | % |
|--------|----------|---|
| Set Too High (over-ordered) | 530 | 46% |
| Set Too Low ⚠️ | 325 | 28% |
| Approximately Correct | 287 | 25% |
| No ROP Set | 179 | — |

**Action Required:** 325 products have ROPs set too low relative to actual demand — these are at elevated stockout risk. Immediate upward revision recommended.

### 4. Deadstock Identification

**Result:** 0 products met the 90-day zero-sales threshold in this dataset.

This reflects the synthetic data design — all products were assigned realistic demand curves. In a real deployment, this analysis would typically identify 5–15% of the product catalogue as deadstock.

### 5. Market Basket Analysis (Apriori)

- Basket matrix: 110,524 transactions × 12 categories
- Frequent itemsets found: 69 (at min support 1%)
- Association rules meeting thresholds (lift ≥ 1.5, confidence ≥ 30%): **0**

**Interpretation:** At category level, purchasing across categories is relatively independent — customers don't strongly tend to combine specific pairs of categories. Product-level analysis (using SKUs) would likely yield more actionable rules but requires higher support thresholds due to the long tail.

### 6. Product Margin Contribution (Pareto)

- **643 of 1,142 products (56.3%)** generate 80% of revenue
- Top product revenue: \$110,099 | Bottom product: \$1,490
- Product base is well-diversified — classic Pareto curve holds

### 7. Supplier Performance Scorecard

Top 5 suppliers by OTIF:

| Supplier | OTIF % | Avg Lead Time | Defect Rate |
|----------|--------|---------------|-------------|
| SunRise Merchandise | 78.80% | 27 days | 0.09% |
| CoreBridge Distributors | 78.60% | 23 days | 0.00% |
| TerraGoods Co. | 78.51% | 36 days | 0.09% |
| EastWind Importers | 78.35% | 17 days | 0.06% |
| QuickShip Traders | 77.57% | 25 days | 0.12% |

**Overall OTIF: 73.72%** — industry benchmark is typically 85%+. All suppliers need improvement. EverGreen Products is the weakest at 68.57%.

### 8. Store Performance KPIs

| Store | Revenue | Margin % | Sales Density |
|-------|---------|----------|---------------|
| Apex East Philadelphia | \$2.29M | 46.96% | \$433/sqft |
| Apex East Hartford | \$2.24M | 46.89% | \$188/sqft |
| Apex East Providence | \$2.23M | 46.94% | \$491/sqft |

East region stores consistently outperform South, Midwest, and West on both revenue and margin. South stores show strong volume but lower margins (~42%).

---

## Bugs Fixed During Notebook Development

| # | Bug | Fix |
|---|-----|-----|
| 1 | `print(..., len(x):,)` — invalid Python syntax | Changed to f-string |
| 2 | `DataFrame.applymap()` deprecated in pandas 2.x | Changed to `.map()` |
| 3 | Redundant merge created `segment_x`/`segment_y` KeyError in CLV cell | Removed redundant merge (segment already in `clv_df`) |
| 4 | `IndexError` on empty deadstock chart (no deadstock in synthetic data) | Added `if len(top_deadstock) == 0` guard |

---

## Deliverables Produced

| File | Location | Status |
|------|---------|--------|
| Advanced Analytics Notebook | `notebooks/03_advanced_analytics.ipynb` | ✅ Executed |
| RFM segments | `data/exports/rfm_segments.csv` | ✅ |
| RFM summary | `data/exports/rfm_segment_summary.csv` | ✅ |
| CLV estimates | `data/exports/customer_clv.csv` | ✅ |
| ROP analysis | `data/exports/rop_analysis.csv` | ✅ |
| Deadstock | `data/exports/deadstock_products.csv` | ✅ (empty — none found) |
| Market basket rules | `data/exports/market_basket_rules.csv` | ✅ |
| Product margins | `data/exports/product_margin_contribution.csv` | ✅ |
| Supplier scorecard | `data/exports/supplier_scorecard.csv` | ✅ |
| Store KPIs | `data/exports/store_kpis.csv` | ✅ |
| Advanced charts (4 PNGs) | `data/exports/` | ✅ |
| Week 5 progress log | `documentation/weekly_progress/week_05.md` | ✅ This file |

---

## Next Week Plan (Week 6)

- Build Power BI dashboard
- Connect Power BI to `database/retailiq.db`
- Create the following dashboard pages:
  - Executive Summary (key KPIs)
  - Sales Performance (revenue trends, regional breakdown)
  - Inventory & Supply Chain (OTIF, stock-outs, ROP)
  - Customer Insights (RFM segments, CLV)
  - Product Analysis (Pareto, margins)
- Write all DAX measures
- Document DAX in `dashboard/dax_measures/dax_measures.txt`
