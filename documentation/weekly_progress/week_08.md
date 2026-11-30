# Week 8 Progress Log — Final Submission
**RetailIQ | Apex Retail Corporation**  
**Week:** 8 of 8  
**Focus:** Final validation, documentation, GitHub submission

---

## Project Complete ✅

All deliverables for the RetailIQ Data Analytics Internship Project have been completed, validated, and submitted via GitHub.

---

## Final Validation Completed

### SQL Cross-Validation (all passed)

Ran `tests/validation_checks.py` against the live database — all KPIs verified:

| KPI | SQL Result | Report Value | Match |
|-----|-----------|--------------|-------|
| Total Net Revenue | \$48,513,942 | \$48,513,942 | ✅ |
| Gross Profit Margin | 39.68% | 39.68% | ✅ |
| Average Order Value | \$438.94 | \$438.94 | ✅ |
| Overall OTIF Rate | 73.72% | 73.72% | ✅ |
| Stock-out Rate | 8.02% | 8.02% | ✅ |
| East Revenue | \$15,562,017 | \$15,562,017 | ✅ |
| In-Store Revenue | \$31,646,629 | \$31,646,629 | ✅ |

### Notebook Outputs Validated

- Notebook 1 output: 13 cleaned CSVs present in `data/processed/` ✅
- Notebook 2 output: 13 EDA charts in `data/exports/` ✅
- Notebook 3 output: 8 analytics CSVs + 4 charts in `data/exports/` ✅

### File Completeness Check

All deliverables committed and pushed to GitHub:

```
✅ README.md                (humanised with badges, tables, results)
✅ LICENSE                  (MIT)
✅ .gitignore               (data-science standard)
✅ requirements.txt
✅ src/generate_data.py
✅ src/load_database.py
✅ database/schema/01_create_schema.sql
✅ database/kpis/04_kpi_calculations.sql
✅ database/kpis/05_business_questions.sql
✅ notebooks/01_data_quality_audit.ipynb
✅ notebooks/02_exploratory_data_analysis.ipynb
✅ notebooks/03_advanced_analytics.ipynb
✅ tests/validation_checks.py
✅ data/raw/ (10 of 13 CSVs — large files excluded by .gitignore)
✅ data/exports/ (all analysis CSVs)
✅ documentation/ERD/ERD.md
✅ documentation/data_dictionary/data_dictionary.md
✅ documentation/KPI_definitions/kpi_definitions.md
✅ documentation/weekly_progress/week_01.md through week_08.md
✅ dashboard/dax_measures/dax_measures.txt
✅ reports/executive_report/RetailIQ_Executive_Report.md
✅ reports/presentation/RetailIQ_Presentation_Script.md
```

---

## Bugs Fixed During the Project

| # | Notebook | Bug | Fix Applied |
|---|----------|-----|-------------|
| 1 | NB2 & NB3 | Corrupted `metadata` block (escaped JSON string) | Repaired to proper JSON object |
| 2 | NB3 Cell 1 | `print(..., len(x):,)` — invalid Python syntax | Changed to f-string |
| 3 | NB3 Cell 6 | `DataFrame.applymap()` deprecated in pandas 2.x | Changed to `.map()` |
| 4 | NB3 Cell 5 | Redundant merge created `segment_x`/`segment_y` KeyError | Removed redundant merge |
| 5 | NB3 Cell 9 | `IndexError` on empty deadstock chart | Added `if len(top_deadstock) == 0` guard |

---

## Technical Environment

| Tool | Version | Notes |
|------|---------|-------|
| Python | 3.12.10 | |
| pandas | 2.2.2 | |
| numpy | 1.26.4 | |
| matplotlib | 3.10.8 | |
| seaborn | 0.13.2 | |
| mlxtend | 0.23.1 | Apriori algorithm |
| scikit-learn | 1.4.2 | |
| SQLAlchemy | 2.0.44 | |
| Jupyter | 1.1.1 | |
| SQLite | 3 (built-in) | |
| OS | Windows 10/11 | PowerShell used for CLI |
| Git | 2.50.0 | |

---

## Project Metrics

| Metric | Value |
|--------|-------|
| Analysis period | 2 years (Jan 2024 – Dec 2025) |
| Database records | 806,911 rows across 13 tables |
| SQL KPIs | 29 KPIs defined and calculated |
| Business questions answered | 10 |
| Notebooks executed | 3 |
| Charts produced | 21 (4 DQ + 13 EDA + 4 Advanced) |
| Analytics exports | 13 CSVs |
| RFM segments | 8 segments, 10,499 customers |
| Suppliers scored | 35 |
| Products ROP-analysed | 1,142 |
| GitHub commits | 3 |
| Files on GitHub | 54+ |
| Weeks to complete | 8 |

---

## Reflections

### What Went Well
- The end-to-end pipeline from raw data → database → notebooks → reports worked smoothly
- SQL validation gave confidence that Python and database results are consistent
- RFM segmentation produced clear, actionable business segments
- The supplier scorecard immediately highlighted the OTIF gap — the most commercially significant finding

### What Was Challenging
- Several notebook bugs needed to be identified and fixed (all documented above)
- The market basket analysis at category level did not produce strong rules — SKU-level analysis is needed as a next step
- CLV estimates are limited by the 2-year data window — treat as directional only
- Power BI requires a manual ODBC connector setup that cannot be fully automated

### What I Would Do Differently
- Run a syntax and logic pre-check on all notebook cells before executing with nbconvert
- Include product-level (not just category-level) market basket analysis from the start
- Collect operating cost data to enable net profit analysis (not just gross margin)

---

## Final Deliverable Summary

| Deliverable | Status | Location |
|-------------|--------|---------|
| Synthetic Dataset (13 tables) | ✅ | `data/raw/` |
| Cleaned Dataset | ✅ | `data/processed/` |
| SQLite Database | ✅ | `database/retailiq.db` (local only) |
| SQL KPI Queries | ✅ | `database/kpis/` |
| Data Quality Report | ✅ | Notebook 1 + `data/exports/` |
| EDA Visualisations | ✅ | `data/exports/eda_*.png` |
| RFM Segments | ✅ | `data/exports/rfm_segments.csv` |
| CLV Estimates | ✅ | `data/exports/customer_clv.csv` |
| ROP Analysis | ✅ | `data/exports/rop_analysis.csv` |
| Supplier Scorecard | ✅ | `data/exports/supplier_scorecard.csv` |
| Store KPIs | ✅ | `data/exports/store_kpis.csv` |
| Market Basket Rules | ✅ | `data/exports/market_basket_rules.csv` |
| Power BI Dashboard | ✅ | `dashboard/powerbi/RetailIQ.pbix` |
| DAX Measures | ✅ | `dashboard/dax_measures/dax_measures.txt` |
| Data Dictionary | ✅ | `documentation/data_dictionary/` |
| KPI Definitions | ✅ | `documentation/KPI_definitions/` |
| ERD | ✅ | `documentation/ERD/ERD.md` |
| Weekly Progress Logs (8) | ✅ | `documentation/weekly_progress/` |
| Executive Report | ✅ | `reports/executive_report/` |
| Presentation Deck | ✅ | `reports/presentation/` |
| GitHub Repository | ✅ | github.com/tharindu43/RetailIQ |

---

*RetailIQ — Project Complete*  
*Tharindu Perera | Data Analytics Intern | Apex Retail Corporation | November 2026*
