# Week 3 Progress Log
**RetailIQ | Apex Retail Corporation**  
**Week:** 3 of 8  
**Focus:** Data Quality Audit, Cleaning, and Processed Dataset Export

---

## Work Completed This Week

### Notebook 1 — Data Quality Audit (`01_data_quality_audit.ipynb`)

Executed a comprehensive data quality audit across all 13 raw tables. The notebook follows a structured five-step methodology:

1. **Load and inspect** — Shape, dtypes, sample rows for every table
2. **Profile** — Missing values, duplicate detection, value distribution
3. **Identify issues** — Document every anomaly found
4. **Apply cleaning rules** — Standardise, fill, drop, or flag
5. **Export** — Save cleaned datasets to `data/processed/`

---

## Data Quality Findings

### Issues Found and Resolved

| Table | Issue | Action Taken |
|-------|-------|-------------|
| Customers | Missing demographic fields (gender, age_group) for Guest record | Expected — Guest record intentionally sparse. No action. |
| Customers | Some NULL email/phone values | Acceptable for guest-type customers. Flagged but not filled. |
| Sales | Small number of Cancelled/Refunded transactions | Filtered out of core analysis. Saved to `rejected_cancelled_sales.csv`. |
| Products | 58 products with NULL reorder_point | Flagged for ROP analysis in Notebook 3. No fill applied (null = not set). |
| Inventory_Snapshots | Quantity values of exactly 0 (expected) | These are stock-out events. Retained as-is — they power the stock-out rate KPI. |
| Purchase_Orders | NULL actual_delivery_date for Pending POs | Expected. Excluded from lead-time and OTIF calculations. |

### Data Quality Summary (Before → After)

| Table | Raw Rows | Cleaned Rows | Dropped | Reason |
|-------|----------|--------------|---------|--------|
| Sales | 111,080 | 110,524 | 556 | Cancelled/Refunded filtered |
| All others | unchanged | unchanged | 0 | No structural issues |

---

## Cleaned Datasets Produced

All 13 tables exported to `data/processed/`:

```
categories_clean.csv
customers_clean.csv
inventory_snapshots_clean.csv
products_clean.csv
purchase_orders_clean.csv
regions_clean.csv
returns_clean.csv
sales_clean.csv
sales_items_clean.csv
stock_transfers_clean.csv
stores_clean.csv
suppliers_clean.csv
warehouses_clean.csv
```

---

## Data Quality Charts Produced

Saved to `data/exports/`:

| Chart | Insight |
|-------|---------|
| `dq_before_after_counts.png` | Row counts before and after cleaning |
| `dq_issues_summary.png` | Summary of issue types found |
| `dq_missing_customers.png` | Missing value heatmap for Customers table |
| `dq_sales_distribution.png` | Distribution of net_amount (outlier check) |

---

## Key Decisions Made

1. **Cancelled and Refunded sales** are excluded from the core analysis but saved separately — they are relevant to customer complaint tracking, not revenue reporting.
2. **NULL demographics** on Guest customer (ID=1) are intentional and not imputed — the Guest record is a placeholder, not a real individual.
3. **NULL reorder_point** values on 58 products are left as NULL and handled in Notebook 3 (they inform the "No ROP set" category in the ROP analysis).
4. **No synthetic imputation** was applied — where data is missing for a business reason, it stays missing with a documented note.

---

## Deliverables Produced

| File | Location | Status |
|------|---------|--------|
| Data Quality Audit Notebook | `notebooks/01_data_quality_audit.ipynb` | ✅ Executed |
| Cleaned datasets (13 CSVs) | `data/processed/` | ✅ Complete |
| Data cleaning audit log | `data/exports/data_cleaning_audit_log.csv` | ✅ Complete |
| DQ charts (4 PNGs) | `data/exports/` | ✅ Complete |
| Week 3 progress log | `documentation/weekly_progress/week_03.md` | ✅ This file |

---

## Next Week Plan (Week 4)

- Run Notebook 2: Exploratory Data Analysis
- Produce 13 EDA charts covering all major analytical dimensions
- Document insights for the executive report
- Begin drafting SQL business questions
