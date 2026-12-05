# Week 8 Progress Log — Final Submission
**RetailIQ | Apex Retail Corporation**  
**Week:** 8 of 8  
**Focus:** Full Project Audit, Bug Fixes, Automated Validation & GitHub Submission

---

## Project Complete ✅

All analytical pipelines, SQL scripts, Python notebooks, BI dashboard assets, PDF reports, and documentation have been audited, cross-validated, and committed to GitHub.

---

## Final Validation Summary (`tests/validation_checks.py`)

| Check | Result | Detail |
|-------|--------|--------|
| Database Row Counts | ✅ PASS | All 13 tables = **805,928 rows** |
| Foreign Key Integrity | ✅ PASS | **0 violations** (`PRAGMA foreign_key_check`) |
| SQL Cleaning Script | ✅ PASS | `03_cleaning_validation.sql` (9 queries) |
| SQL KPI Script | ✅ PASS | `04_kpi_calculations.sql` (20 queries) |
| SQL Business Questions | ✅ PASS | `05_business_questions.sql` (10 queries) |
| SQL vs Python Cross-Check | ✅ PASS | Net Revenue \$48,513,942.16; Margin 39.68%; AOV \$438.94; OTIF 73.72% (SQL = NB2 = NB3); Stock-out 8.02% |
| Processed CSVs | ✅ PASS | All 13 cleaned CSVs in `data/processed/` |
| Exports & Charts | ✅ PASS | 14 export CSVs + 20 PNG charts in `data/exports/` |

---

## Bugs Identified & Fixed Across Full Audit

| # | Location | Issue | Fix |
|---|----------|-------|-----|
| 1 | NB2 & NB3 | Escaped-string `metadata` JSON corruption | Repaired to valid JSON object |
| 2 | NB3 Cell 1 | Invalid print syntax (`len(items_full):,`) | Fixed to Python f-string |
| 3 | NB3 Cell 5 | Redundant `segment` merge caused `KeyError` | Removed duplicate merge |
| 4 | NB3 Cell 9 | `IndexError` when deadstock DataFrame is empty | Added empty-DataFrame chart guard |
| 5 | NB3 Cell 10 | `applymap()` deprecated in pandas 2.x | Replaced with `.map()` |
| 6 | NB2 Cell 23 | OTIF calculated using `is_on_time` only (82.0%) | Fixed to `(is_on_time == 1) & (is_in_full == 1)` (73.72%) & re-ran NB2 |
| 7 | SQL `04` Q13 & `05` Q9 | `SUM(s.net_amount)` after `Sales_Items` join inflated AOV ~3.6× | Fixed to `SUM(si.line_total) / COUNT(DISTINCT s.sale_id)` |
| 8 | Reports & Weekly Logs | Stale/inconsistent numbers & missing PDF/dashboard assets | Reconciled all metrics to DB truth; built PDFs & interactive HTML dashboard |

---

## Final Deliverable Checklist

- `src/generate_data.py` & `src/load_database.py` & `database/loading/02_load_data.py`
- `database/schema/01_create_schema.sql`, `database/cleaning/03_cleaning_validation.sql`, `database/kpis/04_kpi_calculations.sql`, `database/kpis/05_business_questions.sql`
- `notebooks/01_data_quality_audit.ipynb`, `02_exploratory_data_analysis.ipynb`, `03_advanced_analytics.ipynb` (all executed, 0 errors)
- `tests/validation_checks.py` (6-stage automated verification suite)
- `dashboard/RetailIQ_Interactive_Dashboard.html`, `dashboard/screenshots/*.png` (5 pages), `dashboard/dax_measures/dax_measures.txt`, `dashboard/powerbi/README.md`
- `reports/executive_report/RetailIQ_Executive_Report.pdf` & `.md`
- `reports/presentation/RetailIQ_Presentation.pdf` & `RetailIQ_Presentation_Script.md`
- `documentation/ERD/ERD.md`, `data_dictionary/data_dictionary.md`, `KPI_definitions/kpi_definitions.md`, `weekly_progress/week_01.md`–`week_08.md`

---

*RetailIQ — Project Complete | Tharindu Perera | December 2026*
