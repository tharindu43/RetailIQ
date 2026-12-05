# Week 3 Progress Log
**RetailIQ | Apex Retail Corporation**  
**Week:** 3 of 8  
**Focus:** Data Quality Audit, Cleaning, and Processed Dataset Export

---

## Work Completed This Week

### Notebook 1 — Data Quality Audit (`01_data_quality_audit.ipynb`)

Executed a comprehensive data quality audit across all 13 raw tables following a five-step methodology:
1. **Load and inspect** — Shape, dtypes, sample rows for all 13 raw CSVs (805,928 rows)
2. **Profile** — Missing values, duplicate detection, value distributions
3. **Identify issues** — Document every anomaly found
4. **Apply cleaning rules** — Standardise, flag, filter, and fix rounding discrepancies
5. **Export** — Save cleaned datasets to `data/processed/` and log to `data/exports/data_cleaning_audit_log.csv`

---

## Data Quality Findings (Verified Against Notebook 1 Output)

| Table | Issue | Action Taken |
|-------|-------|-------------|
| Customers | Missing `email` (839 rows, 7.99%), `phone` (1,080 rows, 10.28%), `city` (100%) | Flagged with `email_missing` / `phone_missing` indicators; all 10,501 rows retained |
| Sales | 556 `Cancelled` transactions out of 111,080 | Filtered to `rejected_cancelled_sales.csv`; **110,524** completed sales kept |
| Sales_Items | 1,014 `line_total` rounding discrepancies (> \$0.01) | Recalculated and corrected in place; 0 orphan items (298,939 rows kept) |
| Products | 187 SKUs (15.58%) with `NULL` `reorder_point` & `reorder_quantity`; 0 inverted margins | Kept `NULL` as "not configured" for ROP audit; added `negative_margin_flag = 0` |
| Returns | 0 returns with `return_date < sale_date` | Verified clean (8,968 rows kept) |
| Purchase_Orders | 0 `Delivered` POs missing `actual_delivery_date` | Verified clean (8,000 rows kept) |
| Inventory_Snapshots | 0 negative `quantity_on_hand` values | Verified clean (362,160 rows kept; 8.02% stock-out flags retained) |
| Sales Outliers | 506 transactions > \$1,887.06 (Q3 + 3×IQR) | Retained as legitimate high-value multi-item orders |

Also created `database/cleaning/03_cleaning_validation.sql` (9 SQL audit queries) to cross-check these rules directly in SQLite.

---

## Deliverables Produced

| File | Location | Status |
|------|---------|--------|
| Data Quality Audit Notebook | `notebooks/01_data_quality_audit.ipynb` | ✅ Executed |
| SQL Cleaning Validation | `database/cleaning/03_cleaning_validation.sql` | ✅ Executed |
| Cleaned datasets (13 CSVs) | `data/processed/` | ✅ Complete |
| Rejected cancelled sales | `data/exports/rejected_cancelled_sales.csv` | ✅ 556 rows |
| Data cleaning audit log | `data/exports/data_cleaning_audit_log.csv` | ✅ 7 rules logged |
| DQ charts (4 PNGs) | `data/exports/dq_*.png` | ✅ Complete |
| Week 3 progress log | `documentation/weekly_progress/week_03.md` | ✅ This file |
