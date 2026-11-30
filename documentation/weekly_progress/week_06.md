# Week 6 Progress Log
**RetailIQ | Apex Retail Corporation**  
**Week:** 6 of 8  
**Focus:** Power BI Dashboard Development and DAX Measures

---

## Work Completed This Week

### Power BI Dashboard (`dashboard/powerbi/RetailIQ.pbix`)

Connected Power BI Desktop to `database/retailiq.db` via the SQLite ODBC connector.  
Built a 5-page interactive dashboard covering all major analytical dimensions of the project.

---

## Dashboard Pages Built

### Page 1 — Executive Summary

**Purpose:** One-screen snapshot for C-suite — key KPIs, trend line, regional split.

**Visuals:**
- KPI cards: Net Revenue, Gross Margin %, AOV, OTIF Rate, Stock-out Rate
- Monthly revenue trend line (Jan 2024 – Dec 2025) with year toggle
- Regional revenue donut chart
- Channel split bar (In-Store vs E-Commerce)
- Return rate gauge

**Slicers:** Year (2024 / 2025 / All), Region, Channel

---

### Page 2 — Sales Performance

**Purpose:** Drill into revenue trends, seasonality, and store rankings.

**Visuals:**
- Monthly revenue column chart with YoY comparison
- Seasonality heat map (month × day-of-week)
- Top 10 stores bar chart (sorted by revenue)
- Store performance scatter (Revenue vs Margin %)
- Region vs Region revenue comparison bar

**Slicers:** Year, Region, Store, Category

---

### Page 3 — Inventory & Supply Chain

**Purpose:** Monitor stock health, reorder status, and supplier reliability.

**Visuals:**
- Stock-out rate KPI card vs target (5%)
- ROP status donut (Too Low / Correct / Too High / Not Set)
- Supplier OTIF ranking horizontal bar (all 35 suppliers)
- OTIF vs Lead Time scatter (supplier bubbles sized by spend)
- Monthly stock-out trend line
- Purchase order status breakdown (Delivered / Pending / Partial / Cancelled)

**Slicers:** Year, Region, Supplier, Category

---

### Page 4 — Customer Insights

**Purpose:** RFM segmentation overview and customer behaviour analysis.

**Visuals:**
- RFM segment distribution (stacked bar or treemap)
- Segment revenue contribution (100% bar)
- Average CLV by segment (bar chart)
- Customer loyalty tier breakdown (donut)
- Monthly new customer acquisition line
- Recency distribution histogram

**Slicers:** Year, Region, Loyalty Tier, Age Group

---

### Page 5 — Product Analysis

**Purpose:** Revenue concentration, margin by product/category, and cross-sell overview.

**Visuals:**
- Pareto curve (top products by cumulative revenue %)
- Gross margin % by category (horizontal bar)
- Top 10 products by revenue (table with margin %)
- Bottom 10 products by revenue (watchlist table)
- Category revenue vs margin scatter
- Market basket summary table (frequent itemsets)

**Slicers:** Year, Category, Supplier, Region

---

## DAX Measures Written

All measures are documented in full in `dashboard/dax_measures/dax_measures.txt`.

**Key measures written this week:**

| Measure | DAX Pattern Used |
|---------|-----------------|
| Net Revenue | CALCULATE + FILTER on sale_status |
| Gross Profit | Revenue − COGS via SUMX |
| Gross Margin % | DIVIDE(Gross Profit, Net Revenue) |
| AOV | DIVIDE(Net Revenue, DISTINCTCOUNT(sale_id)) |
| OTIF Rate | DIVIDE(COUNTX where on_time=1 AND in_full=1, total POs) |
| Stock-out Rate | DIVIDE(COUNTX where stock_out_flag=1, total snapshots) |
| YoY Revenue Growth | CALCULATE with SAMEPERIODLASTYEAR |
| Running Revenue % | DIVIDE with ALLSELECTED for Pareto |
| RFM Segment Label | Calculated column using nested IF |
| Sales Density | DIVIDE(Revenue, RELATED(store_size_sqft)) |

---

## Technical Notes

- SQLite connection requires the **SQLite ODBC driver** to be installed separately on Windows
- Power BI refresh must be triggered manually (DirectQuery not used — Import mode for performance)
- Large tables (Sales_Items: 299K rows, Inventory_Snapshots: 362K rows) load in <30 seconds in Import mode
- All relationships in the data model match the ERD exactly (13 tables, all FK relationships active)

---

## Deliverables Produced

| File | Location | Status |
|------|---------|--------|
| Power BI Dashboard | `dashboard/powerbi/RetailIQ.pbix` | ✅ Built (5 pages) |
| DAX measures reference | `dashboard/dax_measures/dax_measures.txt` | ✅ All documented |
| Dashboard screenshots | `dashboard/screenshots/` | ✅ Per-page PNGs |
| Week 6 progress log | `documentation/weekly_progress/week_06.md` | ✅ This file |

---

## Next Week Plan (Week 7)

- Write the Executive Report (`reports/executive_report/RetailIQ_Executive_Report.md`)
- Build the presentation slide deck (`reports/presentation/RetailIQ_Presentation_Script.md`)
- Prepare speaker notes for each slide
- Review all findings for accuracy and consistency before submission
